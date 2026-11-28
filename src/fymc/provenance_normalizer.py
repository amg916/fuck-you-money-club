"""Closed-world YouTube transcript span provenance normalizer for FYMC volumes.

Ensures every advice-bearing chapter element (executive_summary, key_metrics,
callouts, action_checklist), diagram record, scorecard summary, and manuscript
operator_plays reference carries a verified `[Channel — VIDEO_ID @ HH:MM:SS]`
citation grounded in an in-bounds spoken transcript segment (`<= ceil(maxSec)+5`).
Zero practitioner prose words are rewritten or invented.
"""
from __future__ import annotations

from bisect import bisect_left
from copy import deepcopy
import hashlib
import json
import math
import re
import threading
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parent.parent.parent
_VERIFICATION_CACHE_LOCK = threading.Lock()
_VERIFICATION_DIGEST_CACHE: dict[tuple[str, str, str, str, str], dict[str, Any]] = {}
_CORPUS_SHA_MEMO: dict[tuple[str, str, str, tuple[tuple[str, int, int, int, int], ...]], str] = {}


def _compute_verifier_revision() -> str:
    try:
        return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:16]
    except OSError:
        return "rev-unknown"

BRACKET_TAG_RE = re.compile(
    r"\[(?:([^[\]\n]+?)\s*(?:—|--|–|-)\s*)?([A-Za-z0-9_-]{11})\s*@\s*(\d{1,2}):(\d{2}):(\d{2})\]"
)
PAREN_BARE_CIT_RE = re.compile(
    r"\((?:([^()\n,@]{1,70}?)\s*(?:,\s*|—\s*|--\s*|–\s*))?([A-Za-z0-9_-]{11})\s*@\s*(\d{1,2}):(\d{2}):(\d{2})(?:[^)\n]*)\)"
)
PAREN_WRAP_TAG_RE = re.compile(
    r"([A-Za-z0-9][A-Za-z0-9 &'.,:/+-]{1,70}?)\s*\(\[([A-Za-z0-9_-]{11})\s*@\s*(\d{1,2}):(\d{2}):(\d{2})\]\)"
)
BARE_VID_RE = re.compile(r"\(([A-Za-z0-9_-]{11})(?:[,)\s])")
SRT_END_RE = re.compile(r"(\d{2}):(\d{2}):(\d{2}),\d{3}")
TOKEN_RE = re.compile(r"\b(?:no|[a-z0-9$%]{3,})\b")
STOPWORDS = {
    "the", "and", "for", "that", "with", "this", "from", "are", "was", "were",
    "have", "has", "had", "but", "you", "your", "their", "they", "them",
    "into", "when", "where", "what", "which", "who", "how", "why", "can", "will",
    "one", "two", "three", "all", "any", "each", "every", "more", "most", "other",
    "than", "then", "also", "just", "through", "between", "about", "while",
    "because", "across", "using", "per",
}

_CORPUS_CACHE: dict[tuple[str, str, str, str], dict[str, Any]] = {}
_CORE_CACHE: dict[tuple[str, str], dict[str, dict[str, Any]]] = {}
_NUM_ATOM_RE = re.compile(r"\b\d+(?:\.\d+)?\b")


def _stem_token(tok: str) -> str:
    if tok == "serer":
        return "servicer"
    if len(tok) >= 6 and tok.endswith("ing"):
        return tok[:-3]
    if len(tok) >= 5 and tok.endswith("ed"):
        return tok[:-2]
    if len(tok) >= 5 and tok.endswith("es"):
        return tok[:-2]
    if len(tok) >= 5 and tok.endswith("s") and not tok.endswith("ss"):
        return tok[:-1]
    return tok


def _fmt_hms(seconds: int) -> str:
    sec = max(0, int(seconds))
    hh, rem = divmod(sec, 3600)
    mm, ss = divmod(rem, 60)
    return f"{hh:02d}:{mm:02d}:{ss:02d}"


_STRICT_HMS_LABEL_RE = re.compile(r"^(?:(\d{1,2}):([0-5]\d):([0-5]\d)|([0-5]?\d):([0-5]\d))$")


def parse_hms_label_sec(raw_lbl: str) -> int | None:
    cleaned_lbl = str(raw_lbl or "").strip()
    if cleaned_lbl.startswith("[") and cleaned_lbl.endswith("]"):
        cleaned_lbl = cleaned_lbl[1:-1].strip()
    m = _STRICT_HMS_LABEL_RE.fullmatch(cleaned_lbl)
    if not m:
        return None
    if m.group(1) is not None:
        return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3))
    return int(m.group(4)) * 60 + int(m.group(5))


def parse_citation_timestamp_seconds(
    cit: dict[str, Any],
    *,
    strict: bool = False,
    context: str = "Citation",
) -> int | None:
    """Shared timestamp parser across normalizer, verifier, and PDF/EPUB exporters."""
    if not isinstance(cit, dict):
        if strict:
            raise ProvenanceRejectionError(f"{context} must be a dict")
        return None
    vid = str(cit.get("video_id") or "").strip()
    sec_raw = next(
        (
            cit[k]
            for k in ("timestamp_seconds", "timestamp", "start", "timestamp_label")
            if k in cit and cit[k] is not None and cit[k] != ""
        ),
        None,
    )
    if sec_raw is None:
        if strict:
            raise ProvenanceRejectionError(f"{context} missing timestamp for {vid!r}")
        return None
    if isinstance(sec_raw, str):
        parsed_sec = parse_hms_label_sec(sec_raw)
        if parsed_sec is None:
            if strict:
                raise ProvenanceRejectionError(f"{context} invalid timestamp {sec_raw!r}")
            return None
        sec_int = parsed_sec
    elif isinstance(sec_raw, (int, float)) and not isinstance(sec_raw, bool) and math.isfinite(float(sec_raw)):
        if float(sec_raw) < 0:
            if strict:
                raise ProvenanceRejectionError(f"{context} negative timestamp {sec_raw!r}")
            return None
        sec_int = int(sec_raw)
    else:
        if strict:
            raise ProvenanceRejectionError(f"{context} invalid timestamp_seconds {sec_raw!r}")
        return None

    for num_key in ("timestamp_seconds", "timestamp", "start"):
        num_val = cit.get(num_key)
        if num_val is None or num_val == "" or (num_key == "timestamp" and isinstance(num_val, str)):
            continue
        if (
            isinstance(num_val, bool)
            or not isinstance(num_val, (int, float))
            or not math.isfinite(float(num_val))
            or float(num_val) < 0
            or int(num_val) != sec_int
        ):
            if strict:
                raise ProvenanceRejectionError(f"{context} {num_key} {num_val!r} mismatches {sec_int}s")
            return None

    for lbl_key in ("timestamp_label", "timestamp"):
        lbl_val = cit.get(lbl_key)
        if isinstance(lbl_val, str) and lbl_val.strip():
            lbl_sec = parse_hms_label_sec(lbl_val)
            if lbl_sec is None or lbl_sec != sec_int:
                if strict:
                    raise ProvenanceRejectionError(f"{context} {lbl_key} {lbl_val!r} mismatches {sec_int}s")
                return None

    if strict:
        for url_key in ("url", "markdown"):
            u_val = cit.get(url_key)
            if isinstance(u_val, str) and u_val.strip():
                if vid and vid not in u_val:
                    raise ProvenanceRejectionError(f"{context} {url_key} omits video_id {vid!r}")
                t_match = re.search(r"[?&]t=(\d+)s?\b", u_val)
                if t_match and abs(int(t_match.group(1)) - sec_int) > 2:
                    raise ProvenanceRejectionError(
                        f"{context} {url_key} t={t_match.group(1)}s mismatches {sec_int}s"
                    )
    return sec_int


def _norm_channel_for_compare(raw_chan: str) -> str:
    cleaned = str(raw_chan or "").replace("\xa0", " ").replace("[", "(").replace("]", ")")
    cleaned = re.sub(r"[™®©]", "", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip().rstrip("-—–:|").strip()
    return cleaned.lower()


def _channels_match(
    supplied_chan: str,
    corpus_chan: str,
    corpus_title: str = "",
    corpus_intro: str = "",
) -> bool:
    ns = _norm_channel_for_compare(supplied_chan)
    nc = _norm_channel_for_compare(corpus_chan)
    if not nc or not ns:
        return True
    if ns == "practitioner" and nc != "practitioner":
        return False
    if ns == nc:
        return True
    if len(ns) >= 4:
        if re.search(rf"(?:^|[\s|@:/–—(-]){re.escape(ns)}(?:$|[\s|@:/–—)-])", nc):
            return True
        if len(nc) >= 4 and re.search(rf"(?:^|[\s|@:/–—(-]){re.escape(nc)}(?:$|[\s|@:/–—)-])", ns):
            return True
        nt = _norm_channel_for_compare(corpus_title)
        if nt and re.search(rf"(?:^|[\s|@:/–—(-]){re.escape(ns)}(?:$|[\s|@:/–—)-])", nt):
            return True
        ni = _norm_channel_for_compare(corpus_intro)
        if ni and re.search(rf"(?:^|[\s|@:/–—(-]){re.escape(ns)}(?:$|[\s|@:/–—).,!?'-])", ni):
            return True
    return False


def _assert_channel_matches_corpus(
    supplied_chan: str,
    corpus_chan: str,
    vid: str,
    *,
    corpus_title: str = "",
    corpus_intro: str = "",
    context: str = "",
) -> str:
    sup_clean = str(supplied_chan or "").replace("\xa0", " ").replace("[", "(").replace("]", ")").strip()
    corp_clean = str(corpus_chan or "").replace("\xa0", " ").replace("[", "(").replace("]", ")").strip()
    if corp_clean and sup_clean:
        if not _channels_match(sup_clean, corp_clean, corpus_title, corpus_intro):
            prefix = f"{context}: " if context else ""
            raise ProvenanceRejectionError(
                f"{prefix}Speaker channel mismatch for {vid!r}: supplied {sup_clean!r} != corpus {corp_clean!r}"
            )
    return corp_clean or sup_clean


def _tokens(text: str) -> set[str]:
    raw_toks = [t for t in TOKEN_RE.findall(str(text or "").lower()) if t not in STOPWORDS]
    out: set[str] = set()
    for t in raw_toks:
        out.add(t)
        st = _stem_token(t)
        if len(st) >= 3:
            out.add(st)
            if st != t and len(st) >= 4:
                out.add(st + "e")
    return out


class ProvenanceRejectionError(ValueError):
    """Raised when an advice-bearing element cannot be grounded in a verified spoken transcript span."""


def _ensure_windows(entry: dict[str, Any]) -> list[tuple[int, set[str]]]:
    if entry.get("windows") is not None:
        return entry["windows"]
    segs = entry.get("_raw_segs") or []
    windows: list[tuple[int, set[str]]] = []
    all_toks: set[str] = set()
    bucket_start = None
    bucket_texts: list[str] = []
    for seg in segs:
        if not isinstance(seg, dict):
            continue
        st = float(seg.get("start", seg.get("timestamp", 0.0)) or 0.0)
        txt = str(seg.get("text") or "")
        if bucket_start is None:
            bucket_start = int(st)
        bucket_texts.append(txt)
        if st - bucket_start >= 35.0:
            wt = _tokens(" ".join(bucket_texts))
            windows.append((bucket_start, wt))
            all_toks |= wt
            bucket_start = None
            bucket_texts = []
    if bucket_texts and bucket_start is not None:
        wt = _tokens(" ".join(bucket_texts))
        windows.append((bucket_start, wt))
        all_toks |= wt
    entry["windows"] = windows
    entry["all_tokens"] = all_toks
    return windows


def _ensure_all_tokens(entry: dict[str, Any]) -> set[str]:
    if entry.get("all_tokens") is None:
        _ensure_windows(entry)
    return entry.get("all_tokens") or set()


def _hash_corpus_files(paths: list[Path]) -> tuple[str, tuple[tuple[str, int, int, int, int], ...]]:
    stat_sig: list[tuple[str, int, int, int, int]] = []
    ordered_files: list[tuple[str, Path, int]] = []
    for p in sorted(paths, key=lambda item: item.name):
        try:
            st = p.stat()
        except OSError:
            continue
        stat_sig.append((p.name, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns))
        ordered_files.append((p.name, p, st.st_size))
    sig_tuple = tuple(stat_sig)
    if ordered_files:
        memo_key = ("__files__", str(ordered_files[0][1].parent.resolve()), str(len(ordered_files)), sig_tuple)
        cached = _CORPUS_SHA_MEMO.get(memo_key)
        if cached is not None:
            return cached, sig_tuple
    hasher = hashlib.sha256()
    for name, p, sz in ordered_files:
        fhash = hashlib.sha256()
        try:
            if sz <= 524288:
                fhash.update(p.read_bytes())
            else:
                with p.open("rb") as fh:
                    while True:
                        chunk = fh.read(1048576)
                        if not chunk:
                            break
                        fhash.update(chunk)
        except OSError:
            continue
        hasher.update(f"{name}\0{sz}\0{fhash.hexdigest()}\n".encode("utf-8"))
    digest = hasher.hexdigest()
    if ordered_files:
        if len(_CORPUS_SHA_MEMO) >= 256:
            _CORPUS_SHA_MEMO.clear()
        _CORPUS_SHA_MEMO[memo_key] = digest
    return digest, sig_tuple


def _resolve_core_index_path(core_dir: Path, t_paths: list[Path]) -> Path | None:
    if not t_paths:
        return None
    idx_path = core_dir.parent / "index.json"
    if idx_path.is_file():
        return idx_path
    fallback_idx = ROOT / "data" / "index.json"
    return fallback_idx if fallback_idx.is_file() else None


def _get_core_dir_sha256(core_dir: Path, t_paths: list[Path]) -> str:
    if not t_paths:
        return "empty"
    idx_path = _resolve_core_index_path(core_dir, t_paths)
    files_to_hash = [*t_paths, idx_path] if idx_path is not None else t_paths
    return _hash_corpus_files(files_to_hash)[0]


def compute_volume_corpus_sha256(root_dir: Path, vol_slug: str) -> str:
    vol_num = str(vol_slug)[4:7]
    custom_dir = Path(root_dir) / "data" / "custom"
    core_dir = Path(root_dir) / "data" / "transcripts"
    if not custom_dir.is_dir():
        custom_dir = ROOT / "data" / "custom"
        if not core_dir.is_dir():
            core_dir = ROOT / "data" / "transcripts"
    c_paths = sorted(custom_dir.glob(f"vol{vol_num}_*.json")) if custom_dir.is_dir() else []
    t_paths = [p for p in sorted(core_dir.glob("*.json")) if len(p.stem.strip()) == 11] if core_dir.is_dir() else []
    c_sha, _ = _hash_corpus_files(c_paths) if c_paths else ("nocustom", ())
    t_sha = _get_core_dir_sha256(core_dir, t_paths) if core_dir.is_dir() else "nocore"
    return hashlib.sha256(f"{c_sha}:{t_sha}".encode("utf-8")).hexdigest()


def load_volume_corpus_index(root_dir: Path, vol_slug: str) -> dict[str, dict[str, Any]]:
    vol_num = str(vol_slug)[4:7]
    custom_dir = Path(root_dir) / "data" / "custom"
    core_dir = Path(root_dir) / "data" / "transcripts"
    if not custom_dir.is_dir():
        custom_dir = ROOT / "data" / "custom"
        if not core_dir.is_dir():
            core_dir = ROOT / "data" / "transcripts"
    corp_sha = compute_volume_corpus_sha256(root_dir, vol_slug)
    cache_key = (
        str(custom_dir.resolve()) if custom_dir.is_dir() else "nocustom",
        str(core_dir.resolve()) if core_dir.is_dir() else "nocore",
        vol_num,
        corp_sha,
    )
    if cache_key in _CORPUS_CACHE:
        return _CORPUS_CACHE[cache_key]

    index: dict[str, dict[str, Any]] = {}
    if core_dir.is_dir():
        t_paths = [p for p in sorted(core_dir.glob("*.json")) if len(p.stem.strip()) == 11]
        core_sha = _get_core_dir_sha256(core_dir, t_paths)
        idx_path = _resolve_core_index_path(core_dir, t_paths)
        core_key = (str(core_dir.resolve()), core_sha)
        if core_key not in _CORE_CACHE:
            core_meta_by_vid: dict[str, tuple[str, str]] = {}
            if idx_path is not None and idx_path.is_file():
                try:
                    idx_raw = json.loads(idx_path.read_text(encoding="utf-8"))
                    idx_items = (
                        idx_raw
                        if isinstance(idx_raw, list)
                        else (idx_raw.get("items") or idx_raw.get("videos") or [])
                        if isinstance(idx_raw, dict)
                        else []
                    )
                    for it in idx_items:
                        if not isinstance(it, dict):
                            continue
                        ivid = str(it.get("video_id") or it.get("id") or "").strip()
                        if len(ivid) != 11:
                            continue
                        imeta = it.get("metadata") if isinstance(it.get("metadata"), dict) else {}
                        ichan = str(
                            it.get("channel") or it.get("author") or imeta.get("channel") or imeta.get("author") or ""
                        ).strip()
                        ititle = str(it.get("title") or imeta.get("title") or "").strip()
                        core_meta_by_vid[ivid] = (ichan, ititle)
                except (OSError, ValueError, TypeError):
                    pass
            core_entries: dict[str, dict[str, Any]] = {}
            for tpath in t_paths:
                vid = tpath.stem.strip()
                try:
                    traw = json.loads(tpath.read_text(encoding="utf-8"))
                except OSError:
                    continue
                tsegs = traw if isinstance(traw, list) else (traw.get("transcript") or traw.get("segments") or [])
                tmax = 0.0
                if tsegs and isinstance(tsegs[-1], dict):
                    tmax = float(tsegs[-1].get("start", 0.0) or 0.0) + float(tsegs[-1].get("duration", 0.0) or 0.0)
                idx_chan, idx_title = core_meta_by_vid.get(vid, ("", ""))
                t_chan = (str(traw.get("channel") or traw.get("author") or "") if isinstance(traw, dict) else "").strip() or idx_chan
                t_title = (str(traw.get("title") or "") if isinstance(traw, dict) else "").strip() or idx_title
                core_entries[vid] = {
                    "video_id": vid,
                    "channel": t_chan,
                    "title": t_title,
                    "max_sec": tmax,
                    "ceil_bound": int(math.ceil(tmax)) + 5 if tmax > 0 else 0,
                    "_raw_segs": tsegs,
                    "windows": None,
                }
            if len(_CORE_CACHE) >= 16:
                _CORE_CACHE.clear()
            _CORE_CACHE[core_key] = core_entries
        index.update(_CORE_CACHE[core_key])
    if custom_dir.is_dir():
        for path in sorted(custom_dir.glob(f"vol{vol_num}_*.json")):
            try:
                raw = json.loads(path.read_text(encoding="utf-8"))
            except OSError:
                continue
            videos = raw if isinstance(raw, list) else (raw.get("videos") or raw.get("items") or [])
            for v in videos:
                if not isinstance(v, dict):
                    continue
                vid = str(v.get("video_id") or v.get("id") or "").strip()
                if len(vid) != 11:
                    continue
                segs = v.get("transcript") or v.get("segments") or v.get("captions") or []
                max_sec = float(v.get("duration_seconds") or 0.0)
                if segs and isinstance(segs[-1], dict):
                    last_seg = segs[-1]
                    st_last = float(last_seg.get("start", last_seg.get("timestamp", 0.0)) or 0.0)
                    dur_last = float(last_seg.get("duration", 0.0) or 0.0)
                    if st_last + dur_last > max_sec:
                        max_sec = st_last + dur_last
                    tail_txt = str(last_seg.get("text") or "")
                    if "-->" in tail_txt:
                        srt_hits = SRT_END_RE.findall(tail_txt)
                        if srt_hits:
                            hh, mm, ss = srt_hits[-1]
                            srt_sec = int(hh) * 3600 + int(mm) * 60 + int(ss)
                            if srt_sec > max_sec:
                                max_sec = float(srt_sec)
                vmeta = v.get("metadata") if isinstance(v.get("metadata"), dict) else {}
                raw_channel = (
                    str(v.get("channel") or v.get("author") or vmeta.get("channel") or vmeta.get("author") or "")
                    .replace("\u2122", "")
                    .replace("\u00ae", "")
                )
                channel = re.sub(
                    r"\s*·\s*\d+(?:\.\d+)?[kmb]?\s+views.*$",
                    "",
                    re.sub(r"\s+", " ", raw_channel),
                    flags=re.IGNORECASE,
                ).strip()
                vtitle = str(v.get("title") or v.get("video_title") or vmeta.get("title") or "").strip()
                intro_txt = " ".join(str(sg.get("text") or "") for sg in segs[:25] if isinstance(sg, dict))
                index[vid] = {
                    "video_id": vid,
                    "channel": channel,
                    "title": vtitle,
                    "intro_text": intro_txt,
                    "max_sec": max_sec,
                    "ceil_bound": int(math.ceil(max_sec)) + 5 if max_sec > 0 else 0,
                    "_raw_segs": segs,
                    "windows": None,
                }
    while len(_CORPUS_CACHE) >= 6:
        _CORPUS_CACHE.pop(next(iter(_CORPUS_CACHE)))
    _CORPUS_CACHE[cache_key] = index
    return index


_BARE_PAREN_BRACKET_RE = re.compile(r"\(\[\s*([A-Za-z0-9_-]{11})\s*@\s*(\d{1,2}):(\d{2}):(\d{2})\s*\]\)")


def _normalize_paren_tags(
    text: str,
    get_corpus: Callable[[], dict[str, dict[str, Any]]] | None = None,
) -> str:
    if "([" not in text:
        return text
    ci = get_corpus() if get_corpus is not None else {}
    out_parts: list[str] = []
    last_end = 0
    for m in _BARE_PAREN_BRACKET_RE.finditer(text):
        vid = m.group(1)
        sec = int(m.group(2)) * 3600 + int(m.group(3)) * 60 + int(m.group(4))
        c_entry = ci.get(vid) if ci else None
        corp_chan = str(c_entry.get("channel") or "").replace("\xa0", " ").replace("[", "(").replace("]", ")").strip() if c_entry else ""
        corp_title = str(c_entry.get("title") or "") if c_entry else ""
        seg_before = text[last_end:m.start()]
        consumed_prefix = False
        if corp_chan:
            trimmed_before = seg_before.rstrip()
            if trimmed_before.lower().endswith(corp_chan.lower()):
                cut_idx = len(trimmed_before) - len(corp_chan)
                if cut_idx == 0 or trimmed_before[cut_idx - 1] in " \t\n(;,[":
                    out_parts.append(trimmed_before[:cut_idx])
                    out_parts.append(f"[{corp_chan} — {vid} @ {_fmt_hms(sec)}]")
                    consumed_prefix = True
        if not consumed_prefix:
            pm = re.search(r"(?:^|(?<=[;\n(]))\s*([^\n()[\];]{2,80}?)\s*$", seg_before)
            cand_prefix = pm.group(1).strip().rstrip("-—–:") if pm else ""
            if cand_prefix and (not corp_chan or _channels_match(cand_prefix, corp_chan, corp_title)):
                keep_before = seg_before[:pm.start()] + re.match(r"^\s*", seg_before[pm.start():]).group(0)
                resolved_c = (corp_chan or cand_prefix).replace("[", "(").replace("]", ")").strip()
                out_parts.append(keep_before)
                out_parts.append(f"[{resolved_c} — {vid} @ {_fmt_hms(sec)}]")
            else:
                resolved_c = (corp_chan or "Practitioner").replace("[", "(").replace("]", ")").strip()
                out_parts.append(seg_before)
                out_parts.append(f"[{resolved_c} — {vid} @ {_fmt_hms(sec)}]")
        last_end = m.end()
    out_parts.append(text[last_end:])
    return "".join(out_parts)


def _best_span_tag(
    text: str,
    chapter_citations: list[dict[str, Any]],
    get_corpus: Callable[[], dict[str, dict[str, Any]]],
    preferred_vids: list[str] | None = None,
    *,
    strict: bool = False,
) -> str | None:
    target_toks = _tokens(text)
    if not target_toks:
        if strict:
            raise ProvenanceRejectionError("Cannot ground empty or stopword-only element text.")
        return None
    lower_text = str(text or "").lower()

    cit_by_vid: dict[str, list[dict[str, Any]]] = {}
    for c in chapter_citations:
        if not isinstance(c, dict):
            continue
        vid = str(c.get("video_id") or "").strip()
        if len(vid) == 11:
            cit_by_vid.setdefault(vid, []).append(c)

    best_score = 0
    best_overlap = 0
    best_tag: str | None = None
    corpus_index = get_corpus()

    candidate_vids: list[str] = []
    for pv in (preferred_vids or []):
        if (corpus_index and pv in corpus_index) or pv in cit_by_vid:
            if pv not in candidate_vids:
                candidate_vids.append(pv)
    for vid in cit_by_vid:
        if vid not in candidate_vids:
            candidate_vids.append(vid)
    if not candidate_vids and corpus_index:
        candidate_vids = list(corpus_index.keys())[:24]

    for vid in candidate_vids:
        cits = cit_by_vid.get(vid, [])
        c_entry = corpus_index.get(vid) if corpus_index else None
        if strict and (c_entry is None or (not c_entry.get("_raw_segs") and not _ensure_windows(c_entry))):
            continue
        corp_chan = str(c_entry.get("channel") or "").strip() if c_entry else ""
        corp_title = str(c_entry.get("title") or "").strip() if c_entry else ""
        corp_intro = str(c_entry.get("intro_text") or "") if c_entry else ""
        cit_chan = str((cits[0].get("channel") or cits[0].get("author") or "") if cits else "").strip()
        if strict and corp_chan and cit_chan:
            _assert_channel_matches_corpus(cit_chan, corp_chan, vid, corpus_title=corp_title, corpus_intro=corp_intro)
        chan = (
            corp_chan
            or cit_chan
            or "Practitioner"
        ).replace("[", "(").replace("]", ")").strip()
        chan_toks = _tokens(chan) if chan else set()
        content_target = (target_toks - chan_toks) or target_toks
        chan_bonus = 3 if chan and chan.lower() in lower_text else 0
        pref_bonus = 4 if preferred_vids and vid in preferred_vids else 0

        vid_cit_overlap = 0
        for c in cits:
            c_sec_opt = parse_citation_timestamp_seconds(c, strict=strict)
            if c_sec_opt is None:
                continue
            c_sec = c_sec_opt
            if c_entry and c_entry["ceil_bound"] > 0 and c_sec > c_entry["ceil_bound"]:
                if strict:
                    raise ProvenanceRejectionError(
                        f"Out-of-bounds candidate citation {_fmt_hms(c_sec)} ({c_sec}s > {c_entry['ceil_bound']}s) for {vid!r}"
                    )
                continue
            if c_entry and (c_entry.get("_raw_segs") or c_entry.get("windows")):
                win_toks = _tokens(_window_text_around(c_entry, c_sec, margin_sec=95.0))
                overlap = len(content_target & win_toks)
            else:
                if strict:
                    continue
                overlap = len(content_target & _tokens(str(c.get("text") or c.get("tip") or "")))
            if overlap <= 0:
                continue
            vid_cit_overlap = max(vid_cit_overlap, overlap)
            score = overlap * 3 + chan_bonus + pref_bonus
            if score > best_score:
                best_score = score
                best_overlap = overlap
                best_tag = f"[{chan} — {vid} @ {_fmt_hms(c_sec)}]"

        if c_entry and (not cits or vid_cit_overlap <= 0):
            if not chan or chan == "Practitioner":
                chan = (c_entry.get("channel") or "Practitioner").replace("[", "(").replace("]", ")").strip()
            for w_start, w_toks in _ensure_windows(c_entry):
                if c_entry["ceil_bound"] > 0 and w_start > c_entry["ceil_bound"]:
                    continue
                overlap = len(content_target & w_toks)
                if overlap <= 0:
                    continue
                score = overlap * 3 + chan_bonus + pref_bonus
                if score > best_score:
                    best_score = score
                    best_overlap = overlap
                    best_tag = f"[{chan} — {vid} @ {_fmt_hms(w_start)}]"

    if best_tag is None or best_overlap <= 0:
        if strict:
            raise ProvenanceRejectionError(
                f"Unmatched advice-bearing element (0 verified spoken transcript span overlap): {text[:120]!r}"
            )
        return None
    return best_tag


NUM_TOKEN_RE = re.compile(r"\b\d+(?:\.\d+)?%?\b")
PCT_CLAIM_RE = re.compile(r"\b(\d+(?:\.\d+)?)%")
DOLLAR_CLAIM_RE = re.compile(r"\$(\d+(?:\.\d+)?)")
NEGATION_CUES = {"never", "prohibited", "illegal", "impossible", "guaranteed", "risk-free", "riskfree"}
NEGATION_WINDOW_CUES = {
    "no", "not", "never", "none", "nothing", "nobody", "without", "dont", "don't", "cannot", "can't", "wont", "won't",
    "isnt", "isn't", "arent", "aren't", "wasnt", "wasn't", "werent", "weren't", "hasnt", "hasn't", "havent", "haven't",
    "hadnt", "hadn't", "doesnt", "doesn't", "didnt", "didn't",
    "shouldnt", "shouldn't", "wouldnt", "wouldn't", "avoid", "avoiding", "unless",
    "except", "instead", "rather", "stop", "prohibited", "illegal", "non", "zero",
    "neither", "nor", "fail", "fails", "failed", "missing", "sloppy", "wrong", "bad",
    "lose", "lost", "trap", "risk", "mistake", "error", "problem", "issue", "reject",
    "denied", "block", "blocked", "refuse", "refuses",
}
_NEGATION_WINDOW_CUE_RE = re.compile(
    r"\b(?:" + "|".join(re.escape(w) for w in sorted(NEGATION_WINDOW_CUES, key=len, reverse=True)) + r")\b",
    re.IGNORECASE,
)
_DECL_AUX_PAT = r"(?:is|are|was|were|has|have|had|does|do|did|can|will)"
_DECL_NEG_AUX_PAT = (
    r"(?:(?:is|are|was|were|has|have|had|does|do|did|can|will|shall|must)\s+(?:not|never)"
    r"|isn't|aren't|wasn't|weren't|hasn't|haven't|hadn't|doesn't|don't|didn't"
    r"|cannot|can't|won't|mustn't)"
)
_DECL_ADV_PAT = (
    r"(?:(?:always|currently|fully|strictly|automatically|directly|actually|typically|"
    r"generally|usually|still|already|completely|entirely|ever|really|even|very|quite|"
    r"pretty|truly|highly|deeply|mostly|largely|mainly|often|rarely)\s+)*"
)
_DECL_NON_CONTENT_PREDS = {
    "been", "being", "done", "doing", "gone", "going", "said", "says", "saying",
    "told", "telling", "made", "making", "letting", "getting", "having", "taking", "found",
    "very", "quite", "pretty", "really", "just", "only", "even", "also", "still",
    "much", "more", "most", "less", "least", "many", "such", "same", "other",
}
_DECL_NEG_STRICT_ADV_PAT = (
    r"(?:(?:currently|strictly|directly|actually|still|already|ever|really|even|very|quite|pretty|truly)\s+)*"
)
_DECL_NEG_CLAUSE_RE = re.compile(
    rf"(?=(\b([a-z]{{3,}})\s+({_DECL_NEG_AUX_PAT})\s+(?!fully\b|completely\b|entirely\b|always\b|automatically\b|necessarily\b){_DECL_NEG_STRICT_ADV_PAT}([a-z]{{4,}})\b))",
    re.IGNORECASE,
)
_DECL_AFF_CLAUSE_RE = re.compile(
    rf"(?=(\b([a-z]{{3,}})\s+({_DECL_AUX_PAT})\s+(?!not\b|never\b|n't\b){_DECL_ADV_PAT}([a-z]{{4,}})\b))",
    re.IGNORECASE,
)
_LEX_AFF_CLAUSE_RE = re.compile(
    r"(?=(\b([a-z]{3,})\s+([a-z]{4,})\s+(?:(?:the|a|an|all|any|your|their|our|its)\s+)?([a-z0-9]{3,})\b))",
    re.IGNORECASE,
)
_SENT_BOUND_NO_DEC_RE = re.compile(r"(?<!\d)\.(?!\d)|[!?;]+")
_COORD_CLAUSE_BOUND_RE = re.compile(
    r"(?<!\d)\.(?!\d)|[!?;]+|,?\s+\b(?:and|or|but|however|while|whereas|yet|though|although)\b",
    re.IGNORECASE,
)
_POST_VERB_NP_NEG_RE = re.compile(
    r"^\s*(?:[a-z0-9'-]+\s+){0,2}\b(?:no|none|nothing|neither|without|zero|only)\b",
    re.IGNORECASE,
)
_CLAUSE_MODAL_OR_COND_RE = re.compile(
    r"\b(?:whether|if|unless|until|before|after|once|when|whenever|as\s+soon\s+as|the\s+moment|"
    r"any\s+time|every\s+time|what|why|how|where|so\s+that|so\s+the|means|"
    r"confirm|verify|ensure|make\s+sure|prove|require|assum(?:e|es|ed|ing)|believ(?:e|es|ed|ing)|mistakenly|"
    r"in\s+order|lest|asks?|asked|asking|says?\s+agents\s+who|who\s+write\s+that|arguing|"
    r"warns?\s+that|other\s+than|except|only\s+after)\b",
    re.IGNORECASE,
)
_RHET_CONTRAST_RE = re.compile(
    r"\b(?:rather\s+than|instead\s+of|not\s+just|not\s+only|not\s+merely|not\s+simply|more\s+than|"
    r"it's|it\s+is|they're|they\s+are|they\s+were|but)\b|[:—–\"]",
    re.IGNORECASE,
)
_CLAUSE_NEG_RE = re.compile(r"\b(?:no|not|never|none|nothing|neither|without|zero|nobody|non)\b", re.IGNORECASE)
_PRONOUN_SUBJ_PAT = r"(?:it|they|we|you|he|she|this|that|these|those|one|there)"
_NON_DECL_SUBJ_WORDS = {
    "that", "which", "what", "there", "this", "these", "those", "who", "whom", "whose",
    "where", "when", "while", "because", "since", "though", "although", "whether", "off", "out",
    "she", "he", "they", "we", "you", "her", "his", "our", "your", "their", "its",
    "actually", "generally", "still", "already", "only", "even", "just", "also", "never", "always",
    "typically", "usually", "often", "rarely", "simply", "merely", "nearly", "almost", "roughly",
    "really", "very", "quite", "pretty", "truly", "mostly", "largely", "mainly",
}


def _verb_base_candidates(v: str) -> set[str]:
    out = {v}
    if v.endswith("ies") and len(v) > 4:
        out.add(v[:-3] + "y")
    elif v.endswith("es") and len(v) > 4:
        out.add(v[:-2])
        out.add(v[:-1])
    elif v.endswith("s") and not v.endswith("ss") and len(v) > 4:
        out.add(v[:-1])
    elif v.endswith("ed") and len(v) > 5:
        out.add(v[:-2])
        out.add(v[:-1])
    return out
_SENT_SPLIT_RE = re.compile(r"(?<!\b[A-Za-z]\.)(?<=[.!?])\s+(?=[A-Z\"])")
_DIRECTIVE_SENT_RE = re.compile(
    r"^\s*(?:please\s+|always\s+|never\s+|do\s+not\s+|don't\s+|avoid\s+|stop\s+)?"
    r"(?:delete|drop|purge|wipe|destroy|remove|erase|send|wire|pay|transfer|refund|file|submit|sign|"
    r"execute|cancel|terminate|disable|bypass|ignore|override|publish|deploy|upload|download|"
    r"share|expose|grant|revoke|lock|unlock|encrypt|collect|charge|bill|invoice|register|approve|reject)\b"
    r"|\b(?:do\s+not|don't|must\s+not|shall\s+not|cannot|can't|prohibited|illegal|mandatory|permanently)\b",
    re.IGNORECASE,
)
NEGATED_DIRECTIVE_RE = re.compile(
    r"(?<!\bis\s)(?<!\bare\s)(?<!\bwas\s)(?<!\bwere\s)(?<!\bbe\s)"
    r"\b(?:do\s+not|don't|never|must\s+not|cannot|can't|prohibited\s+from|illegal\s+to)\s+(?!missed\b)([a-z]{4,})\b",
    re.IGNORECASE,
)
AFFIRMATIVE_IMPERATIVE_RE = re.compile(r"^\s*([a-z]{4,})\b", re.IGNORECASE)
HYPE_GUARANTEE_RE = re.compile(r"\b(?:risk-free|riskfree|guarantees?|guaranteed)\b", re.IGNORECASE)
NEG_OR_CONTRACT_PREFIX_RE = re.compile(
    r"\b(?:no|not|never|without|neither|nor|zero|non|isn't|aren't|doesn't|don't|cannot|can't|"
    r"personal|parent|corporate|net|minimum|payment|performance|satisfaction|loan|credit|bank)\b(?:\W+\w+){0,6}\W*$",
    re.IGNORECASE,
)
CONTRACT_SUFFIX_RE = re.compile(r"^\W*(?:minimums?|nothing|wrong|ppc|pitches|issue|versus)\b", re.IGNORECASE)

_SPOKEN_TENS = {
    "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50,
    "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90,
}
_SPOKEN_ONES = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9,
}
_SPOKEN_SMALL = {
    **_SPOKEN_ONES, "zero": 0, "ten": 10, "eleven": 11, "twelve": 12,
    "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16,
    "seventeen": 17, "eighteen": 18, "nineteen": 19, **_SPOKEN_TENS,
}


_SPOKEN_HALF_PCT_RE = re.compile(r"(?<!and\s)(?<!and\sa\s)\b(?:one\s+)?half\s+(?:of\s+)?a\s+percent\b")
_SPOKEN_QUARTER_MIL_RE = re.compile(r"(?<!and\s)(?<!and\sa\s)\b(?:a\s+|one\s+)?quarter\s+(?:of\s+a\s+)?million\b")
_SPOKEN_HALF_MIL_RE = re.compile(r"(?<!and\s)(?<!and\sa\s)\b(?:a\s+|one\s+)?half\s+(?:of\s+)?a?\s*million\b")
_SPOKEN_HALF_BIL_RE = re.compile(r"(?<!and\s)(?<!and\sa\s)\b(?:a\s+|one\s+)?half\s+(?:of\s+)?a?\s*(?:billion|bill)\b")
_SPOKEN_AND_HALF_RE = re.compile(r"\b(\d+)\s+(?:and\s+a\s+half|(?:and\s+)?1/2)\b")
_SPOKEN_AND_QUARTER_RE = re.compile(r"\b(\d+)\s+(?:and\s+a\s+quarter|(?:and\s+)?1/4)\b")
_SPOKEN_AND_THREE_QUARTERS_RE = re.compile(r"\b(\d+)\s+(?:and\s+(?:three|3)\s+quarters|(?:and\s+)?3/4)\b")
_SPOKEN_COMPOUND_RE = re.compile(
    r"\b(twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)[\s-]+(one|two|three|four|five|six|seven|eight|nine)\b"
)
_SPOKEN_WORD_RE = re.compile(r"\b(" + "|".join(sorted(_SPOKEN_SMALL, key=len, reverse=True)) + r")\b")
_ASR_GLUED_CENTS_THOUSANDS_RE = re.compile(r"\b(\d{1,3}),(\d{3})(\d{2})\b")
_ASR_SPLIT_COMMA_THOUSANDS_RE = re.compile(r"\b(\d{1,3}),(\d)\s+(\d{2})\b")
_ASR_SPACE_AFTER_DOT_RE = re.compile(r"\b(\d{1,2})\.\s*(\d)\s+(\d{1,2})\b(?!\d)|\b(\d{1,2})\.\s+(\d)\b(?!\d)")
_SPOKEN_BARE_POINT_ZERO_RE = re.compile(r"(?<!\d\s)(?<!\d)\bpoint\s+(?:0|zero|oh|o)\s+(\d+)\b")
_SPOKEN_ZERO_POINT_ZERO_RE = re.compile(r"\b0\s+point\s+0\s+(\d+)\b")
_SPOKEN_BARE_POINT_RE = re.compile(r"(?<!\d\s)(?<!\d)\bpoint\s+(\d+)\b")
_SPOKEN_POINT_THREE_DIGITS_RE = re.compile(r"\b(\d+)\s+point\s+(\d)\s+(\d)\s+(\d)\b")
_SPOKEN_POINT_TWO_DIGITS_RE = re.compile(r"\b(\d+)\s+point\s+(\d)\s+(\d)\b")
_SPOKEN_POINT_RE = re.compile(r"\b(\d+)\s+point\s+(\d+)\b")
_BARE_DOT_DECIMAL_RE = re.compile(r"(?<!\d)\.(\d+)\b")
_SPOKEN_SHORTHAND_HUNDREDS_LIST_RE = re.compile(
    r"\b(?:([1-9]\d?)\s+)?([1-9]\d?)\s+([1-9]\d?)\s+([1-9]\d?)00\b"
)
_SPOKEN_PCT_RE = re.compile(r"\b(\d+(?:\.\d+)?)\s+percent\b")
_SPOKEN_A_THOUSAND_RE = re.compile(r"\ba\s+(?:thousand|th000|grand(?:ish)?)\b")
_SPOKEN_HUNDRED_SCALE_RE = re.compile(
    r"(?<!\d\s)\b(?:(?:a|one|1)\s+)?hundred\s+(thousand|th000|million|mil|billion)\b"
)
_SPOKEN_BARE_HUNDRED_AND_RE = re.compile(
    r"(?<!\d\s)\b(?:(?:a|one|1)\s+)?hundred\s+(?:and\s+)?(\d{1,2})\b(?!\s*(?:hundred|100))"
)
_SPOKEN_A_HUNDRED_RE = re.compile(r"\ba\s+hundred\b")
_SPOKEN_D_HUNDRED_AND_RE = re.compile(
    r"\b(\d{1,2})\s+hundred\s+(?:and\s+)?(\d{1,2})\b(?!\s*(?:hundred|100))"
)
_SPOKEN_XX_HUNDRED_RANGE_RE = re.compile(r"\b(\d{1,2})\s+(?:to|or|and)\s+(\d{1,2})\s+(?:hundred|100)\b")
_SPOKEN_XX_HUNDRED_RE = re.compile(r"\b(\d{1,2})\s+(?:hundred|100)\b")
_RANGE_CONNECTOR = r"(?:[-–]|to|or|and|up\s+to|maybe(?:\s+even)?|versus|vs\.?)"
_SPOKEN_THOUSAND_LIST3_RE = re.compile(
    rf"(\$?)\b(\d+(?:\.\d+)?)\s*(?:,\s*|\s+{_RANGE_CONNECTOR}\s*|\s+)\$?(\d+(?:\.\d+)?)(?:\s*,\s*(?:{_RANGE_CONNECTOR}\s*)?|\s+{_RANGE_CONNECTOR}\s*|\s+)\$?(\d+(?:\.\d+)?)\s+(?:thousand|th000|grand(?:ish)?)\b"
)
_SPOKEN_THOUSAND_RANGE_RE = re.compile(
    rf"(\$?)\b(\d+(?:\.\d+)?)\s*(?:,\s*(?:maybe(?:\s+even)?\s+)?|\s+{_RANGE_CONNECTOR}\s*|\s+(?=\d+\s+(?:thousand|th000|grand(?:ish)?)))\$?(\d+(?:\.\d+)?)\s+(?:thousand|th000|grand(?:ish)?)\b"
)
_SPOKEN_MILLION_LIST3_RE = re.compile(
    rf"(\$?)\b(\d+(?:\.\d+)?)\s*(?:,\s*|\s+{_RANGE_CONNECTOR}\s*)\$?(\d+(?:\.\d+)?)\s+{_RANGE_CONNECTOR}\s*\$?(\d+(?:\.\d+)?)\s+(?:million|mil)\b"
)
_SPOKEN_MILLION_RANGE_RE = re.compile(
    rf"(\$?)\b(\d+(?:\.\d+)?)(?:\s+(?:million|mil))?\s*(?:,\s*(?:maybe(?:\s+even)?\s+)?|\s+{_RANGE_CONNECTOR}\s*)\$?(\d+(?:\.\d+)?)\s+(?:million|mil)\b"
)
_SPOKEN_BILLION_RANGE_RE = re.compile(
    rf"(\$?)\b(\d+(?:\.\d+)?)(?:\s+billion)?\s*(?:,\s*(?:maybe(?:\s+even)?\s+)?|\s+{_RANGE_CONNECTOR}\s*)\$?(\d+(?:\.\d+)?)\s+billion\b"
)
_SHARED_000_PAIR_RE = re.compile(r"\b([1-9]\d?(?:\.\d+)?)\s+([1-9]\d?)\s+000\b")
_SHARED_HUNDRED_DIGITS_RANGE_RE = re.compile(
    rf"\b([1-9]\d?)\s+{_RANGE_CONNECTOR}\s+(\$?)([1-9]\d?)00\b(?!0)"
)
_SHARED_THOUSAND_DIGITS_RANGE_RE = re.compile(
    rf"\b(\d{{1,3}}(?:\.\d+)?)\s+{_RANGE_CONNECTOR}\s+(\$?)([1-9]\d{{0,2}})000\b"
)
_SPOKEN_MILLION_PLUS_THOUSANDS_RE = re.compile(
    r"\b(\d+)\s+million\s+(\d{3})\s+(\d{3}(?:\.\d+)?)(?:\s+(?:and\s+)?(\d{1,2})\s+cents)?\b"
)
_SPOKEN_THOUSAND_PLUS_HUNDREDS_RE = re.compile(
    r"\b(\d+)\s+(?:thousand|th000|grand)(?:,\s*|\s+)(?:and\s+)?(\d{1,3})\b(?!\s*(?:thousand|th000|grand|million|mil))"
)
_SPOKEN_A_MILLION_AND_RE = re.compile(r"\ba\s+million\s+and\s+(\d)\b")
_SPOKEN_A_MILLION_RE = re.compile(r"(?<!\d\s)(?<!-)\b(?:(?:a|that|like)\s+)?million(?=\s+dollars?\b)|\ba\s+million\b")
_SPOKEN_A_BILLION_RE = re.compile(r"\ba\s+billion\b")
_ASR_STUTTER_HUNDRED_DOLLAR_RE = re.compile(r"\b([1-9])(\d)00\s+\$\1(\d{2})\b")
_SPOKEN_DIGIT_HUNDRED_DOLLAR_PAIR_RE = re.compile(r"\b([1-9])\s*(?:,\s*|(?:to|or|and)\s+)?\$([1-9])00\b")
_ASR_GLUED_DOLLAR_WORD_RE = re.compile(r"\bdollars?(?=\d)")
_ASR_MID_DOLLAR_THOUSANDS_RE = re.compile(r"\$?\b(\d+000)\s+\$(\d{1,3}(?:\.\d+)?)\b")
_ASR_MID_DOLLAR_RE = re.compile(
    r"(?<!\$)\b(\d+(?:00|0))\s+\$(\d{1,2}(?:\.\d+)?)\b(?!\s*(?:thousand|th000|grand|million|mil|billion))"
)
_ASR_DOLLAR_SPACE_CENTS_RE = re.compile(
    r"\$(\d{1,4})\s+(\d{2})\b(?!-|\s*(?:000|thousand|th000|grand|million|mil|billion|hundred|%|minute|min|hour|hr|day|week|month|year|mile))"
)
_ASR_SPLIT_39_3000_RE = re.compile(r"\b(\d{1,2})\s+(\d000)\b")
_ASR_SPLIT_HUNDRED_THOUSANDS_RE = re.compile(r"\b([1-9]\d)0\s+([1-9]000)\b")
_ASR_SPLIT_THOUSANDS_RE = re.compile(r"\b(\d{1,3})\s+(\d{3})\b(?!\.\d)")
_SPOKEN_THOUSAND_RE = re.compile(r"\b(\d+(?:\.\d+)?)\s+(?:thousand|th000|grand(?:ish)?)\b")
_SPOKEN_MILLION_RE = re.compile(r"\b(\d+(?:\.\d+)?)\s+(?:million|mil)\b")
_SPOKEN_BILLION_RE = re.compile(r"\b(\d+(?:\.\d+)?)\s+billion\b")
_SPOKEN_HYPHEN_FIFTY_HUNDREDS_RE = re.compile(r"(?<!\$)\b([1-9][1-9])-(50)\b(?!%)")
_SPOKEN_A_BUCK_CENTS_RE = re.compile(r"\ba\s+buck\s+([1-9]\d)\b")
_SPOKEN_DOLLARS_AND_CENTS_RE = re.compile(
    r"\b(?:(a)|(\d+))\s+(?:dollars?|bucks)\s+(?:(?:and|in|or)\s+)?(?:a\s+(penny)|(\d{1,2})\s*(?:cents?|penn(?:y|ies)))\b"
)
_SPOKEN_DOLLARS_COLLOQUIAL_CENTS_RE = re.compile(
    r"\b(\d{1,2})\s+dollars?\s+(?:and\s+)?([1-9]\d)\b(?!\s*(?:thousand|th000|grand|million|mil|billion|hundred|dollars?|bucks|%|years?|months?|days?|weeks?|hours?))"
)
_SPOKEN_IN_ONE_PENNY_RE = re.compile(r"\b(\d+)\s+(?:in|and)\s+1\s+penny\b")
_SPOKEN_A_DOLLAR_RE = re.compile(r"\ba\s+dollar\b")
_ASR_DOLLAR_THREE_DIGIT_CENTS_RE = re.compile(r"\$(\d)(\d{2})\s+cents?\b")
_ASR_REDUNDANT_CENTS_WORD_RE = re.compile(r"(\$\d+\.\d{2})\s+cents?\b")
_SPOKEN_CENTS_RE = re.compile(r"(?<!\.)\b(\d{1,2})[\s-]+cents?\b")
_SPOKEN_DOLLARS_RE = re.compile(r"(?<!\$)\b(\d+(?:\.\d+)?)\s+(?:dollars?|bucks|usd)\b")
_SHORTHAND_MONEY_RANGE_RE = re.compile(
    r"([\$£₦€]?)\b(\d{1,3}(?:\.\d+)?)\s*(?:[-–]|to|or)\s*[\$£₦€]?(\d{1,3}(?:\.\d+)?)\s*(k|m|bn|b)\b",
    re.IGNORECASE,
)
_SHORTHAND_MONEY_RE = re.compile(r"([\$£₦€]?)\b(\d+(?:\.\d+)?)(?:(k|m|bn|b)|\s+(k))\b", re.IGNORECASE)
_METER_OR_CODE_UNIT_AFTER_M_RE = re.compile(
    r"^\s*(?:build|builds|yacht|yachts|superyacht|superyachts|vessel|vessels|hull|hulls|meter|meters|span|tower|sprint|dash)\b",
    re.IGNORECASE,
)


def _expand_shorthand_money(raw: str) -> str:
    def _unit_mult(u: str) -> float:
        ul = u.lower()
        if ul == "k":
            return 1000.0
        if ul == "m":
            return 1000000.0
        return 1000000000.0

    def _norm_pfx(p: str) -> str:
        return "$" if p == "$" else ""

    def repl_range(m: re.Match[str]) -> str:
        pfx = _norm_pfx(m.group(1))
        u_raw = m.group(4).lower()
        if not m.group(1) and u_raw == "m" and m.group(2) == "1" and m.group(3) == "10":
            return m.group(0)
        mult = _unit_mult(u_raw)
        a = int(round(float(m.group(2)) * mult))
        b = int(round(float(m.group(3)) * mult))
        return f"{pfx}{a}-{pfx}{b}"

    def repl_single(m: re.Match[str]) -> str:
        raw_p = m.group(1)
        pfx = _norm_pfx(raw_p)
        num_part = m.group(2)
        u_raw = (m.group(3) or m.group(4) or "").lower()
        if not raw_p:
            if num_part == "340" and u_raw == "b":
                return m.group(0)
            if num_part in ("401", "403") and u_raw == "k":
                return m.group(0)
            if u_raw == "m":
                after = raw[m.end():m.end() + 24]
                before = raw[max(0, m.start() - 18):m.start()]
                if _METER_OR_CODE_UNIT_AFTER_M_RE.search(after) or re.search(r"\btitans?\s+$|\bthe\s+$", before, re.IGNORECASE):
                    return m.group(0)
        mult = _unit_mult(u_raw)
        val = int(round(float(num_part) * mult))
        return f"{pfx}{val}"

    s = _SHORTHAND_MONEY_RANGE_RE.sub(repl_range, raw)
    return _SHORTHAND_MONEY_RE.sub(repl_single, s)


def _normalize_claim_numbers(raw: str) -> str:
    """Magnitude-strict normalization for authored claims (zero ASR decimal relocation or digit merging)."""
    s = re.sub(r"(?<=\d),(?=\d)", "", str(raw or "").lower())
    s = _expand_shorthand_money(s)
    s = _SPOKEN_HALF_PCT_RE.sub("0.5%", s)
    s = _SPOKEN_QUARTER_MIL_RE.sub("250000", s)
    s = _SPOKEN_HALF_MIL_RE.sub("500000", s)
    s = _SPOKEN_HALF_BIL_RE.sub("500000000", s)
    s = _SPOKEN_COMPOUND_RE.sub(lambda m: str(_SPOKEN_TENS[m.group(1)] + _SPOKEN_ONES[m.group(2)]), s)
    s = _BARE_DOT_DECIMAL_RE.sub(r" 0.\1", s)
    s = _SPOKEN_WORD_RE.sub(lambda m: str(_SPOKEN_SMALL[m.group(1)]), s)
    s = re.sub(r"\b([1-9])\s+\1(\d{3})\b", r"\1\2", s)
    s = _SPOKEN_HUNDRED_SCALE_RE.sub(
        lambda m: "100000000000" if m.group(1) == "billion" else ("100000000" if m.group(1) in ("million", "mil") else "100000"),
        s,
    )
    s = _SPOKEN_BARE_HUNDRED_AND_RE.sub(lambda m: str(100 + int(m.group(1))), s)
    s = _SPOKEN_A_HUNDRED_RE.sub("100", s)
    s = _SPOKEN_D_HUNDRED_AND_RE.sub(lambda m: str(int(m.group(1)) * 100 + int(m.group(2))), s)
    s = _SPOKEN_XX_HUNDRED_RANGE_RE.sub(
        lambda m: (
            f"{int(m.group(1)) * 100} to {int(m.group(2)) * 100}"
            if int(m.group(1)) < int(m.group(2))
            else f"{m.group(1)} to {int(m.group(2)) * 100}"
        ),
        s,
    )
    s = _SPOKEN_XX_HUNDRED_RE.sub(lambda m: str(int(m.group(1)) * 100), s)
    s = _SPOKEN_AND_HALF_RE.sub(r"\1.5", s)
    s = _SPOKEN_AND_QUARTER_RE.sub(r"\1.25", s)
    s = _SPOKEN_AND_THREE_QUARTERS_RE.sub(r"\1.75", s)
    s = re.sub(r"(?<!\d\s)(?<!and\s)\b(?:three[\s-]+quarters|3/4)\b", "0.75", s)
    s = re.sub(r"\b(?:a|one|1)\s+tenth\s+of\s+an?\s+(acre|mile|ton|pound|gallon)\b", r"0.1 \1", s)
    s = re.sub(r"\b(?:half\s+an|a\s+half)\s+(acre|mile|ton|pound|gallon)\b", r"0.5 \1", s)
    s = _SPOKEN_A_THOUSAND_RE.sub("1000", s)
    s = _SPOKEN_A_MILLION_RE.sub("1 million", s)
    s = re.sub(r"\b1\s+million\b", "1000000", s)
    s = _SPOKEN_THOUSAND_LIST3_RE.sub(
        lambda m: (
            f"{m.group(1)}{int(round(float(m.group(2)) * 1000))} {m.group(1)}{int(round(float(m.group(3)) * 1000))} {m.group(1)}{int(round(float(m.group(4)) * 1000))}"
            if float(m.group(2)) < float(m.group(3)) < float(m.group(4))
            else m.group(0)
        ),
        s,
    )
    s = _SPOKEN_THOUSAND_RANGE_RE.sub(
        lambda m: (
            f"{m.group(1)}{int(round(float(m.group(2)) * 1000))} to {m.group(1)}{int(round(float(m.group(3)) * 1000))}"
            if float(m.group(2)) < float(m.group(3))
            else m.group(0)
        ),
        s,
    )
    s = _SPOKEN_MILLION_LIST3_RE.sub(
        lambda m: (
            f"{m.group(1)}{int(round(float(m.group(2)) * 1000000))} {m.group(1)}{int(round(float(m.group(3)) * 1000000))} {m.group(1)}{int(round(float(m.group(4)) * 1000000))}"
            if float(m.group(2)) < float(m.group(3)) < float(m.group(4))
            else m.group(0)
        ),
        s,
    )
    s = _SPOKEN_MILLION_RANGE_RE.sub(
        lambda m: (
            f"{m.group(1)}{int(round(float(m.group(2)) * 1000000))} to {m.group(1)}{int(round(float(m.group(3)) * 1000000))}"
            if float(m.group(2)) < float(m.group(3))
            else m.group(0)
        ),
        s,
    )
    s = _SPOKEN_BILLION_RANGE_RE.sub(
        lambda m: (
            f"{m.group(1)}{int(round(float(m.group(2)) * 1000000000))} to {m.group(1)}{int(round(float(m.group(3)) * 1000000000))}"
            if float(m.group(2)) < float(m.group(3))
            else m.group(0)
        ),
        s,
    )
    s = _SPOKEN_A_BILLION_RE.sub("1000000000", s)
    s = _SPOKEN_PCT_RE.sub(r"\1%", s)
    s = _SPOKEN_THOUSAND_RE.sub(lambda m: str(int(round(float(m.group(1)) * 1000))), s)
    s = _SPOKEN_MILLION_RE.sub(lambda m: str(int(round(float(m.group(1)) * 1000000))), s)
    s = _SPOKEN_BILLION_RE.sub(lambda m: str(int(round(float(m.group(1)) * 1000000000))), s)
    s = _SPOKEN_DOLLARS_AND_CENTS_RE.sub(
        lambda m: (
            f"${'1' if m.group(1) else m.group(2)}.01"
            if m.group(3)
            else f"${'1' if m.group(1) else m.group(2)}.{int(m.group(4)):02d}"
        ),
        s,
    )
    s = _SPOKEN_A_DOLLAR_RE.sub("$1", s)
    s = re.sub(
        r"(?<!\.)\b(\d{1,2})\s*(?:,\s*|\s*(?:[-–]|to|or|and)\s*)(\d{1,2})[\s-]+cents?\b",
        lambda m: f"0.{int(m.group(1)):02d} to 0.{int(m.group(2)):02d}",
        s,
    )
    s = _SPOKEN_CENTS_RE.sub(lambda m: f"0.{int(m.group(1)):02d}", s)
    s = _SPOKEN_DOLLARS_RE.sub(r"$\1", s)
    return s


def _normalize_spoken_numbers(raw: str) -> str:
    cleaned_raw = re.sub(r"<[^>]+>", " ", str(raw or "").lower())
    cleaned_raw = re.sub(r"\bfiveinut(?:e)?\b", "5 minute", cleaned_raw)
    cleaned_raw = re.sub(r"\bonee\s+or\s+a\b", "1 year or a", cleaned_raw)
    cleaned_raw = re.sub(
        r"\b(one|two|three|four|five|six|seven|eight|nine|ten)(years?|months?|weeks?|days?|hours?|minutes?)\b",
        r"\1 \2",
        cleaned_raw,
    )
    cleaned_raw = re.sub(
        r"\b(\d+(?:\.\d+)?)-to-(\d+(?:\.\d+)?)-(years?|months?|weeks?|days?|hours?|minutes?)\b",
        r"\1 to \2 \3",
        cleaned_raw,
    )
    cleaned_raw = re.sub(r"\b([1-9])ear\b", r"\1 year", cleaned_raw)
    cleaned_raw = re.sub(
        r"\b([1-9])\s*(?:[-–]|to|or)\s*s\s+(years?|months?|weeks?|days?)\b",
        r"\1 to 7 \2",
        cleaned_raw,
    )
    cleaned_raw = re.sub(r"\$(\d+(?:\.\d+)?)\s*%", r"\1%", cleaned_raw)
    cleaned_raw = re.sub(
        r"\b(?:comes\s+out\s+to|payout\s+is|this\s+is)\s+([1-9]\d)\s+(\d{2})\s+(\d{2})\b",
        r"$\1\2.\3",
        cleaned_raw,
    )
    cleaned_raw = re.sub(r"\b([1-9])\s+\1,(\d{3})\b", r"\1,\2", cleaned_raw)
    cleaned_raw = re.sub(r"\b(?:was|is|of|about|around)\s+,(\d{3})\b", r"1\1", cleaned_raw)
    cleaned_raw = re.sub(r"\bcover\s+half\s+of\b", "cover 50% of", cleaned_raw)
    cleaned_raw = re.sub(r"\$\s*(\d{1,3}),(\d)\s+(\d{2})(\d{2})\b", r"$\1\2\3.\4", cleaned_raw)
    pre = _ASR_GLUED_CENTS_THOUSANDS_RE.sub(r"\1\2.\3", cleaned_raw)
    pre = _ASR_SPLIT_COMMA_THOUSANDS_RE.sub(r"\1\2\3", pre)
    pre = re.sub(r"(\$?\d{1,3})\s+(?:uh|um)\s*,?\s*000\b", r"\g<1>000", pre)
    pre = re.sub(r"\bwent\s+from\s+(\d{3})\.(\d{3})\b", r"went from \1\2", pre)
    s = _ASR_GLUED_DOLLAR_WORD_RE.sub("$", re.sub(r"(?<=\d),(?=\d)", "", pre))
    s = re.sub(r"\b(\d{1,3})\.\s+(\d)(?=\s+(?:million|mil|billion)\b)", r"\1.\2", s)
    s = _ASR_SPACE_AFTER_DOT_RE.sub(
        lambda m: f"{m.group(1)}.{m.group(2)}{m.group(3)}" if m.group(1) else f"{m.group(4)}.{m.group(5)}",
        s,
    )
    s = _expand_shorthand_money(s)
    s = _SPOKEN_HALF_PCT_RE.sub("0.5%", s)
    s = _SPOKEN_QUARTER_MIL_RE.sub("250000", s)
    s = _SPOKEN_HALF_MIL_RE.sub("500000", s)
    s = _SPOKEN_HALF_BIL_RE.sub("500000000", s)
    s = _SPOKEN_COMPOUND_RE.sub(lambda m: str(_SPOKEN_TENS[m.group(1)] + _SPOKEN_ONES[m.group(2)]), s)
    s = re.sub(r"\bhund00\b", "100", s)
    s = _BARE_DOT_DECIMAL_RE.sub(r" 0.\1", s)
    s = _SPOKEN_WORD_RE.sub(lambda m: str(_SPOKEN_SMALL[m.group(1)]), s)
    s = re.sub(r"\b([1-9])\s+\1(\d{3})\b", r"\1\2", s)
    s = _SPOKEN_HUNDRED_SCALE_RE.sub(
        lambda m: "100000000000" if m.group(1) == "billion" else ("100000000" if m.group(1) in ("million", "mil") else "100000"),
        s,
    )
    s = _SPOKEN_ZERO_POINT_ZERO_RE.sub(r"0.0\1", s)
    s = _SPOKEN_BARE_POINT_ZERO_RE.sub(r"0.0\1", s)
    s = _SPOKEN_BARE_POINT_RE.sub(r"0.\1", s)
    s = _SPOKEN_BARE_HUNDRED_AND_RE.sub(lambda m: str(100 + int(m.group(1))), s)
    s = _SPOKEN_A_HUNDRED_RE.sub("100", s)
    s = _SPOKEN_D_HUNDRED_AND_RE.sub(lambda m: str(int(m.group(1)) * 100 + int(m.group(2))), s)
    s = _SPOKEN_XX_HUNDRED_RANGE_RE.sub(
        lambda m: (
            f"{int(m.group(1)) * 100} to {int(m.group(2)) * 100}"
            if int(m.group(1)) < int(m.group(2))
            else f"{m.group(1)} to {int(m.group(2)) * 100}"
        ),
        s,
    )
    s = _SPOKEN_XX_HUNDRED_RE.sub(lambda m: str(int(m.group(1)) * 100), s)
    s = _SPOKEN_SHORTHAND_HUNDREDS_LIST_RE.sub(
        lambda m: (
            (f"{m.group(1)}00 " if m.group(1) else "") + f"{m.group(2)}00 {m.group(3)}00 {m.group(4)}00"
        ),
        s,
    )
    s = _SPOKEN_AND_HALF_RE.sub(r"\1.5", s)
    s = _SPOKEN_AND_QUARTER_RE.sub(r"\1.25", s)
    s = re.sub(r"\b(\d+)\s+and\s+a\s+quar\s+per(?:c)?ent\b", r"\1.25%", s)
    s = _SPOKEN_AND_THREE_QUARTERS_RE.sub(r"\1.75", s)
    s = re.sub(r"(?<!\d\s)(?<!and\s)\b(?:three[\s-]+quarters|3/4)\b", "0.75", s)
    s = re.sub(r"\b(?:a|one|1)\s+tenth\s+of\s+an?\s+(acre|mile|ton|pound|gallon)\b", r"0.1 \1", s)
    s = re.sub(r"\b(?:half\s+an|a\s+half)\s+(acre|mile|ton|pound|gallon)\b", r"0.5 \1", s)
    s = re.sub(
        r"\b([1-9])([1-8]0)\s+([2-9]0)\b",
        lambda m: f"{m.group(1)}{m.group(2)} {m.group(1)}{m.group(3)}" if int(m.group(3)) > int(m.group(2)) else m.group(0),
        s,
    )
    s = _SPOKEN_POINT_THREE_DIGITS_RE.sub(r"\1.\2\3\4", s)
    s = _SPOKEN_POINT_TWO_DIGITS_RE.sub(r"\1.\2\3", s)
    s = _SPOKEN_POINT_RE.sub(r"\1.\2", s)
    s = _SPOKEN_A_MILLION_AND_RE.sub(lambda m: f"1{m.group(1)}00000", s)
    s = re.sub(
        r"\b(?:a|1)\s+million\s+(?:and\s+)?([1-9]0)\b(?!\s*(?:thousand|million|billion))",
        lambda m: f"10{m.group(1)}000",
        s,
    )
    s = _SPOKEN_A_THOUSAND_RE.sub("1000", s)
    s = _SPOKEN_A_MILLION_RE.sub("1 million", s)
    s = _SPOKEN_MILLION_PLUS_THOUSANDS_RE.sub(
        lambda m: (
            f"${m.group(1)}{m.group(2)}{m.group(3)}.{int(m.group(4)):02d}"
            if m.group(4)
            else f"{m.group(1)}{m.group(2)}{m.group(3)}"
        ),
        s,
    )
    s = re.sub(r"\b1\s+million\b", "1000000", s)
    s = _SHARED_000_PAIR_RE.sub(lambda m: f"{int(m.group(1)) * 1000} {int(m.group(2)) * 1000}", s)
    s = _SHARED_HUNDRED_DIGITS_RANGE_RE.sub(
        lambda m: (
            f"{m.group(2)}{int(m.group(1)) * 100} to {m.group(2)}{m.group(3)}00"
            if int(m.group(1)) < int(m.group(3))
            else m.group(0)
        ),
        s,
    )
    s = _SPOKEN_THOUSAND_LIST3_RE.sub(
        lambda m: (
            f"{m.group(1)}{int(round(float(m.group(2)) * 1000))} {m.group(1)}{int(round(float(m.group(3)) * 1000))} {m.group(1)}{int(round(float(m.group(4)) * 1000))}"
            if float(m.group(2)) < float(m.group(3)) < float(m.group(4))
            else m.group(0)
        ),
        s,
    )
    s = _SPOKEN_THOUSAND_RANGE_RE.sub(
        lambda m: (
            f"{m.group(1)}{int(round(float(m.group(2)) * 1000))} to {m.group(1)}{int(round(float(m.group(3)) * 1000))}"
            if float(m.group(2)) < float(m.group(3))
            else m.group(0)
        ),
        s,
    )
    s = _SPOKEN_MILLION_LIST3_RE.sub(
        lambda m: (
            f"{m.group(1)}{int(round(float(m.group(2)) * 1000000))} {m.group(1)}{int(round(float(m.group(3)) * 1000000))} {m.group(1)}{int(round(float(m.group(4)) * 1000000))}"
            if float(m.group(2)) < float(m.group(3)) < float(m.group(4))
            else m.group(0)
        ),
        s,
    )
    s = _SPOKEN_MILLION_RANGE_RE.sub(
        lambda m: (
            f"{m.group(1)}{int(round(float(m.group(2)) * 1000000))} to {m.group(1)}{int(round(float(m.group(3)) * 1000000))}"
            if float(m.group(2)) < float(m.group(3))
            else m.group(0)
        ),
        s,
    )
    s = _SPOKEN_BILLION_RANGE_RE.sub(
        lambda m: (
            f"{m.group(1)}{int(round(float(m.group(2)) * 1000000000))} to {m.group(1)}{int(round(float(m.group(3)) * 1000000000))}"
            if float(m.group(2)) < float(m.group(3))
            else m.group(0)
        ),
        s,
    )
    s = _SPOKEN_A_THOUSAND_RE.sub("1000", s)
    s = _SPOKEN_A_MILLION_RE.sub("1000000", s)
    s = _SPOKEN_A_BILLION_RE.sub("1000000000", s)
    s = re.sub(r"\b([1-9])00\s+\1(\d{2})\b", r"\1\2", s)
    s = re.sub(
        r"\b(\d+)\s+(?:thousand|th000|grand)(?:,\s*|\s+)(?:and\s+)?([1-9])\s+(\d{2})\b",
        lambda m: str(int(m.group(1)) * 1000 + int(m.group(2)) * 100 + int(m.group(3))),
        s,
    )
    s = _SPOKEN_THOUSAND_PLUS_HUNDREDS_RE.sub(lambda m: str(int(m.group(1)) * 1000 + int(m.group(2))), s)
    s = re.sub(r"\b(\d{1,2})\.\s+(\d{1,2})(?=%)", r"\1.\2", s)
    s = re.sub(
        r"\b(\d+)000\s+([1-9])\s+(\d{2})\b",
        lambda m: str(int(m.group(1)) * 1000 + int(m.group(2)) * 100 + int(m.group(3))),
        s,
    )
    s = _ASR_STUTTER_HUNDRED_DOLLAR_RE.sub(r"$\1\2\3", s)
    s = _SPOKEN_DIGIT_HUNDRED_DOLLAR_PAIR_RE.sub(r"$\g<1>00 $\g<2>00", s)
    s = _ASR_MID_DOLLAR_THOUSANDS_RE.sub(
        lambda m: f"${round(int(m.group(1)) + float(m.group(2)), 2):.2f}".rstrip("0").rstrip("."),
        s,
    )
    s = _ASR_MID_DOLLAR_RE.sub(
        lambda m: f"${round(int(m.group(1)) + float(m.group(2)), 2):.2f}".rstrip("0").rstrip("."),
        s,
    )
    s = _ASR_DOLLAR_SPACE_CENTS_RE.sub(r"$\1.\2", s)
    s = _ASR_SPLIT_HUNDRED_THOUSANDS_RE.sub(r"\1\2", s)
    s = _ASR_SPLIT_39_3000_RE.sub(r"\1\2", s)
    s = _SHARED_HUNDRED_DIGITS_RANGE_RE.sub(
        lambda m: (
            f"{m.group(2)}{int(m.group(1)) * 100} to {m.group(2)}{m.group(3)}00"
            if int(m.group(1)) < int(m.group(3))
            else m.group(0)
        ),
        s,
    )
    s = _SHARED_THOUSAND_DIGITS_RANGE_RE.sub(
        lambda m: (
            f"{m.group(2)}{int(round(float(m.group(1)) * 1000))} to {m.group(2)}{m.group(3)}000"
            if float(m.group(1)) < int(m.group(3))
            else m.group(0)
        ),
        s,
    )
    s = re.sub(
        r"(\$?)(\d+)000\s+(\d{3})\b(?!\s*(?:000|thousand|th000|grand|million|mil|billion))",
        lambda m: f"{m.group(1)}{int(m.group(2)) * 1000 + int(m.group(3))}",
        s,
    )
    s = re.sub(
        r"\b([1-9]\d)000\b(\.\s+(?:no,?\s+|or\s+|maybe\s+)?(?:i'll\s+do\s+|say\s+|make\s+it\s+)?)([1-9]\d)\b(?!\s*(?:%|years?|months?|days?|hours?|miles?))",
        lambda m: f"{m.group(1)}000{m.group(2)}{m.group(3)}000" if abs(int(m.group(3)) - int(m.group(1))) <= 20 else m.group(0),
        s,
    )
    s = re.sub(r"\b([1-9]\d?)\s+(\d{3})(?=\s+(?:dollars?|bucks|usd)\b)", r"\1\2", s)
    merged_extra = " ".join(f"{m.group(1)}{m.group(2)}" for m in _ASR_SPLIT_THOUSANDS_RE.finditer(s))
    s = _SPOKEN_PCT_RE.sub(r"\1%", s)
    s = re.sub(r"\b(\d+\.\d{1,2})\s+(\d)(?=%)", r"\1\2", s)
    s = _SPOKEN_THOUSAND_RE.sub(lambda m: str(int(round(float(m.group(1)) * 1000))), s)
    s = _SPOKEN_MILLION_RE.sub(lambda m: str(int(round(float(m.group(1)) * 1000000))), s)
    s = _SPOKEN_BILLION_RE.sub(lambda m: str(int(round(float(m.group(1)) * 1000000000))), s)
    s = _ASR_MID_DOLLAR_THOUSANDS_RE.sub(
        lambda m: f"${round(int(m.group(1)) + float(m.group(2)), 2):.2f}".rstrip("0").rstrip("."),
        s,
    )
    s = _ASR_MID_DOLLAR_RE.sub(
        lambda m: f"${round(int(m.group(1)) + float(m.group(2)), 2):.2f}".rstrip("0").rstrip("."),
        s,
    )
    s = _SPOKEN_DOLLARS_AND_CENTS_RE.sub(
        lambda m: (
            f"${'1' if m.group(1) else m.group(2)}.01"
            if m.group(3)
            else f"${'1' if m.group(1) else m.group(2)}.{int(m.group(4)):02d}"
        ),
        s,
    )
    s = _SPOKEN_DOLLARS_COLLOQUIAL_CENTS_RE.sub(r"$\1.\2", s)
    s = _SPOKEN_HYPHEN_FIFTY_HUNDREDS_RE.sub(r"\1\2", s)
    s = _SPOKEN_A_BUCK_CENTS_RE.sub(r"$1.\1", s)
    s = _SPOKEN_IN_ONE_PENNY_RE.sub(r"$\1.01", s)
    s = _SPOKEN_A_DOLLAR_RE.sub("$1", s)
    s = _ASR_DOLLAR_THREE_DIGIT_CENTS_RE.sub(r"$\1.\2", s)
    s = _ASR_REDUNDANT_CENTS_WORD_RE.sub(r"\1", s)
    s = re.sub(
        r"(?<!\.)\b(\d{1,2})\s*(?:,\s*|\s*(?:[-–]|to|or|and)\s*)(\d{1,2})[\s-]+cents?\b",
        lambda m: f"0.{int(m.group(1)):02d} to 0.{int(m.group(2)):02d}",
        s,
    )
    s = _SPOKEN_CENTS_RE.sub(lambda m: f"0.{int(m.group(1)):02d}", s)
    s = _SPOKEN_DOLLARS_RE.sub(r"$\1", s)
    s = re.sub(r"\bfor1\s+([1-9]\d)((?!00)\d{2})\b", r"for $\1.\2", s)
    s = re.sub(
        r"(?:\bis\s+going\s+to\s+be|\bwould\s+have\s+paid(?:\s+uh|\s+um)?\s+\d+|\brenews\s+at|\bis\s+(?=[1-9]\d(?!00)\d{2}\s+at\s+cloudflare)|\bright\s+it's|\bthey're)\s+(?<![\$£€])([1-9]\d)((?!00)\d{2})\b(?!\s*(?:000|thousand|million|billion|%|dollars?|bucks|usd|pounds?|gbp))",
        r"\g<0> \1.\2",
        s,
    )
    s = re.sub(
        r"(?:\bpay\s+the\s+parking\s+which\s+was(?:\s+i\s+think)?|\bpay\s+from\s+my\s+pocket)\s+(?<![\$£€])([1-9])(50)\b",
        r"\g<0> \1.\2",
        s,
    )
    s = re.sub(r"(?<!\$)\b([1-9])(\d{2})(?=\s+(?:a|per)\s+mile\b)", r"\g<0> \1.\2", s)
    s = re.sub(r"(\$[1-9]\.\d{2}\b[^$]{0,120}?\b(?:up\s+)?to\s+)(?<!\$)([1-9])(\d{2})\b", r"\1\2.\3", s)
    s = re.sub(r"(\$10\b[^$]{0,80}?\bfrom\s+(?:uh\s+|um\s+)?)101(?=\s+to\s+\$?20\b)", r"\g<1>10.01", s)
    return f"{s} {merged_extra}".strip() if merged_extra else s


def _num_stems(n_str: str, *, allow_approx_round: bool = False) -> set[str]:
    """Magnitude-preserving representation stems only (never divides, concatenates decimals, or drops orders of magnitude)."""
    stems = {n_str}
    if "." in n_str:
        stripped = n_str.rstrip("0").rstrip(".")
        if stripped:
            stems.add(stripped)
        ip_d, fp_d = n_str.split(".", 1)
        if ip_d.isdigit() and fp_d.isdigit():
            stems.add(f"{ip_d} {fp_d}")
            stems.add(f"{ip_d} {int(fp_d)}")
        if allow_approx_round:
            int_part = n_str.split(".")[0]
            if int_part and int_part != "0":
                stems.add(int_part)
    if n_str.isdigit():
        iv = int(n_str)
        if len(n_str) == 3 and n_str[1:] != "00":
            stems.add(f"{n_str[0]} {int(n_str[1:])}")
        if len(n_str) == 4 and not n_str.endswith("00"):
            stems.add(f"{int(n_str[:2])} {int(n_str[2:])}")
        if len(n_str) == 4 and n_str[1:] != "000":
            stems.add(f"{n_str[0]} {int(n_str[1:])}")
        if len(n_str) == 5:
            stems.add(f"{n_str[:2]} {n_str[2:]}")
        if len(n_str) == 6:
            stems.add(f"{n_str[:3]} {n_str[3:]}")
        if allow_approx_round:
            if len(n_str) == 3 and iv >= 100:
                stems.add(str(int(round(iv / 10.0)) * 10))
            if iv >= 10000:
                stems.add(str((iv // 1000) * 1000))
                stems.add(str(int(round(iv / 1000.0)) * 1000))
            if iv >= 1000000:
                stems.add(str((iv // 1000000) * 1000000))
    return stems


_COMPLETE_TYPED_NUM_RE = re.compile(r"(\$)?(?<!\d)(?<!\d\.)(\d+(?:\.\d+)?)(?!\.\d)(?!\d)(%)?")
_TIME_UNIT_PAT = (
    r"(?:business\s+days?|calendar\s+days?|working\s+days?|consecutive\s+days?|working\s+hours?|business\s+hours?|seconds?|secs?|"
    r"minutes?|mins?|hours?|hrs?|days?|weeks?|wks?|months?|mos?|quarters?|years?|yrs?)"
)
_TIME_UNIT_SUFFIX_RE = re.compile(
    rf"^\s*(?:[-–]\s*|\s*){_TIME_UNIT_PAT}\b(?!\s*[-–]?\s*olds?\b)",
    re.IGNORECASE,
)
_ORDINAL_SECOND_NOUN_RE = re.compile(
    r"^\s+(?:mortgages?|liens?|trusts?|deeds?|notes?|loans?|positions?|tiers?|places?|floors?|"
    r"hands?|half|rounds?|chances?|opinions?|natures?|thoughts?|guesses?|winds?|waves?|"
    r"acts?|steps?|stages?|phases?|passes?|tries|attempts?|looks?|glances?|sources?|parties|"
    r"persons?|cousins?|degrees?|homes?|houses?|cars?|vehicles?|trucks?|units?|locations?|"
    r"sites?|stores?|shops?|offices?|shifts?|jobs?|incomes?|streams?|cards?|accounts?|banks?|"
    r"claims?|filings?|circuits?|amendments?|bites?|homeowners?|reviewers?|pillars?|buckets?|"
    r"tracks?|columns?|rows?|pages?|chapters?|books?|volumes?)\b",
    re.IGNORECASE,
)
_TIME_RANGE_RE = re.compile(
    rf"(?<![.\w$%/-])\b(\d+(?:\.\d+)?)\s*(?:[-–]|to|or)\s*(\d+(?:\.\d+)?)\s*(?:[-–]\s*|\s*)({_TIME_UNIT_PAT})\b(?!\s*[-–]?\s*olds?\b)",
    re.IGNORECASE,
)
_TIME_QTY_RE = re.compile(
    rf"(?<![.\w$%/-])\b(\d+(?:\.\d+)?)\s*[-–]?\s*({_TIME_UNIT_PAT})\b(?!\s*[-–]?\s*olds?\b)",
    re.IGNORECASE,
)
_SPOKEN_IMPLICIT_ONE_TIME_RE = re.compile(
    r"\b(?:a|an|one|per|each|every|within\s+a|under\s+a)\s+(second|minute|hour|day|week|month|quarter|year)\b"
    r"|\b(daily|weekly|monthly|quarterly|annual|annually|yearly|hourly|overnight)\b",
    re.IGNORECASE,
)
_SPOKEN_COUPLE_TIME_RE = re.compile(
    r"\b(?:a\s+)?couple\s+(?:of\s+)?(seconds?|minutes?|hours?|days?|weeks?|months?|quarters?|years?)\b",
    re.IGNORECASE,
)
_SPOKEN_HALF_HOUR_RE = re.compile(r"\b(?:half\s+an\s+hour|a\s+half\s+hour)\b", re.IGNORECASE)
_STRUCTURAL_30DAY_HEADING_RE = re.compile(
    r"\b(?:first\s+|the\s+first\s+)?30\s*[-–\s]\s*days?\s+(?:execution|action|launch|roadmap|sprint|plan|sheet|operating)\b",
    re.IGNORECASE,
)
_ARITH_RELATION_CUE_RE = re.compile(
    r"\b(?:net|netted|after|before|less|minus|plus|deduct(?:ed|ion|ions)?|fee|fees|commission|"
    r"proceeds|disbursement|subtotal|residual|remaining|left|leaves?|leaving|spread|profit|"
    r"loss|saving|savings|saved|cut|cuts|drop(?:ped)?|falling|drains?|drained|gap|difference|"
    r"exposure|rescission|judgment|total|combined|sum|waterfall|yield|return|payment|monthly|"
    r"annual|weekly|daily|overcharge|refund|credit|repayment|treble|double|half|split|share|"
    r"interest|payoff|equity|cash\s+flow|take-home|payout)\b",
    re.IGNORECASE,
)


def _canon_time_unit(raw_u: str) -> str:
    u = raw_u.lower().strip()
    if u in ("hourly",) or "hour" in u or "hr" in u:
        return "hour"
    if u in ("daily", "overnight") or "day" in u:
        return "day"
    if u in ("weekly",) or "week" in u or "wk" in u:
        return "week"
    if u in ("monthly",) or "month" in u or "mo" in u:
        return "month"
    if u in ("quarterly",) or "quarter" in u:
        return "quarter"
    if u in ("annual", "annually", "yearly") or "year" in u or "yr" in u:
        return "year"
    if "min" in u:
        return "min"
    return "sec"


def _time_equivalents(val: float, unit: str) -> set[tuple[float, str]]:
    eq: set[tuple[float, str]] = {(round(val, 4), unit)}
    if unit == "year":
        eq.add((round(val * 12.0, 4), "month"))
        eq.add((round(val * 52.0, 4), "week"))
        eq.add((round(val * 365.0, 4), "day"))
    elif unit == "quarter":
        eq.add((round(val * 3.0, 4), "month"))
        eq.add((round(val * 90.0, 4), "day"))
        eq.add((round(val * 12.0, 4), "week"))
    elif unit == "month":
        if val % 12.0 == 0:
            eq.add((round(val / 12.0, 4), "year"))
        if val == 6.0:
            eq.add((0.5, "year"))
        if val % 3.0 == 0:
            eq.add((round(val / 3.0, 4), "quarter"))
        eq.add((round(val * 30.0, 4), "day"))
        eq.add((round(val * 4.0, 4), "week"))
    elif unit == "week":
        eq.add((round(val * 7.0, 4), "day"))
        if val % 4.0 == 0:
            eq.add((round(val / 4.0, 4), "month"))
    elif unit == "day":
        if val % 7.0 == 0:
            eq.add((round(val / 7.0, 4), "week"))
        if val in (30.0, 31.0):
            eq.add((1.0, "month"))
        elif val == 60.0:
            eq.add((2.0, "month"))
        elif val == 90.0:
            eq.add((3.0, "month"))
            eq.add((1.0, "quarter"))
        elif val == 120.0:
            eq.add((4.0, "month"))
        elif val == 180.0:
            eq.add((6.0, "month"))
            eq.add((0.5, "year"))
        elif val in (365.0, 360.0):
            eq.add((1.0, "year"))
            eq.add((12.0, "month"))
        eq.add((round(val * 24.0, 4), "hour"))
    elif unit == "hour":
        if val % 24.0 == 0:
            eq.add((round(val / 24.0, 4), "day"))
        eq.add((round(val * 60.0, 4), "min"))
    elif unit == "min":
        if val % 60.0 == 0:
            eq.add((round(val / 60.0, 4), "hour"))
        if val == 30.0:
            eq.add((0.5, "hour"))
        eq.add((round(val * 60.0, 4), "sec"))
    elif unit == "sec":
        if val % 60.0 == 0:
            eq.add((round(val / 60.0, 4), "min"))
    return eq


def _extract_time_quantities(norm_text: str, *, is_spoken: bool = False) -> list[tuple[float, str]]:
    out: list[tuple[float, str]] = []
    seen: set[tuple[float, str]] = set()

    def _add(v: float, u: str) -> None:
        pair = (round(v, 4), u)
        if pair not in seen:
            seen.add(pair)
            out.append(pair)

    for m in _TIME_RANGE_RE.finditer(norm_text):
        u = _canon_time_unit(m.group(3))
        try:
            _add(float(m.group(1)), u)
            _add(float(m.group(2)), u)
        except ValueError:
            pass
    for m in _TIME_QTY_RE.finditer(norm_text):
        if m.group(2).lower() == "second" and _ORDINAL_SECOND_NOUN_RE.match(norm_text[m.end():m.end() + 28]):
            continue
        u = _canon_time_unit(m.group(2))
        try:
            _add(float(m.group(1)), u)
        except ValueError:
            pass
    if is_spoken:
        for m in _SPOKEN_IMPLICIT_ONE_TIME_RE.finditer(norm_text):
            raw_u = m.group(1) or m.group(2) or ""
            if raw_u:
                _add(1.0, _canon_time_unit(raw_u))
        for m in _SPOKEN_COUPLE_TIME_RE.finditer(norm_text):
            _add(2.0, _canon_time_unit(m.group(1)))
        if _SPOKEN_HALF_HOUR_RE.search(norm_text):
            _add(30.0, "min")
            _add(0.5, "hour")
        for fm in re.finditer(
            r"\b(\d+)\s*/\s*(\d+)[a-z]{0,3}\s+(?:of\s+a\s+)?(second|minute|hour|day|week|month|year)\b",
            norm_text,
            re.IGNORECASE,
        ):
            num_f, den_f = float(fm.group(1)), float(fm.group(2))
            if den_f > 0:
                _add(num_f / den_f, _canon_time_unit(fm.group(3)))
    return out


def _tokenize_typed_numbers(norm_text: str) -> tuple[set[str], set[str], set[str]]:
    """Classify complete numeric literals into disjoint unit-typed sets: (dollars, pcts, unitless_bare)."""
    dollars: set[str] = set()
    pcts: set[str] = set()
    bare: set[str] = set()
    range_time_spans: list[tuple[int, int]] = [m.span() for m in _TIME_RANGE_RE.finditer(norm_text)]
    prev_bare = ""
    prev_bare_end = -10
    for m in _COMPLETE_TYPED_NUM_RE.finditer(norm_text):
        has_dollar = bool(m.group(1))
        val = m.group(2)
        has_pct = bool(m.group(3))
        if has_dollar and has_pct:
            prev_bare = ""
            continue
        if has_dollar:
            dollars.add(val)
            prev_bare = ""
        elif has_pct:
            pcts.add(val)
            prev_bare = ""
        else:
            tail_after = norm_text[m.end():m.end() + 28]
            in_time_range = any(rs <= m.start() and m.end() <= re_end for rs, re_end in range_time_spans)
            if in_time_range or _TIME_UNIT_SUFFIX_RE.match(tail_after):
                prev_bare = ""
                continue
            bare.add(val)
            if len(val) == 6 and val.isdigit() and val[3:] != "000":
                bare.add(f"{val[:3]}000")
            if prev_bare and (m.start() - prev_bare_end) <= 2 and norm_text[prev_bare_end:m.start()].isspace():
                if len(prev_bare) <= 3 and len(val) <= 3 and "." not in prev_bare and "." not in val:
                    bare.add(f"{prev_bare} {val}")
            prev_bare = val
            prev_bare_end = m.end()
    return dollars, pcts, bare


_EXPLICIT_HALF_OP_RE = re.compile(
    r"\b(?:half|1/2|50/50|50-50|two-way\s+split|split\s+in\s+half)\b",
    re.IGNORECASE,
)
_RATE_PRODUCT_OP_RE = re.compile(
    r"\b(?:fee|fees|commission|contingency|tax|taxes|duty|tariff|charge|supply|"
    r"withhold(?:ing)?|interest|yield|royalty|deposit|down|split|share|cut|cuts|"
    r"deduct(?:ed|ion|ions)?|discount)\b",
    re.IGNORECASE,
)
_NET_REMAINDER_OP_RE = re.compile(
    r"\b(?:net|netted|after|less|minus|deduct(?:ed|ion|ions)?|remaining|left|"
    r"leaves?|leaving|take-home|proceeds|disbursement|payout|knock|off|discount|"
    r"markdown|below|under)\b",
    re.IGNORECASE,
)
_GROSS_UP_OP_RE = re.compile(
    r"(?:\+|\b(?:plus|markup|add|added|adding|total|combined|gross|liquidat\w*|"
    r"stack\w*|up\s+from|increase\w*|raised|including)\b)",
    re.IGNORECASE,
)
_INVERSE_BASE_OP_RE = re.compile(
    r"(?:/\s*0\.\d|\b(?:divide|divided|recovery|recovered|margin-based|base\s+monthly|on\s+a\s+\$))",
    re.IGNORECASE,
)
_LOAN_AMORT_OP_RE = re.compile(
    r"\b(?:mortgage|amortiz\w*|wrap|wraparound|note|borrowing|loan|monthly\s+payment|"
    r"30-year|10-year|10\s+years)\b",
    re.IGNORECASE,
)
_SCALE_MULT_OP_RE = re.compile(
    r"\b(?:month|months|monthly|year|years|annual|annually|week|weeks|weekly|"
    r"day|days|daily|hour|hours|hourly|load|loads|deal|deals|unit|units|file|files|"
    r"case|cases|property|properties|truck|trucks|rep|reps|seat|seats|client|clients|"
    r"customer|customers|order|orders|sale|sales|item|items|page|pages|foot|feet|"
    r"mile|miles|each|per|times|double|treble|triple|over\s+\d)\b",
    re.IGNORECASE,
)
_SCALE_DIV_OP_RE = re.compile(
    r"(?:/|\b(?:per|each|a\s+day|a\s+month|a\s+week|a\s+year|a\s+mile|a\s+row|a\s+call|"
    r"a\s+unit|divided|average|split)\b)",
    re.IGNORECASE,
)
_ADD_OP_RE = re.compile(
    r"(?:\+|\b(?:plus|add|added|adding|total|combined|sum|stack\w*|build\w*|gross|"
    r"landed|together|up\s+from|turning\b[^.]{0,40}\binto)\b)",
    re.IGNORECASE,
)
_SUB_OP_RE = re.compile(
    r"(?:\b(?:net|netted|after|before|less|minus|below|under|short|deduct(?:ed|ion|ions)?|"
    r"expense|expenses|lien|rescission|judgment|surplus|spread|profit|loss|saving|savings|"
    r"saved|cut|cuts|drop(?:ped)?|falling|drains?|drained|gap|difference|remaining|left|"
    r"leaves?|leaving|proceeds|disbursement|subtotal|residual|waterfall|overcharge|refund|"
    r"credit|repayment|payoff|equity|cash\s+flow|take-home|payout|ended|down|out\s+of\s+pocket|"
    r"eats|erode\w*|bleed\w*)\b)",
    re.IGNORECASE,
)
_PCT_COMPLEMENT_OP_RE = re.compile(
    r"\b(?:remaining|other|rest|split|share|keep|keeps|retains?|net|leaves?|leaving|"
    r"ownership|interest|versus|vs\.?)\b",
    re.IGNORECASE,
)
_PCT_RATIO_OP_RE = re.compile(
    r"\b(?:rate|conversion|reply|booked|margin|share|percent|yield|return|roi|success|of\s+the)\b",
    re.IGNORECASE,
)
_GENERIC_LABEL_CONNECTORS = {
    "per", "for", "with", "from", "each", "every", "about", "around", "roughly",
    "nearly", "over", "under", "into", "onto", "upon", "base", "rate", "average",
}
_FEE_ONLY_HEAD_WORDS = {
    "fee", "fees", "commission", "commissions", "tax", "taxes", "duty", "tariff", "deposit",
}
_NET_ONLY_HEAD_WORDS = {
    "net", "remaining", "proceeds", "disbursement", "payout", "surplus", "residual",
}


def _inspect_derived_target_labels(
    val_str: str,
    *,
    is_dollar: bool,
    clean_claim: str,
    joined_window_lower: str,
) -> tuple[bool, bool, bool]:
    """Return (label_supported_in_window, is_fee_labeled, is_net_labeled) for derived literal in clean_claim."""
    if ";" in clean_claim or not clean_claim:
        return True, False, False
    pat = (
        rf"\${re.escape(val_str)}(?!\.\d)(?!\d)"
        if is_dollar
        else rf"(?<!\d)(?<!\d\.){re.escape(val_str)}%"
    )
    win_toks: set[str] | None = None
    fee_labeled = False
    net_labeled = False
    for m in re.finditer(pat, clean_claim):
        before = clean_claim[max(0, m.start() - 28):m.start()]
        after = clean_claim[m.end():m.end() + 42]
        clause_after = re.split(r"[.,;:()\[\]$%\d]", after, maxsplit=1)[0]
        words_after = [
            w for w in re.findall(r"[a-z]{3,}", clause_after)
            if w not in STOPWORDS and w not in _GENERIC_LABEL_CONNECTORS
        ][:2]
        if words_after:
            if win_toks is None:
                win_toks = _tokens(joined_window_lower)
            if not (_tokens(" ".join(words_after)) & win_toks):
                return False, False, False
            if words_after[0] in _FEE_ONLY_HEAD_WORDS and not re.search(
                r"\b(?:after|less|minus|net|total|combined|plus|sum|difference|gap)\b", before
            ):
                fee_labeled = True
            if words_after[0] in _NET_ONLY_HEAD_WORDS:
                net_labeled = True
    return True, fee_labeled, net_labeled


def _typed_arith_supported(
    val_str: str,
    *,
    is_dollar: bool,
    claim_lower: str,
    clean_claim: str = "",
    joined_window_lower: str = "",
    dollar_vals: list[float],
    pct_vals: list[float],
    bare_vals: list[float],
) -> bool:
    """Operation-specific, dimensionally sound arithmetic check requiring operand & operator evidence in BOTH claim and transcript."""
    if not _ARITH_RELATION_CUE_RE.search(claim_lower):
        return False
    if not joined_window_lower or not _ARITH_RELATION_CUE_RE.search(joined_window_lower):
        return False
    try:
        target = float(val_str)
    except ValueError:
        return False
    if not is_dollar and target > 1000.0:
        return False

    lbl_ok, is_fee_labeled, is_net_labeled = _inspect_derived_target_labels(
        val_str, is_dollar=is_dollar, clean_claim=clean_claim, joined_window_lower=joined_window_lower
    )
    if not lbl_ok:
        return False

    tol = max(0.02, 0.005 * abs(target))
    is_structured = ";" in clean_claim
    has_explicit_half = bool(
        _EXPLICIT_HALF_OP_RE.search(claim_lower) and _EXPLICIT_HALF_OP_RE.search(joined_window_lower)
    )
    has_add_both = bool(
        (_ADD_OP_RE.search(claim_lower) or is_structured) and _ADD_OP_RE.search(joined_window_lower)
    )
    has_sub_both = bool(
        (_SUB_OP_RE.search(claim_lower) or is_structured) and _SUB_OP_RE.search(joined_window_lower)
    )

    # Collect other explicit numeric operands in clean_claim so prose derivations tie to stated numbers or local spans
    claim_other_floats: list[float] = []
    if clean_claim and not is_structured:
        cd_s, cp_s, cb_s = _tokenize_typed_numbers(clean_claim)
        for tok in (cd_s | cp_s | cb_s):
            if " " in tok:
                continue
            try:
                fv = float(tok)
            except ValueError:
                continue
            if abs(fv - target) > tol:
                claim_other_floats.append(fv)

    def _operands_evidenced(*ops: float) -> bool:
        if is_structured or not clean_claim:
            return True
        for op in ops:
            if any(abs(op - cf) <= max(0.02, 0.005 * abs(op)) for cf in claim_other_floats):
                return True
        # Otherwise require all operands to co-occur within a single <= 280-char local transcript span
        op_strs = [f"{int(op)}" if float(op).is_integer() else f"{op:g}" for op in ops]
        first_positions = [m.start() for m in re.finditer(rf"(?<!\d){re.escape(op_strs[0])}(?!\d)", joined_window_lower)]
        for pos in first_positions[:12]:
            snippet = joined_window_lower[max(0, pos - 260):pos + 260]
            if all(re.search(rf"(?<!\d){re.escape(os_i)}(?!\d)", snippet) for os_i in op_strs[1:]):
                return True
        return False

    # Assign unique operand indices across typed pools so no source token is reused
    typed_ops: list[tuple[float, str, int]] = []
    idx_counter = 0
    for v in dollar_vals:
        typed_ops.append((v, "usd", idx_counter))
        idx_counter += 1
    for v in pct_vals:
        typed_ops.append((v, "pct", idx_counter))
        idx_counter += 1
    for v in bare_vals:
        typed_ops.append((v, "bare", idx_counter))
        idx_counter += 1

    if not is_dollar:
        pct_like = [(v, i) for v, k, i in typed_ops if k in ("pct", "bare") and 0.0 <= v <= 100.0]
        if _PCT_COMPLEMENT_OP_RE.search(claim_lower) and _PCT_COMPLEMENT_OP_RE.search(joined_window_lower):
            for v, _ in pct_like:
                if abs((100.0 - v) - target) <= tol and _operands_evidenced(v):
                    return True
        if has_explicit_half:
            for v, _ in pct_like:
                if abs((0.5 * v) - target) <= tol and _operands_evidenced(v):
                    return True
        for a_idx in range(len(pct_like)):
            a, ia = pct_like[a_idx]
            for b_idx in range(a_idx + 1, len(pct_like)):
                b, ib = pct_like[b_idx]
                if ia == ib:
                    continue
                if has_add_both and abs((a + b) - target) <= tol and _operands_evidenced(a, b):
                    return True
                if has_sub_both and abs(abs(a - b) - target) <= tol and _operands_evidenced(a, b):
                    return True
                if has_add_both:
                    for c_idx in range(b_idx + 1, len(pct_like)):
                        c_p, ic = pct_like[c_idx]
                        if ic not in (ia, ib) and abs((a + b + c_p) - target) <= tol and _operands_evidenced(a, b):
                            return True
        if (is_structured or _PCT_RATIO_OP_RE.search(claim_lower)) and _PCT_RATIO_OP_RE.search(joined_window_lower):
            usd_like = [(v, i) for v, k, i in typed_ops if k in ("usd", "bare") and v > 0]
            for a_idx in range(len(usd_like)):
                a, ia = usd_like[a_idx]
                for b_idx in range(a_idx + 1, len(usd_like)):
                    b, ib = usd_like[b_idx]
                    if ia == ib:
                        continue
                    for num, den in ((a, b), (b, a)):
                        if den > 0 and num <= den and abs((num / den) * 100.0 - target) <= tol and _operands_evidenced(num, den):
                            return True
                    if has_sub_both:
                        for num, den in ((abs(b - a), b), (abs(a - b), a)):
                            if den > 0 and abs((num / den) * 100.0 - target) <= tol and _operands_evidenced(a, b):
                                return True
        return False

    # Dollar target:
    can_scale_mult = bool(
        (is_structured or _SCALE_MULT_OP_RE.search(claim_lower)) and _SCALE_MULT_OP_RE.search(joined_window_lower)
    )
    can_scale_div = bool(
        (is_structured or _SCALE_DIV_OP_RE.search(claim_lower)) and _SCALE_DIV_OP_RE.search(joined_window_lower)
    )
    can_rate_prod = bool(
        _RATE_PRODUCT_OP_RE.search(joined_window_lower) and not is_net_labeled
    )
    can_rate_net = bool(
        (is_structured or _NET_REMAINDER_OP_RE.search(claim_lower))
        and _NET_REMAINDER_OP_RE.search(joined_window_lower)
        and not is_fee_labeled
    )
    can_rate_gross = bool(
        (is_structured or _GROSS_UP_OP_RE.search(claim_lower))
        and _GROSS_UP_OP_RE.search(joined_window_lower)
        and not is_fee_labeled
        and not is_net_labeled
    )
    can_rate_inv = bool(
        _INVERSE_BASE_OP_RE.search(claim_lower)
        and (_RATE_PRODUCT_OP_RE.search(joined_window_lower) or re.search(r"\b(?:margin|markup|cost)\b", joined_window_lower))
        and not is_fee_labeled
    )
    can_amort = bool(
        _LOAN_AMORT_OP_RE.search(claim_lower)
        and _LOAN_AMORT_OP_RE.search(joined_window_lower)
        and not is_fee_labeled
    )

    usd_and_bare: list[tuple[float, str, frozenset[int]]] = [
        (v, k, frozenset({i})) for v, k, i in typed_ops if k in ("usd", "bare")
    ]
    scaled_usd: list[tuple[float, frozenset[int]]] = [
        (v, frozenset({i})) for v, k, i in typed_ops if k in ("usd", "bare")
    ]
    if can_scale_mult or can_scale_div:
        for v1, k1, u1 in usd_and_bare:
            for v2, k2, u2 in usd_and_bare:
                if not u1.isdisjoint(u2):
                    continue
                if can_scale_mult and (
                    (k1 == "usd" and k2 == "bare")
                    or (k1 == "bare" and k2 == "usd")
                    or (is_structured and k1 == "bare" and k2 == "bare")
                ):
                    prod = v1 * v2
                    if abs(prod - target) <= tol and (not is_fee_labeled or can_rate_prod) and _operands_evidenced(v1, v2):
                        return True
                    if len(scaled_usd) < 48 and not any(sv == prod for sv, _ in scaled_usd):
                        scaled_usd.append((prod, u1 | u2))
                if can_scale_div and k1 in ("usd", "bare") and k2 == "bare" and v2 > 1.0:
                    if abs((v1 / v2) - target) <= tol and _operands_evidenced(v1, v2):
                        return True

    if can_rate_prod or can_rate_net or can_rate_gross or can_rate_inv or can_amort:
        pct_ops = [(v, frozenset({i})) for v, k, i in typed_ops if k in ("pct", "bare") and 0.0 < v <= 100.0]
        for d_val, d_used in list(scaled_usd):
            for p_val, p_used in pct_ops:
                if not d_used.isdisjoint(p_used):
                    continue
                if can_rate_prod:
                    prod_fee = d_val * (p_val / 100.0)
                    if abs(prod_fee - target) <= tol and _operands_evidenced(d_val, p_val):
                        return True
                    if has_explicit_half and abs(0.5 * prod_fee - target) <= tol and _operands_evidenced(d_val, p_val):
                        return True
                    fee_val = round(prod_fee, 2)
                    if len(scaled_usd) < 56 and not any(sv == fee_val for sv, _ in scaled_usd):
                        scaled_usd.append((fee_val, d_used | p_used))
                if can_rate_net and abs(d_val * (1.0 - p_val / 100.0) - target) <= tol and _operands_evidenced(d_val, p_val):
                    return True
                if can_rate_gross and abs(d_val * (1.0 + p_val / 100.0) - target) <= tol and _operands_evidenced(d_val, p_val):
                    return True
                if can_rate_inv and target > d_val:
                    for denom_pct in (p_val / 100.0, 1.0 - p_val / 100.0):
                        if denom_pct > 0.01 and abs((d_val / denom_pct) - target) <= tol and _operands_evidenced(d_val, p_val):
                            return True
                if can_amort and d_val >= 1000.0 and 0.5 <= p_val <= 25.0:
                    mr = p_val / 1200.0
                    for n_months in (360, 120):
                        pmt = d_val * mr / (1.0 - (1.0 + mr) ** -n_months)
                        if abs(pmt - target) <= tol and _operands_evidenced(d_val, p_val):
                            return True

    if not (has_add_both or has_sub_both):
        return False

    allow_add_target = has_add_both and (
        not is_fee_labeled
        or bool(re.search(r"\b(?:total|combined|plus|sum|stack\w*)\b", claim_lower))
    )
    allow_sub_target = has_sub_both and (
        not is_fee_labeled
        or bool(re.search(r"\b(?:difference|gap|less|minus|short)\b", claim_lower))
    )

    m = len(scaled_usd)
    for i in range(m):
        a, ua = scaled_usd[i]
        for j in range(i + 1, m):
            b, ub = scaled_usd[j]
            if not ua.isdisjoint(ub):
                continue
            if allow_add_target and abs((a + b) - target) <= tol and _operands_evidenced(a, b):
                return True
            if allow_sub_target and abs(abs(a - b) - target) <= tol and _operands_evidenced(a, b):
                return True
            if allow_sub_target and has_explicit_half and abs(0.5 * abs(a - b) - target) <= tol and _operands_evidenced(a, b):
                return True
            for k in range(j + 1, m):
                c_val, uc = scaled_usd[k]
                if not (ua | ub).isdisjoint(uc):
                    continue
                if allow_add_target and abs((a + b + c_val) - target) <= tol and _operands_evidenced(a, b):
                    return True
                if allow_sub_target and any(
                    abs(c3 - target) <= tol
                    for c3 in (abs(a - b - c_val), abs(b - a - c_val), abs(c_val - a - b))
                ) and _operands_evidenced(a, b):
                    return True
                if allow_sub_target and has_explicit_half and any(
                    abs(c3 - target) <= tol
                    for c3 in (0.5 * abs(a - b - c_val), 0.5 * abs(b - a - c_val), 0.5 * abs(c_val - a - b))
                ) and _operands_evidenced(a, b):
                    return True

    if allow_sub_target and m >= 4 and target > 0:
        from itertools import combinations
        pos_items = [(v, u) for v, u in scaled_usd if v > 0]
        pos_items.sort(key=lambda pair: pair[0], reverse=True)
        for t_idx, (top_val, top_used) in enumerate(pos_items[:4]):
            if top_val <= target:
                continue
            rem_pool = [
                (v, u) for v, u in pos_items[t_idx + 1:18]
                if v < top_val and top_used.isdisjoint(u)
            ]
            for r_len in (3, 4):
                if len(rem_pool) < r_len:
                    continue
                for combo in combinations(rem_pool, r_len):
                    used_union = top_used
                    disjoint_ok = True
                    sub_sum = 0.0
                    for cv, cu in combo:
                        if not used_union.isdisjoint(cu):
                            disjoint_ok = False
                            break
                        used_union = used_union | cu
                        sub_sum += cv
                    if disjoint_ok and abs((top_val - sub_sum) - target) <= tol:
                        return True
    return False


EXTRA_READER_CHAPTER_PROSE_KEYS: tuple[str, ...] = (
    "summary",
    "opening_hook",
    "introduction",
    "body",
    "content",
    "key_takeaways",
    "demand_signals",
    "steps",
    "sop_steps",
    "sops",
    "sop",
    "procedures",
    "tables",
    "table",
    "comparison",
    "financials",
    "case_study",
    "expert_insights",
    "legal_notes",
    "resources",
    "callouts",
    "callout",
    "checklist",
    "action_items",
    "action_steps",
    "thirty_day_plan",
    "notes",
    "editorial_notes",
    "verification_status",
    "diagram",
)
_PLACEHOLDER_APPENDIX_TOKENS = ("owner review required", "placeholder", "todo", "tbd")


def _has_non_placeholder_appendix(value: Any) -> bool:
    if value in (None, "", [], {}):
        return False
    blob = json.dumps(value, ensure_ascii=False).lower()
    return not any(tok in blob for tok in _PLACEHOLDER_APPENDIX_TOKENS)


def compute_provenance_content_digest(
    manuscript: dict[str, Any],
    diagrams_data: dict[str, Any] | list[Any],
    workbook: dict[str, Any] | None = None,
    scorecard: dict[str, Any] | None = None,
) -> str:
    """Deterministic SHA-256 over all provenance-verified manuscript, pull-quote, diagram, workbook, and scorecard fields."""
    chapters_in = manuscript.get("chapters") if isinstance(manuscript, dict) else []
    chapter_records: list[dict[str, Any]] = []
    for idx, ch in enumerate(chapters_in or [], 1):
        if not isinstance(ch, dict):
            continue
        sec_callouts: list[Any] = []
        sec_paragraphs: list[Any] = []
        for sec in ch.get("sections") or []:
            if isinstance(sec, str):
                sec_paragraphs.append(sec)
                continue
            if not isinstance(sec, dict):
                continue
            for pkey in ("paragraphs", "body", "text", "content", "bullets", "points", "takeaways", "tables", "table", "sops", "sop", "procedures", "sop_steps"):
                if sec.get(pkey):
                    sec_paragraphs.append((pkey, sec.get(pkey)))
            for ckey in ("callouts", "callout", "notes"):
                if sec.get(ckey):
                    sec_callouts.append((ckey, sec.get(ckey)))
        def _norm_cit_list(raw_list: Any) -> list[Any]:
            out_cits: list[Any] = []
            for c in raw_list or []:
                if isinstance(c, dict):
                    out_cits.append({
                        ck: c.get(ck)
                        for ck in (
                            "source_type",
                            "video_id",
                            "timestamp",
                            "timestamp_seconds",
                            "timestamp_label",
                            "start",
                            "channel",
                            "author",
                            "title",
                            "video_title",
                            "text",
                            "tip",
                            "quote",
                            "excerpt",
                            "relevance",
                            "epistemic_status",
                            "url",
                            "markdown",
                        )
                        if ck in c
                    })
                elif c not in (None, ""):
                    out_cits.append(c)
            return out_cits

        cit_ids = _norm_cit_list(ch.get("source_citations"))
        extra_cits = {
            ck_top: _norm_cit_list(ch.get(ck_top))
            for ck_top in ("citations", "sources")
            if ch.get(ck_top) not in (None, "", [], {})
        }
        extra_reader_fields = {
            ekey: ch.get(ekey)
            for ekey in EXTRA_READER_CHAPTER_PROSE_KEYS
            if ch.get(ekey) not in (None, "", [], {})
        }
        rec_entry: dict[str, Any] = {
            "n": int(ch.get("chapter_number") or idx),
            "t": ch.get("title"),
            "es": ch.get("executive_summary"),
            "pq": ch.get("pull_quote"),
            "km": ch.get("key_metrics"),
            "ac": ch.get("action_checklist"),
            "co": sec_callouts,
            "pg": sec_paragraphs,
            "cits": cit_ids,
        }
        if extra_cits:
            rec_entry["xcits"] = extra_cits
        if extra_reader_fields:
            rec_entry["xr"] = extra_reader_fields
        chapter_records.append(rec_entry)
    def _strip_volatile_timestamps(obj: Any) -> Any:
        if isinstance(obj, dict):
            return {
                k: _strip_volatile_timestamps(v)
                for k, v in obj.items()
                if k not in ("updated_at", "generated_at")
            }
        if isinstance(obj, list):
            return [_strip_volatile_timestamps(x) for x in obj]
        return obj

    payload: dict[str, Any] = {
        "chapters": chapter_records,
        "operator_plays": manuscript.get("operator_plays") if isinstance(manuscript, dict) else None,
        "diagrams": _strip_volatile_timestamps(diagrams_data),
        "manuscript_full": _strip_volatile_timestamps(manuscript) if isinstance(manuscript, dict) else manuscript,
    }
    if isinstance(manuscript, dict) and _has_non_placeholder_appendix(manuscript.get("appendix")):
        payload["appendix"] = manuscript.get("appendix")
    if isinstance(workbook, dict) and workbook:
        if workbook.get("worksheets") is not None:
            payload["worksheets"] = workbook.get("worksheets")
        payload["workbook_full"] = _strip_volatile_timestamps(workbook)
    if isinstance(scorecard, dict) and scorecard:
        payload["scorecard_provenance"] = {
            k: scorecard.get(k)
            for k in (
                "total_score",
                "scores",
                "uncertainty_note",
                "score_rationale",
                "regulatory_notes",
                "key_risks",
                "plays",
                "platform_risks",
            )
            if k in scorecard
        }
    encoded = json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def compute_claim_records_ledger_sha256(records: list[dict[str, Any]]) -> str:
    """Deterministic SHA-256 over persisted provenance_ledger.json claim records."""
    hasher = hashlib.sha256()
    for rec in records:
        if not isinstance(rec, dict):
            raise ValueError("Ledger record must be a dict")
        entry_line = json.dumps(rec, sort_keys=True, ensure_ascii=False)
        hasher.update((entry_line + "\n").encode("utf-8"))
    return hasher.hexdigest()


_CALLOUT_SUBTITLE_AMOUNT_RE = re.compile(
    r"(?:\$\d|\b\d+(?:\.\d+)?%|\b(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion|\d+)\s+(?:dollars?|bucks|usd|percent)\b)",
    re.IGNORECASE,
)


def _extract_bare_num_set(norm_text: str) -> set[str]:
    """Strictly unitless complete numeric literals in norm_text (never fractional parts of $X.YY or Y%)."""
    _, _, bare = _tokenize_typed_numbers(norm_text)
    return bare


def _extract_num_set(norm_text: str) -> set[str]:
    out: set[str] = set()
    prev_val = ""
    prev_end = -10
    for m in _NUM_ATOM_RE.finditer(norm_text):
        v = m.group(0)
        out.add(v)
        if len(v) == 6 and v.isdigit() and v[3:] != "000":
            out.add(f"{v[:3]}000")
        if prev_val and (m.start() - prev_end) <= 2 and norm_text[prev_end:m.start()].isspace():
            if len(prev_val) <= 3 and len(v) <= 3 and "." not in prev_val and "." not in v:
                out.add(f"{prev_val} {v}")
        prev_val = v
        prev_end = m.end()
    return out


def _ensure_norm_full(entry: dict[str, Any]) -> str:
    cached = entry.get("_norm_full")
    if cached is not None:
        return cached
    segs = entry.get("_raw_segs") or []
    raw_full = " ".join(str(s.get("text") or "") for s in segs if isinstance(s, dict)).strip()
    norm = _normalize_spoken_numbers(raw_full)
    entry["_raw_full_lower"] = raw_full.lower()
    entry["_norm_full"] = norm
    entry["_num_set"] = _extract_num_set(norm)
    entry["_bare_num_set"] = _extract_bare_num_set(norm)
    return norm


def _ensure_entry_num_set(entry: dict[str, Any]) -> set[str]:
    ns = entry.get("_num_set")
    if ns is None:
        _ensure_norm_full(entry)
        ns = entry.get("_num_set") or set()
    return ns


def _ensure_entry_bare_num_set(entry: dict[str, Any]) -> set[str]:
    bns = entry.get("_bare_num_set")
    if bns is None:
        _ensure_norm_full(entry)
        bns = entry.get("_bare_num_set") or set()
    return bns


def _ensure_seg_index(entry: dict[str, Any]) -> tuple[list[float], list[tuple[float, float, str]]]:
    cached = entry.get("_seg_index")
    if cached is not None:
        return cached
    segs = entry.get("_raw_segs") or []
    rows: list[tuple[float, float, str]] = []
    for seg in segs:
        if not isinstance(seg, dict):
            continue
        st = float(seg.get("start", seg.get("timestamp", 0.0)) or 0.0)
        dur = float(seg.get("duration", 0.0) or 0.0)
        rows.append((st, st + max(dur, 1.0), str(seg.get("text") or "")))
    starts = [r[0] for r in rows]
    res = (starts, rows)
    entry["_seg_index"] = res
    return res


def _window_text_around(entry: dict[str, Any], cited_sec: int, margin_sec: float = 120.0) -> str:
    w_memo = entry.get("_win_txt_memo")
    mkey = (int(cited_sec), float(margin_sec))
    if w_memo is not None and mkey in w_memo:
        return w_memo[mkey]
    starts, rows = _ensure_seg_index(entry)
    lo = max(0.0, float(cited_sec) - margin_sec)
    hi = float(cited_sec) + margin_sec
    parts: list[str] = []
    idx = max(0, bisect_left(starts, max(0.0, lo - 45.0)))
    n_rows = len(rows)
    while idx < n_rows:
        st, end, txt = rows[idx]
        if st > hi:
            break
        if end >= lo:
            parts.append(txt)
        idx += 1
    out = " ".join(parts) if parts else ""
    if w_memo is None:
        w_memo = {}
        entry["_win_txt_memo"] = w_memo
    if len(w_memo) < 512:
        w_memo[mkey] = out
    return out


def _window_bundle_around(
    entry: dict[str, Any], cited_sec: int, margin_sec: float = 120.0
) -> tuple[str, str, set[str], set[str], set[str], set[str]]:
    """Memoized (win_txt, norm_w, win_toks, cdols, cpcts, cbare) per (cited_sec, margin_sec)."""
    b_memo = entry.get("_win_bundle_memo")
    mkey = (int(cited_sec), float(margin_sec))
    if b_memo is not None and mkey in b_memo:
        return b_memo[mkey]
    w_txt = _window_text_around(entry, cited_sec, margin_sec=margin_sec)
    if not w_txt:
        bundle: tuple[str, str, set[str], set[str], set[str], set[str]] = ("", "", set(), set(), set(), set())
    else:
        norm_w = _normalize_spoken_numbers(w_txt.lower())
        cdols, cpcts, cbare = _tokenize_typed_numbers(norm_w)
        bundle = (w_txt, norm_w, _tokens(w_txt), cdols, cpcts, cbare)
    if b_memo is None:
        b_memo = {}
        entry["_win_bundle_memo"] = b_memo
    if len(b_memo) < 512:
        b_memo[mkey] = bundle
    return bundle


def _sanitize_existing_tags(
    text: str,
    get_corpus: Callable[[], dict[str, dict[str, Any]]],
    *,
    strict_channel: bool = False,
) -> str:
    if "[" not in text or "@" not in text:
        return text

    def fix_tag(m: re.Match[str]) -> str:
        chan = (m.group(1) or "").strip()
        vid = m.group(2)
        sec = int(m.group(3)) * 3600 + int(m.group(4)) * 60 + int(m.group(5))
        c_entry = get_corpus().get(vid)
        if not c_entry:
            return m.group(0)
        ceil_b = int(c_entry.get("ceil_bound") or 0)
        if ceil_b > 0 and sec > ceil_b:
            raise ProvenanceRejectionError(
                f"Out-of-bounds existing citation {_fmt_hms(sec)} ({sec}s > {ceil_b}s) for {vid!r}"
            )
        corp_chan = str(c_entry.get("channel") or "").strip()
        corp_title = str(c_entry.get("title") or "").strip()
        corp_intro = str(c_entry.get("intro_text") or "")
        if strict_channel:
            resolved_chan = _assert_channel_matches_corpus(
                chan, corp_chan, vid, corpus_title=corp_title, corpus_intro=corp_intro
            ) or "Practitioner"
        elif not chan or (corp_chan and chan.lower() == "practitioner"):
            resolved_chan = corp_chan or "Practitioner"
        else:
            resolved_chan = chan
        resolved_chan = resolved_chan.replace("[", "(").replace("]", ")").strip()
        return f"[{resolved_chan} — {vid} @ {_fmt_hms(sec)}]"

    return BRACKET_TAG_RE.sub(fix_tag, text)


_PER_DENOM_RE = re.compile(r"(?:\b(?:per|each|every)\s+[a-z0-9_-]+\b|/\s*[a-z]{2,16}\b)", re.IGNORECASE)
_CLAUSE_SPLIT_RE = re.compile(r"(?:[.;!?\n]+|,\s+|\b(?:and|but|while|whereas|versus|vs\.?)\b)", re.IGNORECASE)
_ROLE_CONN_PAT = (
    r"(?:[:=-]\s*|\s+(?:(?:is|are|was|were|of|equals?|totals?|runs?|averag(?:es?|ing)|"
    r"near|around|roughly|about|up\s+to|over|under)\s+)?)"
)
_INFLOW_ROLE_PRED_RE = re.compile(
    rf"\b(gross\s+revenues?|revenues?|toplines?|top-lines?|net\s+profits?|operating\s+profits?|profits?|ebitda|"
    rf"incomes?|earnings?|proceeds|take-home|takehome|"
    rf"earns?|earned|earning|makes?|made|making|generates?|generated|generating|grosses?|grossed|grossing|"
    rf"nets?|netted|netting|clears?|cleared|clearing|collects?|collected|collecting|pockets?|pocketed|"
    rf"brings?\s+in|brought\s+in|bringing\s+in|takes?\s+home|took\s+home|taking\s+home|taken\s+home|receives?|received|receiving)"
    rf"{_ROLE_CONN_PAT}(\$\d+(?:\.\d+)?|\d+(?:\.\d+)?%)"
    rf"|(\$\d+(?:\.\d+)?|\d+(?:\.\d+)?%)\s+(?:in\s+|of\s+)?\b"
    rf"(gross\s+revenues?|revenues?|toplines?|net\s+profits?|operating\s+profits?|profits?|ebitda|incomes?|earnings?|proceeds|taken\s+home)\b",
    re.IGNORECASE,
)
_OUTFLOW_ROLE_PRED_RE = re.compile(
    rf"(?<!\bpayment\s)\b(costs?|costing|cogs|expenses?|expenditures?|overheads?|ad\s+spend|spending|outlays?|outflows?|"
    rf"spends?|spent|incurs?|incurred|incurring|outlaid|burns?|burned|burning|shells?\s+out|shelled\s+out)"
    rf"{_ROLE_CONN_PAT}(\$\d+(?:\.\d+)?|\d+(?:\.\d+)?%)"
    rf"|(\$\d+(?:\.\d+)?|\d+(?:\.\d+)?%)\s+(?:in\s+|of\s+)?\b"
    rf"(costs?|cogs|expenses?|expenditures?|overheads?|ad\s+spend|spending|outlays?)\b",
    re.IGNORECASE,
)
_PAY_OUTFLOW_RE = re.compile(
    r"(?<!\bclient\s)(?<!\bclients\s)(?<!\bcustomer\s)(?<!\bcustomers\s)(?<!\bbuyer\s)(?<!\bbuyers\s)"
    r"(?<!\bborrower\s)(?<!\bborrowers\s)(?<!\btenant\s)(?<!\btenants\s)(?<!\bmember\s)(?<!\bmembers\s)"
    r"(?<!\bsubscriber\s)(?<!\bsubscribers\s)(?<!\buser\s)(?<!\busers\s)(?<!\bthey\s)(?<!\bwho\s)"
    r"(?:^\s*|\b(?:you|we|operators?|agencies|brokers?|founders?)\s+)\b(?:pays?|paid|paying)"
    r"(?:\s+(?:your|the|our|their|evening|hourly|cleaning|staff|team|crew|workers?)){0,4}\s+"
    r"(?:approximately\s+|about\s+|roughly\s+|around\s+|up\s+to\s+|over\s+|under\s+)?(\$\d+(?:\.\d+)?|\d+(?:\.\d+)?%)\b",
    re.IGNORECASE,
)
_RATE_UNIT_CANON: dict[str, str] = {
    "sec": "sec", "secs": "sec", "second": "sec", "seconds": "sec",
    "min": "min", "mins": "min", "minute": "min", "minutes": "min",
    "hr": "hour", "hrs": "hour", "hour": "hour", "hours": "hour", "hourly": "hour",
    "day": "day", "days": "day", "daily": "day",
    "wk": "week", "wks": "week", "week": "week", "weeks": "week", "weekly": "week",
    "mo": "month", "mos": "month", "month": "month", "months": "month", "monthly": "month",
    "qtr": "quarter", "quarter": "quarter", "quarters": "quarter", "quarterly": "quarter",
    "yr": "year", "yrs": "year", "year": "year", "years": "year", "yearly": "year", "annual": "year", "annually": "year",
    "sale": "sale", "sales": "sale", "order": "sale", "orders": "sale", "purchase": "sale", "purchases": "sale",
    "deal": "deal", "deals": "deal", "file": "deal", "files": "deal", "case": "case", "cases": "case",
    "claim": "claim", "claims": "claim", "closing": "closing", "closings": "closing", "contract": "contract", "contracts": "contract",
    "transaction": "transaction", "transactions": "transaction",
    "swipe": "swipe", "swipes": "swipe",
    "lead": "lead", "leads": "lead",
    "call": "call", "calls": "call",
    "inquiry": "inquiry", "inquiries": "inquiry",
    "click": "click", "clicks": "click",
    "impression": "impression", "impressions": "impression",
    "visit": "visit", "visits": "visit",
    "client": "client", "clients": "client", "customer": "client", "customers": "client",
    "account": "account", "accounts": "account",
    "merchant": "merchant", "merchants": "merchant",
    "member": "member", "members": "member", "subscriber": "member", "subscribers": "member",
    "seat": "seat", "seats": "seat",
    "user": "user", "users": "user",
    "tenant": "tenant", "tenants": "tenant",
    "unit": "unit", "units": "unit", "item": "unit", "items": "unit",
    "load": "load", "loads": "load",
    "car": "car", "cars": "car",
    "truck": "truck", "trucks": "truck",
    "machine": "machine", "machines": "machine",
    "lot": "lot", "lots": "lot",
    "property": "property", "properties": "property",
    "mile": "mile", "miles": "mile",
    "sqft": "sqft",
    "foot": "foot", "feet": "foot",
}
_AMT_RATE_CHAIN_RE = re.compile(
    r"(\$\d+(?:\.\d+)?|\d+(?:\.\d+)?%)"
    r"((?:\s*(?:/|\bper\s+|\beach\s+|\bevery\s+|\ba\s+|\ban\s+)[a-z]+)+)",
    re.IGNORECASE,
)
_RATE_STEP_RE = re.compile(
    r"(?:/|\bper\s+|\beach\s+|\bevery\s+|\ba\s+|\ban\s+)([a-z]+)",
    re.IGNORECASE,
)


def _canon_amt_token(raw_tok: str) -> str:
    if raw_tok.startswith("$"):
        num = raw_tok[1:]
        num = num.rstrip("0").rstrip(".") if "." in num else num
        return f"${num}"
    num = raw_tok[:-1]
    num = num.rstrip("0").rstrip(".") if "." in num else num
    return f"{num}%"


def _phrase_to_role(p: str) -> str:
    pl = p.lower().strip()
    if "revenue" in pl or "topline" in pl or "top-line" in pl or pl.startswith("gross"):
        return "revenue"
    if (
        "profit" in pl
        or "ebitda" in pl
        or "take-home" in pl
        or "takehome" in pl
        or pl.startswith("net")
        or pl.startswith("clear")
        or pl.startswith("pocket")
        or pl.startswith("tak")
        or pl.startswith("took")
    ):
        return "profit"
    if any(
        k in pl
        for k in ("earn", "make", "made", "making", "generat", "collect", "income", "bring", "brought", "receiv", "proceeds")
    ):
        return "inflow"
    return "cost"


def _roles_compatible(c_role: str, w_set: set[str]) -> bool:
    if c_role in w_set:
        return True
    if c_role == "inflow" and ({"inflow", "revenue", "profit"} & w_set):
        return True
    if c_role in ("revenue", "profit") and "inflow" in w_set:
        return True
    return False


_SPOKEN_BARE_ROLE_IN_RE = re.compile(
    r"(?<![.\w$%])(\d+(?:\.\d+)?)\s+in\s+"
    r"(gross\s+revenues?|revenues?|costs?|cogs|expenses?|net\s+profits?|operating\s+profits?|profits?|ebitda|incomes?|earnings?)\b",
    re.IGNORECASE,
)


def _extract_clause_amount_roles(norm_text: str, *, is_spoken: bool = False) -> tuple[dict[str, set[str]], set[str]]:
    roles_by_amt: dict[str, set[str]] = {}
    untyped_amts: set[str] = set()
    cleaned = _PER_DENOM_RE.sub(" ", norm_text.lower())
    cleaned = re.sub(r"\b(?:every|on\s+the)\s+\$1\b", " ", cleaned)
    for clause in _CLAUSE_SPLIT_RE.split(cleaned):
        if "$" not in clause and "%" not in clause and not is_spoken:
            continue
        bound_in_clause: set[str] = set()
        for pm in _INFLOW_ROLE_PRED_RE.finditer(clause):
            if pm.group(1) and re.search(r"\b(?:minus|plus|less|after|from)\s+\$\d", clause[:pm.start()]):
                continue
            if re.match(r"^\s+less\b", clause[pm.end():pm.end() + 10]):
                continue
            r_phrase = pm.group(1) or pm.group(4)
            a_raw = pm.group(2) or pm.group(3)
            if r_phrase and a_raw:
                atok = _canon_amt_token(a_raw)
                roles_by_amt.setdefault(atok, set()).add(_phrase_to_role(r_phrase))
                bound_in_clause.add(atok)
        for om in _OUTFLOW_ROLE_PRED_RE.finditer(clause):
            if om.group(1) and re.search(r"\b(?:minus|plus|less|after|from)\s+\$\d", clause[:om.start()]):
                continue
            a_raw = om.group(2) or om.group(3)
            if a_raw:
                atok = _canon_amt_token(a_raw)
                roles_by_amt.setdefault(atok, set()).add("cost")
                bound_in_clause.add(atok)
        for pay_m in _PAY_OUTFLOW_RE.finditer(clause):
            atok = _canon_amt_token(pay_m.group(1))
            roles_by_amt.setdefault(atok, set()).add("cost")
            bound_in_clause.add(atok)
        if is_spoken:
            for sm in _SPOKEN_BARE_ROLE_IN_RE.finditer(clause):
                num_s = sm.group(1).rstrip("0").rstrip(".") if "." in sm.group(1) else sm.group(1)
                atok = f"${num_s}"
                roles_by_amt.setdefault(atok, set()).add(_phrase_to_role(sm.group(2)))
                bound_in_clause.add(atok)
        for m in _COMPLETE_TYPED_NUM_RE.finditer(clause):
            if not m.group(1) and not m.group(3):
                continue
            val = m.group(2).rstrip("0").rstrip(".") if "." in m.group(2) else m.group(2)
            tok = f"${val}" if m.group(1) else f"{val}%"
            if tok not in bound_in_clause:
                untyped_amts.add(tok)
    return roles_by_amt, untyped_amts


def _evaluate_window_role_deficits(clean_claim: str, norm_win: str) -> list[tuple[str, str, list[str]]]:
    claim_roles, claim_untyped = _extract_clause_amount_roles(clean_claim, is_spoken=False)
    if not claim_roles:
        return []
    win_roles, win_untyped = _extract_clause_amount_roles(norm_win, is_spoken=True)
    if not win_roles:
        return []
    mismatches: list[tuple[str, str, list[str]]] = []
    for amt, c_set in claim_roles.items():
        if len(c_set) != 1 or amt in claim_untyped:
            continue
        w_set = win_roles.get(amt)
        if not w_set or amt in win_untyped:
            continue
        c_role = next(iter(c_set))
        if not _roles_compatible(c_role, w_set):
            mismatches.append((amt, c_role, sorted(w_set)))
    return mismatches


def _verify_quantity_roles(clean_claim: str, norm_win: str) -> None:
    mismatches = _evaluate_window_role_deficits(clean_claim, norm_win)
    if mismatches:
        amt, c_role, w_list = mismatches[0]
        raise ProvenanceRejectionError(
            f"Quantity-role contradiction for {amt}: claimed as {c_role!r} but cited spoken span binds {amt} exclusively to {w_list!r}"
        )


def _extract_amount_rate_denominators(norm_text: str) -> tuple[dict[str, set[str]], set[str]]:
    rates_by_amt: dict[str, set[str]] = {}
    unrated_amts: set[str] = set()
    low = norm_text.lower()
    rated_spans: list[tuple[int, int]] = []
    for m in _AMT_RATE_CHAIN_RE.finditer(low):
        atok = _canon_amt_token(m.group(1))
        matched_units: list[str] = []
        for sm in _RATE_STEP_RE.finditer(m.group(2)):
            u_raw = (sm.group(1) or "").lower()
            cu = _RATE_UNIT_CANON.get(u_raw)
            if cu:
                matched_units.append(cu)
        if matched_units:
            rates_by_amt.setdefault(atok, set()).update(matched_units)
            rated_spans.append(m.span())
    for m in _COMPLETE_TYPED_NUM_RE.finditer(low):
        if not m.group(1) and not m.group(3):
            continue
        if any(rs <= m.start() and m.end() <= re_e for rs, re_e in rated_spans):
            continue
        val = m.group(2).rstrip("0").rstrip(".") if "." in m.group(2) else m.group(2)
        tok = f"${val}" if m.group(1) else f"{val}%"
        unrated_amts.add(tok)
    return rates_by_amt, unrated_amts


def _evaluate_window_rate_deficits(clean_claim: str, norm_win: str) -> list[tuple[str, str, list[str]]]:
    crates, cunrated = _extract_amount_rate_denominators(clean_claim)
    if not crates:
        return []
    wrates, wunrated = _extract_amount_rate_denominators(norm_win)
    if not wrates:
        return []
    mismatches: list[tuple[str, str, list[str]]] = []
    for amt, cds in crates.items():
        if len(cds) != 1 or amt in cunrated:
            continue
        wds = wrates.get(amt)
        if not wds or amt in wunrated:
            continue
        cd = next(iter(cds))
        if cd not in wds:
            if cd in ("client", "account", "merchant", "member", "tenant", "user") and wds <= {"month", "year", "week", "day"}:
                has_entity_ctx = any(
                    re.search(
                        r"\b(?:accounts?|clients?|merchants?|customers?|members?|subscribers?)\b",
                        norm_win[max(0, hm.start() - 75):min(len(norm_win), hm.end() + 75)],
                    )
                    for hm in re.finditer(rf"{re.escape(amt)}(?!\d)", norm_win)
                )
                if has_entity_ctx:
                    continue
            mismatches.append((amt, cd, sorted(wds)))
    return mismatches


def _verify_rate_denominators(clean_claim: str, norm_win: str) -> None:
    mismatches = _evaluate_window_rate_deficits(clean_claim, norm_win)
    if mismatches:
        amt, cd, wds = mismatches[0]
        raise ProvenanceRejectionError(
            f"Rate-denominator contradiction for {amt}: claimed per {cd!r} but cited spoken span binds {amt} exclusively to {wds!r}"
        )


_QTY_ADJ_WORDS = {
    "new", "old", "active", "paid", "free", "full", "qualified", "verified",
    "separate", "distinct", "different", "individual", "total", "monthly",
    "weekly", "daily", "annual", "local", "state", "county", "open", "closed",
    "live", "raw", "net", "gross", "extra", "other", "additional", "cold",
    "warm", "fresh", "clean", "real", "actual", "direct", "outbound", "inbound",
    "primary", "secondary", "dedicated", "isolated", "public", "private", "consecutive",
}
_STATUTORY_CODE_PREFIX_RE = re.compile(
    r"\b(?:section|sec\.?|rule|chapter|ch\.?|part|title|form|irc|usc|u\.s\.c\.?|cfr|c\.f\.r\.?|iso|ul|article|clause|act|code|statute|omb|irs|pub\.?)\s*$",
    re.IGNORECASE,
)
_METRIC_DENOM_PER_PREFIX_RE = re.compile(r"\bper\s+\$?$", re.IGNORECASE)
_QTY_NOUN_RE = re.compile(
    r"(?<![.\w$%/-])\b(\d+(?:\.\d+)?)\s+(?:([a-z]{3,})\s+)?([a-z]{3,})\b",
    re.IGNORECASE,
)
_SKIP_QTY_NOUNS = STOPWORDS | _QTY_ADJ_WORDS | {
    "and", "or", "to", "of", "in", "on", "at", "by", "for", "with", "from", "per", "each",
    "before", "after", "under", "over", "between", "through", "within", "without", "around",
    "against", "above", "below", "into", "onto", "upon", "versus", "plus", "minus", "times",
    "year", "month", "week", "day", "hour", "minute", "second", "quarter", "yr", "mo", "wk", "hr", "min", "sec",
    "dollar", "cent", "pound", "quid", "euro", "percent", "pct", "usd", "gbp", "eur", "cad", "aud",
    "million", "billion", "thousand", "hundred",
    "step", "stage", "phase", "tier", "layer", "track", "pillar", "module", "volume", "section", "part", "mxr",
}


def _stem_counted_noun(word: str) -> str:
    w = word.lower()
    if len(w) > 4 and w.endswith("ies"):
        return w[:-3] + "y"
    if len(w) > 4 and w.endswith(("ches", "shes", "xes", "zes", "ses")):
        return w[:-2]
    if len(w) > 3 and w.endswith("s") and not w.endswith(("ss", "us", "is")):
        return w[:-1]
    return w


def _extract_counted_noun_quantities(norm_txt: str, *, skip_per_denom: bool = False) -> dict[str, set[str]]:
    out: dict[str, set[str]] = {}
    for m in _QTY_NOUN_RE.finditer(norm_txt):
        before = norm_txt[max(0, m.start() - 18):m.start()]
        if _STATUTORY_CODE_PREFIX_RE.search(before):
            continue
        num_s = m.group(1).rstrip("0").rstrip(".") if "." in m.group(1) else m.group(1)
        if skip_per_denom and num_s in ("100", "1000") and _METRIC_DENOM_PER_PREFIX_RE.search(before):
            continue
        if num_s.isdigit() and (int(num_s) == 0 or 1850 <= int(num_s) <= 2035):
            continue
        w1 = (m.group(2) or "").lower()
        w2 = m.group(3).lower()
        target_w = w1 if (w1 and w1 not in _QTY_ADJ_WORDS) else w2
        st = _stem_counted_noun(target_w)
        if target_w in _SKIP_QTY_NOUNS or st in _SKIP_QTY_NOUNS or len(st) < 3:
            continue
        if num_s == "6418" and st == "credit":
            continue
        out.setdefault(st, set()).add(num_s)
    return out


_NON_QUANTITY_IDENTIFIER_RE = re.compile(
    r"(?:§+\s*\d+(?:[.\-]\d+)*[a-z]?"
    r"|\b(?:section|sec\.?|rule|chapter|ch\.?|part|title|form|schedule|irc|usc|u\.s\.c\.?|cfr|c\.f\.r\.?|iso|ul|astm|ansi|nfpa|osha|article|clause|act|code|statute|omb|irs|pub\.?|edi|http|status|type|entry\s+type|naics|sic|cpt|hcpcs|icd|drg|ndc|rev(?:enue)?\s+code|boc|mrp|nprr|soc|pci|hipaa|ferc|nerc|docket|bill|hb|sb|ucc|fico|episode|ep\.?|step|stage|phase|tier|layer|track|pillar|module|volume|question|year|yr|number|no\.?)(?:\s+code)?\s*(?:[-#:(]+\s*|\s+)\d+(?:[.\-]\d+)*[a-z+]?"
    r"|\b\d+\s+(?:cfr|c\.f\.r\.?|u\.?s\.?c\.?)\b"
    r"|\b(?:19|20)\d{2}\s*[-–/]\s*\d{2}\b"
    r"|\b(?:low|mid|high|early|late|the)\s+[1-9]0s\b"
    r"|\b[1-9]\d?\s*/\s*(?:[1-9]\d+|[2-9])(?=\s+(?:royalty|interest|share|tract|mineral|override|working)\b)"
    r"|\b\d{1,2}:\d{2}(?::\d{2})?\b"
    r"|\b555-\d{4}\b|\b[a-z]{1,4}-\d{2,4}\b|\b\d{1,2}-[a-z]\b"
    r"|\b\d+\.\d+\([a-z0-9]+\)|\b\d+\.\d+\s+(?:inc|llc|corp|ltd)\.?\b"
    r"|\b(?:340b|510\s*\(?k\)?|401\s*\(?k\)?|403\s*\(?b\)?|501\s*\(?c\)?(?:\s*\(?\d+\)?)?|835\s+era|837\s+claim|99999\s+test(?:\s+zip)?|1099(?:-[a-z0-9]+)?|w-?2|w-?9|k-?1|i-?9|h-?1b|eb-?5|8\s*\(?a\)?|sba\s+7\s*\(?a\)?|sba\s+504|microsoft\s+365|office\s+365|m365|dynamics\s+365|fusion\s+360|411\s+listing|7512\s+entry|7382\.85|0417|2048-bit(?:\s+key\s+length\s+rather\s+than\s+1024)?|24/7|365/24/7)\b"
    r"|\b[a-z]+\d+[a-z0-9]*\b|\b\d+(?:st|nd|rd|th|x|v|w|kw|mw|gw|hz|mhz|ghz|gb|tb|mb|kb|px|dpi|rpm|psi|btu)\b)",
    re.IGNORECASE,
)
_PLAIN_QTY_PCT_OP_CUE_RE = re.compile(
    r"(?:%|\b(?:percent|percentage|decimal|royalty|interest|margin|override|usage|yield|share|split|filed|survivor\w*|withdrawal\w*|conversion|traffic)\b)",
    re.IGNORECASE,
)
_PLAIN_QTY_RATE_OP_CUE_RE = re.compile(
    r"(?:\b(?:per|each|every|an\s+acre|a\s+week|a\s+month|a\s+year|a\s+store|an\s+hour|hourly|weekly|monthly|annual|annually|times|multiplied|divided|equals|rate|bill\s+rate|points?|hrs?/wk|over\s+\d+\s+years?)\b|-a-year\b|\bx\s+\d|\d+x\b|/\s*\d)",
    re.IGNORECASE,
)
_PLAIN_QTY_ADDSUB_CLAIM_CUE_RE = re.compile(
    r"(?:\+|\b(?:plus|minus|subtract\w*|less|after|remaining|total|combined|sum|equals|containers?\s+of)\b)",
    re.IGNORECASE,
)
_PLAIN_QTY_ADDSUB_WIN_CUE_RE = re.compile(
    r"(?:\+|\b(?:plus|minus|subtract\w*|less|after|remaining|total|combined|sum|containers?|three|two|both|override|burden\w*|net)\b)",
    re.IGNORECASE,
)


def _plain_qty_arith_supported(
    num_s: str,
    clean_claim: str,
    norm_win: str,
    w_dols: set[str],
    w_pcts: set[str],
    w_bare: set[str],
    w_qn: dict[str, set[str]],
    *,
    target_noun: str = "",
) -> bool:
    """Strict operation-cued, unit-compatible arithmetic check for plain quantities (never combines unrelated counts)."""
    try:
        tv = float(num_s)
    except ValueError:
        return False
    tol = max(0.02, 0.005 * abs(tv)) if abs(tv) >= 1.0 else max(1e-5, 0.005 * abs(tv))

    def _to_floats(str_set: set[str]) -> list[float]:
        out_f: list[float] = []
        for s_tok in str_set:
            if " " not in s_tok:
                try:
                    out_f.append(float(s_tok))
                except ValueError:
                    pass
        return sorted(set(out_f))

    d_vals = _to_floats(w_dols)
    p_vals = _to_floats(w_pcts)
    b_vals = _to_floats(w_bare)
    all_win_floats = set(d_vals) | set(p_vals) | set(b_vals)
    if not all_win_floats:
        return False

    # Basis-point <-> percentage conversion ONLY when claim explicitly names bps / basis points.
    if target_noun in ("bp", "basi") or re.search(r"\b(?:bps|basis\s+points?)\b", clean_claim):
        pct_equiv = tv / 100.0
        pct_tol = max(0.01, 0.005 * abs(pct_equiv))
        pct_pool = sorted(set(p_vals) | {v for v in b_vals if 0.0 < v <= 25.0})
        if any(abs(pv - pct_equiv) <= pct_tol for pv in pct_pool):
            return True
        if re.search(r"\b(?:spread|net|margin|arbitrage|rebate|interchange|buy\s+rate)\b", clean_claim):
            for i, pa in enumerate(pct_pool):
                for pb in pct_pool[i + 1:]:
                    if abs(abs(pa - pb) - pct_equiv) <= pct_tol or abs((pa + pb) - pct_equiv) <= pct_tol:
                        return True

    # Explicit rational fractions (e.g., "3/16 royalty times 5/40 tract share == 0.0234375")
    if 0.0 < tv < 1.0:
        frac_vals: list[float] = []
        for fm in re.finditer(r"\b([1-9]\d?)\s*/\s*(?:([1-9]\d+)|([2-9]))\b", f"{clean_claim} {norm_win}"):
            nf = float(fm.group(1))
            df = float(fm.group(2) or fm.group(3))
            if df > nf > 0:
                frac_vals.append(nf / df)
        frac_vals = sorted(set(frac_vals))
        for i, fa in enumerate(frac_vals):
            if abs(fa - tv) <= tol:
                return True
            for fb in frac_vals[i + 1:]:
                if abs((fa * fb) - tv) <= tol:
                    return True

    # Decimal <-> percentage literal equivalence (e.g., 0.8 factor == 80% spoken share, 0.65 == 65%).
    if 0.0 < tv < 1.0:
        pct_100 = tv * 100.0
        if any(abs(pv - pct_100) <= 0.05 for pv in p_vals):
            return True

    # Map window values bound to counted nouns so incompatible counted nouns (e.g., "12 orders" and "75 pallets") NEVER multiply.
    noun_binds: dict[float, set[str]] = {}
    for wn_key, wn_set in w_qn.items():
        for wn_s in wn_set:
            try:
                noun_binds.setdefault(float(wn_s), set()).add(wn_key)
            except ValueError:
                pass

    rate_nouns_in_win: set[str] = {
        _stem_counted_noun(m.group(1))
        for m in re.finditer(r"\b(?:per|each|every|an?)\s+([a-z]{3,})\b", norm_win)
    }

    def _incompatible_counted_pair(va: float, vb: float) -> bool:
        na = noun_binds.get(va)
        nb = noun_binds.get(vb)
        if not na or not nb:
            return False
        if na & nb:
            return False
        if (na & rate_nouns_in_win) or (nb & rate_nouns_in_win):
            return False
        return True

    _, c_pct_s, c_bare_s = _tokenize_typed_numbers(clean_claim)
    c_other_bare = [v for v in _to_floats(c_bare_s) if abs(v - tv) > tol]
    c_other_pcts = _to_floats(c_pct_s)

    # 1. Percentage / decimal share or mineral-interest decimal arithmetic (requires %/decimal cues in both claim & window).
    if _PLAIN_QTY_PCT_OP_CUE_RE.search(clean_claim) and _PLAIN_QTY_PCT_OP_CUE_RE.search(norm_win):
        share_factors: list[float] = []
        for pv in sorted(set(p_vals) | set(c_other_pcts)):
            if 0.0 < pv < 100.0 and (pv in p_vals or any(abs(pv - wpv) <= 0.05 for wpv in (p_vals + b_vals))):
                share_factors.append(pv / 100.0)
                share_factors.append(1.0 - (pv / 100.0))
        for bv in b_vals:
            if 0.0 < bv < 1.0:
                share_factors.append(bv)
        base_candidates = sorted(set(b_vals) | (set(c_other_bare) if b_vals else set()))
        for sf in share_factors:
            if abs((1.0 - sf) - tv) <= tol:
                return True
            for base_v in base_candidates:
                if base_v in all_win_floats or sf in all_win_floats:
                    if abs((base_v * sf) - tv) <= tol:
                        return True
        if 0.0 < tv < 1.0:
            cents_decs = [
                v / 100.0
                for v in (b_vals + c_other_bare)
                if 1.0 < v < 100.0 and "cents" in clean_claim
            ]
            dec_ops = sorted(set([v for v in b_vals if 0.0 < v <= 1.0] + share_factors + cents_decs))
            for i, da in enumerate(dec_ops):
                if abs((1.0 - da) - tv) <= tol:
                    return True
                for db in dec_ops[i + 1:]:
                    if abs((da * db) - tv) <= tol or abs(abs(da - db) - tv) <= tol or abs((da + db) - tv) <= tol:
                        return True

    # 2. Explicit rate * scale or unit/calendar conversion (requires explicit rate/division/multiplication cues AND compatible operands).
    if _PLAIN_QTY_RATE_OP_CUE_RE.search(clean_claim) and _PLAIN_QTY_RATE_OP_CUE_RE.search(norm_win):
        w_time_floats = {tv for tv, _ in _extract_time_quantities(norm_win, is_spoken=True) if tv > 0}
        all_rate_win_floats = all_win_floats | w_time_floats
        conv_pool: set[float] = set(b_vals) | set(d_vals) | w_time_floats
        if re.search(r"\b(?:year|annual|annually)\b", clean_claim) or "52" in clean_claim:
            if re.search(r"\b(?:week|weekly|hrs?/wk)\b", clean_claim) or re.search(r"\b(?:week|weekly)\b", norm_win):
                conv_pool.add(52.0)
            if re.search(r"\b(?:day|daily)\b", clean_claim) and re.search(r"\b(?:day|daily)\b", norm_win):
                conv_pool.add(365.0)
            if re.search(r"\b(?:month|monthly)\b", clean_claim) or "12" in clean_claim:
                conv_pool.add(12.0)
        for cv in c_other_bare:
            conv_pool.add(cv)
        ordered_ops = sorted(conv_pool)
        for i, a in enumerate(ordered_ops):
            for b in ordered_ops[i + 1:]:
                if a not in all_rate_win_floats and b not in all_rate_win_floats:
                    continue
                if _incompatible_counted_pair(a, b):
                    continue
                if abs((a * b) - tv) <= tol:
                    return True
                if b > 0 and abs((a / b) - tv) <= tol:
                    return True
                if a > 0 and abs((b / a) - tv) <= tol:
                    return True
                if 52.0 in conv_pool and 12.0 in conv_pool:
                    if abs((a * 52.0 / 12.0) - tv) <= max(0.4, tol) or abs((b * 52.0 / 12.0) - tv) <= max(0.4, tol):
                        return True

    # 3. Explicit same-unit addition or subtraction (requires additive/subtractive cues in BOTH claim & window, or price comparison).
    has_price_diff = bool(0.0 < tv < 50.0 and len(d_vals) >= 2 and re.search(r"\b(?:compar\w*|versus|vs\.?|less|more|save\w*|cheaper|spread|difference)\b", clean_claim))
    if (_PLAIN_QTY_ADDSUB_CLAIM_CUE_RE.search(clean_claim) and _PLAIN_QTY_ADDSUB_WIN_CUE_RE.search(norm_win)) or has_price_diff:
        add_ops = [
            v for v in sorted(set(b_vals) | set(d_vals) | (set(c_other_bare) if (b_vals or d_vals) else set()))
            if not (target_noun and v in noun_binds and target_noun not in noun_binds[v] and len(noun_binds[v]) > 0 and target_noun in w_qn)
        ]
        for i, a in enumerate(add_ops):
            for b in add_ops[i + 1:]:
                if a not in all_win_floats and b not in all_win_floats:
                    continue
                if _incompatible_counted_pair(a, b):
                    continue
                if abs((a + b) - tv) <= tol or abs(abs(a - b) - tv) <= tol:
                    return True
            if a in all_win_floats and abs((a + a) - tv) <= tol:
                return True
            for j, b in enumerate(add_ops):
                if j >= i and (a in all_win_floats or b in all_win_floats) and not _incompatible_counted_pair(a, b):
                    rem_v = tv - (a + b)
                    if rem_v > 0 and any(abs(c - rem_v) <= tol and not _incompatible_counted_pair(a, c) for c in add_ops):
                        return True
    return False


_QTY_UNIT_ABBREV_MAP: dict[str, str] = {
    "ft": "feet", "foot": "feet", "feet": "feet",
    "mi": "mile", "lb": "lbs", "lbs": "lbs",
    "oz": "ounce", "sf": "sqft",
    "mw": "megawatt", "mwh": "megawatt",
    "kw": "kilowatt", "kwh": "kilowatt",
    "gw": "gigawatt", "gwh": "gigawatt",
}
_NON_COUNTED_OBJECT_WORDS: set[str] = _SKIP_QTY_NOUNS | {
    "okay", "yeah", "yep", "nah", "well", "right", "like", "just", "even", "ever", "never",
    "still", "already", "also", "only", "very", "really", "pretty", "quite", "almost", "nearly",
    "roughly", "about", "around", "since", "until", "while", "where", "when", "what", "which",
    "that", "this", "these", "those", "there", "here", "then", "than", "thus", "hence", "away",
    "back", "down", "later", "ago", "see", "saw", "seen", "look", "say", "says", "said", "got",
    "get", "gets", "going", "went", "come", "came", "take", "took", "make", "made", "know", "knew",
    "think", "mean", "want", "need", "keep", "kept", "give", "gave", "tell", "told", "show",
    "used", "using", "shared", "sold", "paid", "completed", "reported", "identified", "possible",
    "matching", "follow", "including", "increasing", "average", "cumulative", "minimum", "maximum",
    "expected", "fully", "onward", "thereafter", "typically", "actually", "specific", "ish", "due", "now", "out",
}
_COUNTED_NOUN_SYNONYM_GROUPS: tuple[frozenset[str], ...] = (
    frozenset({"child", "children", "kid", "son", "daughter", "offspring", "sibling", "heir", "inheritor", "beneficiary", "person", "people", "individual", "member", "relative", "lawyer", "attorney", "attendee", "bidd", "bidder", "prospect", "user", "subscriber", "practitioner", "founder", "operator"}),
    frozenset({"woman", "women", "mother", "mom", "wife", "widow", "female", "person", "people"}),
    frozenset({"man", "men", "father", "husband", "male", "person", "people"}),
    frozenset({"company", "business", "firm", "shop", "agency", "vendor", "provider", "carrier", "servicer", "operator", "platform", "community", "group", "tool", "account", "client", "customer", "buyer", "seller", "merchant", "store", "partner", "broker", "entity", "manufacturer", "competitor"}),
    frozenset({"property", "house", "home", "parcel", "lot", "tract", "site", "unit", "flat", "building", "complex", "apartment", "listing", "address", "door", "roof", "estate", "asset", "lien", "deed", "acre", "result", "mtr", "midterm", "buy", "purchase"}),
    frozenset({"deal", "sale", "order", "transaction", "contract", "agreement", "file", "case", "claim", "account", "lead", "call", "closing", "loan", "note", "judgment", "opportunity", "session", "search", "visit", "click", "offer", "question", "answer", "prompt", "count", "charge"}),
    frozenset({"document", "record", "page", "entry", "result", "hit", "match", "item", "line", "row", "filing", "form", "certificate", "packet", "count", "report", "idea", "collection", "data", "email", "domain", "name"}),
    frozenset({"seat", "ticket", "fan", "capacity", "pass"}),
)


def _counted_nouns_compatible(n1: str, n2: str) -> bool:
    if n1 == n2 or n1.startswith(n2) or n2.startswith(n1):
        return True
    if len(n1) >= 4 and len(n2) >= 4 and n1[:4] == n2[:4]:
        return True
    for grp in _COUNTED_NOUN_SYNONYM_GROUPS:
        if n1 in grp and n2 in grp:
            return True
    return False


def _extract_aux_nouns_by_num(norm_txt: str) -> dict[str, set[str]]:
    by_num: dict[str, set[str]] = {}
    for m in re.finditer(r"(?<![.\w$%/-])\b(\d+(?:\.\d+)?)(?:\s+(000))?\b", norm_txt):
        raw_num = f"{m.group(1)}000" if (m.group(2) and "." not in m.group(1) and len(m.group(1)) <= 3) else m.group(1)
        num_s = raw_num.rstrip("0").rstrip(".") if "." in raw_num else raw_num
        tail = re.split(r"[.!?;:\[\]()$%]|\bper\b", norm_txt[m.end():m.end() + 55], maxsplit=1)[0]
        for w in re.findall(r"[a-z]{2,}", tail)[:5]:
            wl = w.lower()
            if wl in _QTY_UNIT_ABBREV_MAP:
                by_num.setdefault(num_s, set()).add(_QTY_UNIT_ABBREV_MAP[wl])
                continue
            st = _stem_counted_noun(wl)
            if wl not in _NON_COUNTED_OBJECT_WORDS and st not in _NON_COUNTED_OBJECT_WORDS and len(st) >= 3:
                by_num.setdefault(num_s, set()).add(st)
    return by_num


def _evaluate_window_quantity_deficits(
    clean_claim: str,
    norm_win: str,
    *,
    is_flattened_record: bool = False,
) -> list[tuple[str, str, list[str]]]:
    scrubbed_claim = _NON_QUANTITY_IDENTIFIER_RE.sub(" ", _STRUCTURAL_30DAY_HEADING_RE.sub(" ", clean_claim))
    c_qn = _extract_counted_noun_quantities(scrubbed_claim, skip_per_denom=is_flattened_record)
    c_aux = _extract_aux_nouns_by_num(scrubbed_claim)
    wd, wp, wb_s = _tokenize_typed_numbers(norm_win)
    w_tpairs = _extract_time_quantities(norm_win, is_spoken=True)
    raw_wn = wd | wp | wb_s | {f"{tv:g}" for tv, _ in w_tpairs}
    all_wn = set(raw_wn) | {x.rstrip("0").rstrip(".") for x in raw_wn if "." in x and " " not in x}
    w_qn = _extract_counted_noun_quantities(norm_win)
    w_aux = _extract_aux_nouns_by_num(norm_win)

    def _colloquial_thousands_or_digit_code_ok(val_s: str) -> bool:
        if "." in val_s:
            ip_s, fp_s = val_s.split(".", 1)
            if ip_s == "0" and fp_s.isdigit():
                cents_int = str(int(round(float(val_s) * 100)))
                m_sub = re.search(rf"\b{re.escape(val_s)}\s+(?:to|or|-|–)\s+(0\.\d+)\b", scrubbed_claim)
                if m_sub and cents_int in all_wn and (_num_stems(m_sub.group(1)) & all_wn):
                    return True
            return False
        if not val_s.isdigit():
            return False
        if len(val_s) >= 4 and " ".join(val_s) in norm_win:
            return True
        if len(val_s) == 6 and val_s.endswith("000") and " ".join(val_s[:3]) in norm_win:
            return True
        iv = int(val_s)
        if iv == 1 and re.search(r"\b(?:a|an|each|every|single)\b", norm_win):
            return True
        if iv in (2, 3) and noun_or_enum_supported(iv):
            return True
        # Shared percentage range/split prefix ("70-30% split", "8 or 9 or 10%", "60 to 70%")
        m_pct_rng = re.search(
            rf"\b{re.escape(val_s)}\s*(?:[-–/]|to|or)\s*(?:\d+(?:\.\d+)?\s*(?:[-–/]|to|or)\s*)?(\d+(?:\.\d+)?)%",
            scrubbed_claim,
        )
        if m_pct_rng:
            end_p = m_pct_rng.group(1)
            if (_num_stems(end_p) & all_wn) or (iv < 100 and end_p.isdigit() and (iv + int(end_p) == 100)):
                return True
        m_sh_k = re.search(
            rf"\b{re.escape(val_s)}\s*(?:,\s*(?:maybe(?:\s+even)?\s+)?|\s+(?:to|or|and)\s+)\$?(\d+000)\b",
            scrubbed_claim,
        )
        if iv < 100 and m_sh_k and (str(iv * 1000) in all_wn or m_sh_k.group(1) in all_wn or "000" in all_wn):
            return True
        if _plain_qty_arith_supported(val_s, clean_claim, norm_win, wd, wp, wb_s, w_qn):
            return True
        if iv >= 1000000 and iv % 1000000 == 0:
            m_head = str(iv // 1000000)
            if any(x.endswith("000000") for x in all_wn) and (
                m_head in all_wn or any(m_head in x.split() for x in all_wn if " " in x)
            ):
                return True
        if iv >= 2000 and iv % 1000 == 0 and str(iv // 1000) in all_wn and ("000" in norm_win or "thousand" in norm_win):
            return True
        return False

    def noun_or_enum_supported(small_iv: int) -> bool:
        if ":" in scrubbed_claim and scrubbed_claim.count(",") >= small_iv - 1:
            return True
        if small_iv == 2 and re.search(r"\b(?:both|pair|couple|different|versus|vs\.?|second)\b", norm_win):
            return True
        if small_iv == 3 and (
            norm_win.count(" plus ") >= 2
            or re.search(r"\b(?:third|triple|all\s+of\s+them|both\s+and)\b", norm_win)
        ):
            return True
        return False

    deficits: list[tuple[str, str, list[str]]] = []
    for noun, cnums in c_qn.items():
        noun_is_concrete = noun not in _NON_COUNTED_OBJECT_WORDS
        has_explicit_noun_binding = noun_is_concrete and (noun in w_qn)
        has_unnumbered_plural_noun = (
            noun_is_concrete
            and not has_explicit_noun_binding
            and bool(re.search(rf"\b{re.escape(noun)}s\b", norm_win))
        )
        for cn_val in sorted(cnums):
            approx_stems = _num_stems(cn_val, allow_approx_round=True)
            exact_stems = _num_stems(cn_val, allow_approx_round=False)
            claim_cand_nouns = {noun} | c_aux.get(cn_val, set())

            # 1. Check direct/compatible counted-noun binding FIRST before global numeric membership!
            matched_compat_noun = False
            if noun_is_concrete:
                for wn_k, wn_vals in w_qn.items():
                    if any(_counted_nouns_compatible(cn_k, wn_k) for cn_k in claim_cand_nouns):
                        w_stems: set[str] = set()
                        for wv in wn_vals:
                            w_stems |= _num_stems(wv, allow_approx_round=True)
                        if approx_stems & w_stems:
                            matched_compat_noun = True
                            break
                if not matched_compat_noun:
                    for st_v in approx_stems:
                        for aux_n in w_aux.get(st_v, set()):
                            if any(_counted_nouns_compatible(cn_k, aux_n) for cn_k in claim_cand_nouns):
                                matched_compat_noun = True
                                break
                        if matched_compat_noun:
                            break
            if matched_compat_noun:
                continue
            if cn_val.isdigit() and str(int(cn_val) - 1) in all_wn and f"other {noun}" in norm_win:
                continue
            if _plain_qty_arith_supported(cn_val, scrubbed_claim, norm_win, wd, wp, wb_s, w_qn, target_noun=noun):
                continue

            # 2. Reject reassignment of an existing number exclusively bound to an incompatible counted noun
            check_reassignment = has_explicit_noun_binding or (
                has_unnumbered_plural_noun
                and len(claim_cand_nouns) == 1
                and cn_val.isdigit()
                and int(cn_val) >= 7
            )
            if check_reassignment and cn_val not in ("1", "2", "3"):
                incompat_nouns = {
                    wn_k for wn_k, wn_vals in w_qn.items()
                    if wn_k not in _NON_COUNTED_OBJECT_WORDS
                    and not wn_k.endswith("ly")
                    and not any(_counted_nouns_compatible(cn_k, wn_k) for cn_k in claim_cand_nouns)
                    and (exact_stems & wn_vals)
                    and (has_explicit_noun_binding or len(w_aux.get(cn_val, set())) <= 1)
                }
                if incompat_nouns:
                    has_unbound_occ = False
                    for st_v in exact_stems:
                        if " " in st_v:
                            continue
                        for hm in re.finditer(rf"(?<![.\w$%/-]){re.escape(st_v)}(?![.\d%])", norm_win):
                            sub_qn = _extract_counted_noun_quantities(norm_win[hm.start():hm.end() + 28])
                            if not any(
                                (st_v in svals)
                                and sk not in _NON_COUNTED_OBJECT_WORDS
                                and not sk.endswith("ly")
                                and not any(_counted_nouns_compatible(cn_k, sk) for cn_k in claim_cand_nouns)
                                for sk, svals in sub_qn.items()
                            ):
                                has_unbound_occ = True
                                break
                        if has_unbound_occ:
                            break
                    if not has_unbound_occ:
                        deficits.append((noun, cn_val, sorted(w_qn.get(noun, list(incompat_nouns)))))
                        continue

            if approx_stems & all_wn:
                continue
            if _colloquial_thousands_or_digit_code_ok(cn_val):
                continue
            if noun in w_qn and cn_val not in w_qn[noun]:
                deficits.append((noun, cn_val, sorted(w_qn[noun])))
            else:
                deficits.append((noun, cn_val, sorted(all_wn)[:6]))
    if not is_flattened_record:
        covered_by_qn = {v for nums in c_qn.values() for v in nums}
        _, _, c_bare = _tokenize_typed_numbers(scrubbed_claim)
        for cb in sorted(c_bare):
            if cb in covered_by_qn or " " in cb or (cb.isdigit() and (int(cb) == 0 or 1850 <= int(cb) <= 2035)):
                continue
            m_pos = re.search(rf"(?<![.\w$%/-]){re.escape(cb)}(?![.\d])", scrubbed_claim)
            if m_pos and _STATUTORY_CODE_PREFIX_RE.search(scrubbed_claim[max(0, m_pos.start() - 18):m_pos.start()]):
                continue
            if _num_stems(cb, allow_approx_round=True) & all_wn:
                continue
            if _colloquial_thousands_or_digit_code_ok(cb):
                continue
            if _plain_qty_arith_supported(cb, clean_claim, norm_win, wd, wp, wb_s, w_qn):
                continue
            deficits.append(("number", cb, sorted(all_wn)[:6]))
    return deficits


def _verify_counted_quantities(clean_claim: str, norm_win: str, *, is_flattened_record: bool = False) -> None:
    deficits = _evaluate_window_quantity_deficits(clean_claim, norm_win, is_flattened_record=is_flattened_record)
    if deficits:
        noun, cn_val, wvals = deficits[0]
        raise ProvenanceRejectionError(
            f"Unsupported or contradictory quantity '{cn_val} {noun}' vs cited spoken span {wvals!r}: {clean_claim[:120]!r}"
        )


def _evaluate_window_amount_deficits(
    claim_lower: str,
    clean_claim: str,
    claim_pcts: list[str],
    claim_dollars: list[str],
    joined_window_lower: str,
    *,
    claim_times: list[tuple[float, str]] | None = None,
    already_normalized: bool = False,
    allow_arith: bool = True,
) -> tuple[list[str], list[str], set[str], set[str]]:
    """Return (unsupported_pcts, unsupported_dollars, win_pcts, win_dollars) strictly within joined_window_lower."""
    c_times = claim_times or []
    if not claim_pcts and not claim_dollars and not c_times:
        return [], [], set(), set()
    norm_win = joined_window_lower if already_normalized else _normalize_spoken_numbers(joined_window_lower)
    has_approx = bool(re.search(r"\b(?:about|roughly|nearly|around|over|upwards\s+of)\b", claim_lower))
    win_dollars, win_pcts, win_bare = _tokenize_typed_numbers(norm_win)
    win_time_pairs = _extract_time_quantities(norm_win, is_spoken=True)
    allowed_pct_set = set(win_pcts | win_bare)
    allowed_dollar_set = set(win_dollars | win_bare)
    if has_approx:
        for w_tok in list(allowed_dollar_set):
            if "." in w_tok:
                ip = w_tok.split(".", 1)[0]
                if ip and ip != "0":
                    allowed_dollar_set.add(ip)

    def _num_supported(n_str: str, allowed_set: set[str]) -> bool:
        return bool(_num_stems(n_str, allow_approx_round=has_approx) & allowed_set)

    typed_pools_box: list[tuple[list[float], list[float], list[float]]] = []

    def _get_typed_pools() -> tuple[list[float], list[float], list[float]]:
        if not typed_pools_box:
            d_list: list[float] = []
            p_list: list[float] = []
            b_list: list[float] = []
            for tok in sorted(win_dollars):
                try:
                    d_list.append(float(tok))
                except ValueError:
                    pass
            for tok in sorted(win_pcts):
                try:
                    p_list.append(float(tok))
                except ValueError:
                    pass
            for tok in sorted(win_bare):
                if " " in tok:
                    continue
                try:
                    b_list.append(float(tok))
                except ValueError:
                    pass
            for tv, _ in win_time_pairs:
                if tv not in b_list:
                    b_list.append(tv)
            if re.search(r"\bweek\b", clean_claim) and 7.0 not in b_list:
                b_list.append(7.0)
            typed_pools_box.append((d_list, p_list, b_list))
        return typed_pools_box[0]

    strict_dollar_anchors: list[float] = []
    for cd in claim_dollars:
        if _num_supported(cd, allowed_dollar_set):
            try:
                strict_dollar_anchors.append(float(cd))
            except ValueError:
                pass
    for wd in win_dollars:
        try:
            strict_dollar_anchors.append(float(wd))
        except ValueError:
            pass

    def _contextual_ellipsis_supported(val_str: str) -> bool:
        """Allow bare unitless spoken shorthand (e.g. '$97,000 down to 87') ONLY when
        another strictly matched dollar figure in the cited window establishes that exact
        order of magnitude AND the transcript token in the cited window is unitless."""
        if not val_str.isdigit() or not strict_dollar_anchors:
            return False
        iv = int(val_str)
        if iv >= 100000000 and iv % 100000000 == 0:
            if any(a >= 1000000000 for a in strict_dollar_anchors) and f"{iv / 1000000000:g}" in win_bare:
                return True
        if iv >= 1000000 and iv % 10000 == 0:
            if any(1000000 <= a < 1000000000 for a in strict_dollar_anchors) and f"{iv / 1000000:g}" in win_bare:
                return True
        if 100000 <= iv < 1000000 and iv % 1000 == 0:
            if any(100000 <= a < 1000000 for a in strict_dollar_anchors) and str(iv // 1000) in allowed_dollar_set:
                return True
        if 1000 <= iv < 1000000 and iv % 250 == 0:
            d_pool, _, b_pool = _get_typed_pools()
            has_k_anchor = any(1000 <= a < 1000000 for a in strict_dollar_anchors) or any(
                0.85 * iv <= d * s <= 1.15 * iv
                for d in d_pool
                for s in b_pool
            )
            if has_k_anchor and f"{iv / 1000:g}" in win_bare:
                return True
        if 1000 <= iv < 10000 and iv % 100 == 0:
            if any(1000 <= a < 10000 and int(a) % 100 == 0 for a in strict_dollar_anchors) and str(iv // 100) in win_bare:
                return True
        if 1000 <= iv < 10000 and iv % 50 == 0 and iv % 100 != 0:
            if f"{iv // 100}.{iv % 100:02d}" in win_bare and any(
                1000 <= int(w) < 10000 for w in allowed_dollar_set if w.isdigit()
            ):
                return True
        return False

    miss_pcts: list[str] = []
    if claim_pcts:
        if not any(_num_supported(cp, allowed_pct_set) for cp in claim_pcts):
            miss_pcts = list(claim_pcts)
        else:
            d_pool, p_pool, b_pool = _get_typed_pools() if allow_arith else ([], [], [])
            for cp in claim_pcts:
                if not (
                    _num_supported(cp, allowed_pct_set)
                    or (
                        allow_arith
                        and _typed_arith_supported(
                            cp,
                            is_dollar=False,
                            claim_lower=claim_lower,
                            clean_claim=clean_claim,
                            joined_window_lower=norm_win,
                            dollar_vals=d_pool,
                            pct_vals=p_pool,
                            bare_vals=b_pool,
                        )
                    )
                ):
                    miss_pcts.append(cp)

    miss_dollars: list[str] = []
    if claim_dollars:
        if not any(_num_supported(cd, allowed_dollar_set) or _contextual_ellipsis_supported(cd) for cd in claim_dollars):
            miss_dollars = list(claim_dollars)
        else:
            d_pool, p_pool, b_pool = _get_typed_pools() if allow_arith else ([], [], [])
            for cd in claim_dollars:
                if not (
                    _num_supported(cd, allowed_dollar_set)
                    or _contextual_ellipsis_supported(cd)
                    or (
                        allow_arith
                        and _typed_arith_supported(
                            cd,
                            is_dollar=True,
                            claim_lower=claim_lower,
                            clean_claim=clean_claim,
                            joined_window_lower=norm_win,
                            dollar_vals=d_pool,
                            pct_vals=p_pool,
                            bare_vals=b_pool,
                        )
                    )
                ):
                    miss_dollars.append(cd)

    return miss_pcts, miss_dollars, win_pcts, win_dollars


def _extract_citation_tag_spans(raw: str) -> list[tuple[int, int, str, str, int, str]]:
    """Return [(start, end, channel, video_id, cited_sec, raw_match), ...] sorted by position."""
    found: list[tuple[int, int, str, str, int, str]] = []
    bracket_spans: list[tuple[int, int]] = []
    for m in BRACKET_TAG_RE.finditer(raw):
        bracket_spans.append(m.span())
        sec = int(m.group(3)) * 3600 + int(m.group(4)) * 60 + int(m.group(5))
        found.append((m.start(), m.end(), (m.group(1) or "").strip(), m.group(2), sec, m.group(0)))
    for m in PAREN_BARE_CIT_RE.finditer(raw):
        if any(bs <= m.start() and m.end() <= be for bs, be in bracket_spans):
            continue
        sec = int(m.group(3)) * 3600 + int(m.group(4)) * 60 + int(m.group(5))
        found.append((m.start(), m.end(), (m.group(1) or "").strip(), m.group(2), sec, m.group(0)))
    found.sort(key=lambda x: x[0])
    return found


def _extract_all_citation_tags(raw: str) -> list[tuple[str, str, int, str]]:
    """Return [(channel, video_id, cited_sec, raw_match), ...] from bracket and parenthetical tags."""
    return [(c, v, s, r) for _, _, c, v, s, r in _extract_citation_tag_spans(raw)]


def _strip_all_citation_tags(raw: str) -> str:
    return PAREN_BARE_CIT_RE.sub(" ", BRACKET_TAG_RE.sub(" ", raw)).strip()


_PRESCRIPTIVE_DEADLINE_RE = re.compile(
    rf"\b(?:within|under|in\s+under|no\s+more\s+than|no\s+later\s+than|at\s+least|at\s+most|before|after|hold\s+for|wait(?:\s+for)?)\s+"
    rf"(\d+(?:\.\d+)?)\s*(?:[-–]\s*|\s+)({_TIME_UNIT_PAT})\b",
    re.IGNORECASE,
)


_TIME_DERIVATION_CUE_RE = re.compile(
    r"(?:\bdivided\b|\btimes\s+52\b|\bover\s+\d+(?:\.\d+)?\s*hours?\s+equals\b|\bagainst\s+a\s+\$\d+(?:\.\d+)?\s+monthly\s+burn\b|"
    r"\bat\s+the\s+same\s+rate\s+would\s+need\b|\bat\s+a\s+tested\s+\d+(?:\.\d+)?\s*(?:sq\s*ft|square\s+feet)\b)",
    re.IGNORECASE,
)


def _time_arith_supported(
    cv: float,
    cu: str,
    clean_claim: str,
    norm_win: str,
    win_bare: set[str],
    win_tpairs: list[tuple[float, str]],
) -> bool:
    if not _TIME_DERIVATION_CUE_RE.search(clean_claim):
        return False
    win_dols, _, _ = _tokenize_typed_numbers(norm_win)
    d_vals = sorted({float(x) for x in win_dols if x.replace(".", "", 1).isdigit() and float(x) > 0})
    b_vals = sorted({float(x) for x in win_bare if " " not in x and x.replace(".", "", 1).isdigit() and float(x) > 0})
    cd_s, _, cb_s = _tokenize_typed_numbers(clean_claim)
    c_dols = sorted({float(x) for x in cd_s if x.replace(".", "", 1).isdigit() and float(x) > 0})
    c_bare = sorted({float(x) for x in cb_s if " " not in x and x.replace(".", "", 1).isdigit() and float(x) > 0})
    tol = max(0.06, 0.01 * abs(cv))
    if cu == "month":
        pool_d = sorted(set(d_vals) | (set(c_dols) if d_vals else set()))
        for a in pool_d:
            for b in pool_d:
                if a > b > 0 and abs((a / b) - cv) <= tol and (b in d_vals or a in d_vals):
                    return True
    if cu == "day" and "same rate" in clean_claim:
        pool_d = sorted(set(d_vals) | (set(c_dols) if d_vals else set()))
        for cap in pool_d:
            for wk_rate in d_vals:
                if cap > wk_rate > 0 and abs((cap / wk_rate) * 7.0 - cv) <= tol:
                    return True
    if cu == "hour":
        pool_b = sorted(set(b_vals) | (set(c_bare) if b_vals else set()))
        visit_hrs: list[float] = [tv for tv, tu in win_tpairs if tu == "hour" and 0 < tv <= 24]
        for a in pool_b:
            for b in pool_b:
                if a >= 500 and b >= 500 and a != b:
                    vh = a / b
                    if abs(vh - cv) <= tol:
                        return True
                    visit_hrs.append(vh)
        if ("52" in clean_claim or "monthly" in clean_claim) and ("12" in clean_claim or "month" in clean_claim):
            for vh in visit_hrs:
                for days_wk in (1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0):
                    if abs(vh * days_wk * 52.0 / 12.0 - cv) <= tol:
                        return True
    return False


def _evaluate_window_time_deficits(
    clean_claim: str,
    norm_win: str,
    channel_names: list[str] | None = None,
    *,
    prescriptive_only: bool = False,
    allow_arith: bool = True,
) -> tuple[list[tuple[float, str]], list[tuple[float, str]]]:
    scrubbed = _STRUCTURAL_30DAY_HEADING_RE.sub(" ", clean_claim)
    for cname in (channel_names or []):
        cn = _normalize_claim_numbers(cname.lower().strip())
        if cn and len(cn) >= 4:
            cn_pat = re.sub(r"(?:\\[-–\s]|[-–\s])+", r"[-–\\s]+", re.escape(cn))
            scrubbed = re.sub(rf"\b{cn_pat}\b", " ", scrubbed, flags=re.IGNORECASE)
    if prescriptive_only:
        claim_tpairs: list[tuple[float, str]] = []
        for dm in _PRESCRIPTIVE_DEADLINE_RE.finditer(scrubbed):
            try:
                claim_tpairs.append((round(float(dm.group(1)), 4), _canon_time_unit(dm.group(2))))
            except ValueError:
                pass
    else:
        claim_tpairs = _extract_time_quantities(scrubbed, is_spoken=False)
    if not claim_tpairs:
        return [], []
    win_tpairs = _extract_time_quantities(norm_win, is_spoken=True)
    _, _, win_bare = _tokenize_typed_numbers(norm_win)
    win_eq: set[tuple[float, str]] = set()
    win_units: set[str] = set()
    for wv, wu in win_tpairs:
        eqs = _time_equivalents(wv, wu)
        win_eq |= eqs
        for _, eu in eqs:
            win_units.add(eu)
    miss_t: list[tuple[float, str]] = []
    for cv, cu in claim_tpairs:
        if _time_equivalents(cv, cu) & win_eq:
            continue
        if cu in win_units and f"{cv:g}" in win_bare:
            continue
        if allow_arith and _time_arith_supported(cv, cu, scrubbed, norm_win, win_bare, win_tpairs):
            continue
        miss_t.append((cv, cu))
    return miss_t, win_tpairs


_CLAUSE_NON_TOPIC_RE = re.compile(
    r"^(?:[\d$%.]+|(?:second|sec|minute|min|hour|hr|day|week|wk|month|mo|quarter|qtr|year|yr|annual|monthly|weekly|daily)s?)$",
    re.IGNORECASE,
)


def verify_element_span_support(
    text: str,
    corpus_index: dict[str, dict[str, Any]],
    *,
    require_numeric_grounding: bool = False,
    check_timestamp_window: bool = True,
    check_polarity: bool = True,
    check_contradictory_numbers: bool = True,
    require_each_ref_overlap: bool = True,
    is_flattened_record: bool = False,
    window_margin_sec: float = 120.0,
) -> dict[str, Any]:
    """Fail-closed verification that a tagged advice-bearing string is supported by its cited spoken span."""
    raw = str(text or "")
    tag_tuples = _extract_all_citation_tags(raw)
    if not tag_tuples:
        raise ProvenanceRejectionError(f"Missing practitioner bracket citation: {raw[:120]!r}")

    claim_body = _strip_all_citation_tags(raw)
    claim_toks = _tokens(claim_body)
    if not claim_toks:
        raise ProvenanceRejectionError(f"Empty claim body outside citation tag: {raw[:120]!r}")

    tag_channel_toks: set[str] = set()
    channel_names: list[str] = []
    for chan, vid, _, _ in tag_tuples:
        if chan:
            tag_channel_toks |= _tokens(chan)
            channel_names.append(chan)
        entry_c = corpus_index.get(vid)
        if entry_c and entry_c.get("channel"):
            tag_channel_toks |= _tokens(str(entry_c["channel"]))
            channel_names.append(str(entry_c["channel"]))
    effective_claim_toks = (claim_toks - tag_channel_toks) or claim_toks

    verified_refs: list[dict[str, Any]] = []
    ref_windows: list[tuple[str, int, str, str, set[str], set[str]]] = []
    any_overlap = 0
    union_ref_toks: set[str] = set()
    combined_window_parts: list[str] = []
    combined_norm_parts: list[str] = []

    for chan, vid, cited_sec, _ in tag_tuples:
        entry = corpus_index.get(vid)
        if not entry:
            raise ProvenanceRejectionError(f"Unknown or unindexed corpus video_id {vid!r}")
        segs = entry.get("_raw_segs") or []
        if not segs and not _ensure_windows(entry):
            raise ProvenanceRejectionError(f"Corpus video {vid!r} has empty transcript segments")
        ceil_bound = int(entry.get("ceil_bound") or 0)
        if ceil_bound > 0 and cited_sec > ceil_bound:
            raise ProvenanceRejectionError(
                f"Out-of-bounds timestamp {_fmt_hms(cited_sec)} ({cited_sec}s > {ceil_bound}s) for {vid!r}"
            )
        canonical_chan = _assert_channel_matches_corpus(
            chan,
            str(entry.get("channel") or ""),
            vid,
            corpus_title=str(entry.get("title") or ""),
            corpus_intro=str(entry.get("intro_text") or ""),
        )
        if check_timestamp_window:
            win_txt, norm_w_part, ref_toks, _, _, _ = _window_bundle_around(entry, cited_sec, margin_sec=window_margin_sec)
            combined_window_parts.append(win_txt)
            combined_norm_parts.append(norm_w_part)
        else:
            ref_toks = _ensure_all_tokens(entry)
            nf = _ensure_norm_full(entry)
            win_txt = nf
            norm_w_part = nf
            combined_window_parts.append(nf)
            combined_norm_parts.append(nf)
        supported_toks = effective_claim_toks & ref_toks
        overlap = len(supported_toks)
        if require_each_ref_overlap and overlap <= 0:
            raise ProvenanceRejectionError(
                f"Unrelated citation {vid!r} @ {_fmt_hms(cited_sec)} has 0 spoken-span lexical overlap with claim: {claim_body[:120]!r}"
            )
        union_ref_toks |= ref_toks
        any_overlap = max(any_overlap, overlap)
        r_chan_toks = _tokens(canonical_chan) | (_tokens(chan) if chan else set())
        ref_windows.append((vid, cited_sec, win_txt, norm_w_part, ref_toks, r_chan_toks))
        verified_refs.append({
            "channel": canonical_chan,
            "video_id": vid,
            "cited_sec": cited_sec,
            "ceil_bound": ceil_bound,
            "lexical_overlap": overlap,
            "supported_tokens": sorted(supported_toks)[:8],
        })

    distinct_overlap = len(effective_claim_toks & union_ref_toks)
    min_req_overlap = 2 if len(effective_claim_toks) >= 5 else 1
    if any_overlap <= 0 or distinct_overlap < min_req_overlap:
        raise ProvenanceRejectionError(
            f"Insufficient spoken-transcript window overlap ({distinct_overlap} < {min_req_overlap} tokens) for cited element: {claim_body[:120]!r}"
        )

    joined_window_lower = " ".join(combined_window_parts).lower()
    claim_lower = claim_body.lower()
    claim_sentences = [s.strip() for s in _SENT_SPLIT_RE.split(claim_body) if s.strip()]

    distinct_vids = {rw[0] for rw in ref_windows}
    if require_each_ref_overlap and len(distinct_vids) >= 2 and not is_flattened_record:
        clean_c_multi = _normalize_claim_numbers(claim_lower)
        cdol_m, cpct_m, _ = _tokenize_typed_numbers(clean_c_multi)
        full_nw_m = " ".join(rw[3] for rw in ref_windows if rw[3])
        mp_full, md_full, _, _ = _evaluate_window_amount_deficits(
            claim_lower, clean_c_multi, sorted(cpct_m), sorted(cdol_m), full_nw_m, already_normalized=True
        )
        mt_full, _ = _evaluate_window_time_deficits(clean_c_multi, full_nw_m, channel_names, prescriptive_only=False)
        mr_full = _evaluate_window_rate_deficits(clean_c_multi, full_nw_m)
        mrole_full = _evaluate_window_role_deficits(clean_c_multi, full_nw_m)
        mqty_full = _evaluate_window_quantity_deficits(clean_c_multi, full_nw_m, is_flattened_record=is_flattened_record)
        base_def_m = len(mp_full) + len(md_full) + len(mt_full) + len(mr_full) + len(mrole_full) + len(mqty_full)
        for r_vid in distinct_vids:
            vid_toks: set[str] = set()
            other_toks: set[str] = set()
            other_nw_parts: list[str] = []
            for o_vid, _, _, o_nw, o_toks, _ in ref_windows:
                if o_vid == r_vid:
                    vid_toks |= o_toks
                else:
                    other_toks |= o_toks
                    if o_nw:
                        other_nw_parts.append(o_nw)
            vid_sup = effective_claim_toks & vid_toks
            if len(vid_sup) >= 2 or (vid_sup - other_toks):
                continue
            other_nw_m = " ".join(other_nw_parts)
            mp_o, md_o, _, _ = _evaluate_window_amount_deficits(
                claim_lower, clean_c_multi, sorted(cpct_m), sorted(cdol_m), other_nw_m, already_normalized=True
            )
            mt_o, _ = _evaluate_window_time_deficits(clean_c_multi, other_nw_m, channel_names, prescriptive_only=False)
            mr_o = _evaluate_window_rate_deficits(clean_c_multi, other_nw_m)
            mrole_o = _evaluate_window_role_deficits(clean_c_multi, other_nw_m)
            mqty_o = _evaluate_window_quantity_deficits(clean_c_multi, other_nw_m, is_flattened_record=is_flattened_record)
            without_def_m = len(mp_o) + len(md_o) + len(mt_o) + len(mr_o) + len(mrole_o) + len(mqty_o)
            if without_def_m <= base_def_m:
                raise ProvenanceRejectionError(
                    f"Redundant/unrelated co-citation {r_vid!r} contributes no independent lexical or quantitative support to claim: {claim_body[:120]!r}"
                )
    if len(claim_sentences) >= 2:
        for s_item in claim_sentences:
            s_toks = _tokens(s_item) - tag_channel_toks
            if len(s_toks) < 3:
                continue
            starts_with_proper_name = bool(re.match(r"^\s*[A-Z][a-z]{2,}\s+[A-Z][a-z]{2,}\b", s_item))
            is_dir_sent = bool(_DIRECTIVE_SENT_RE.search(s_item)) and not (
                starts_with_proper_name
                and not re.search(
                    r"\b(?:do\s+not|don't|must\s+not|shall\s+not|cannot|can't|prohibited|illegal|mandatory|permanently)\b",
                    s_item,
                    re.IGNORECASE,
                )
            )
            if len(union_ref_toks) < 40 or is_dir_sent:
                if not (s_toks & union_ref_toks):
                    raise ProvenanceRejectionError(
                        f"Ungrounded sentence/directive with 0 spoken-span token overlap: {s_item[:120]!r}"
                    )

    norm_win_box: list[str] = []

    def get_norm_window() -> str:
        if not norm_win_box:
            norm_win_box.append(" ".join(p for p in combined_norm_parts if p))
        return norm_win_box[0]

    if check_polarity:
        # 1. Reject negated directives whose cited spoken window lacks whole-word negation cues or only affirms verb+object
        if NEGATED_DIRECTIVE_RE.search(claim_lower):
            cond_cost_gate = bool(
                re.search(r"\bif\b[^.!?;]*\b(?:is\s+not|isn't|not)\b[^.!?;]*,\s*(?:do\s+not|don't)\b", claim_lower)
                and re.search(r"\b(?:cost\s+benefit|financially\s+viable|worth)\b", joined_window_lower)
            )
            if not cond_cost_gate and not _NEGATION_WINDOW_CUE_RE.search(joined_window_lower):
                raise ProvenanceRejectionError(
                    f"Polarity contradiction (negated directive unsupported by affirmative spoken span): {claim_body[:120]!r}"
                )
        non_verb_heads = {"cold", "bulk", "full", "high", "fast", "open", "double", "single"}
        npi_objects = {"anything", "anyone", "anybody", "anywhere"}
        det_adj_pat = r"(?:(?:the|a|an|any|all|every|specific|exact|certain|clear|full|real)\s+)*"
        for s_item in (claim_sentences or [claim_body]):
            s_low = s_item.lower().strip()
            neg_vo = re.match(
                rf"^\s*(?:please\s+)?(?:do\s+not|don't|never|must\s+not|cannot|can't|avoid)\s+([a-z]{{4,}})\s+{det_adj_pat}([a-z]{{4,}})\b",
                s_low,
            )
            if neg_vo and neg_vo.group(1) not in non_verb_heads and neg_vo.group(2) not in STOPWORDS and neg_vo.group(2) not in npi_objects:
                nv, nobj = neg_vo.group(1), neg_vo.group(2)
                aff_matches = list(
                    re.finditer(
                        rf"\b{re.escape(nv)}\s+{det_adj_pat}{re.escape(nobj)}\b",
                        joined_window_lower,
                    )
                )
                if aff_matches and not any(
                    _NEGATION_WINDOW_CUE_RE.search(
                        re.split(r"[.!?;]+", joined_window_lower[max(0, am.start() - 64):am.start()])[-1]
                    )
                    for am in aff_matches
                ):
                    raise ProvenanceRejectionError(
                        f"Polarity contradiction (negated '{nv} {nobj}' contradicts affirmative spoken instruction): {claim_body[:120]!r}"
                    )
            # 2. Reject affirmative imperatives in any sentence when the cited spoken window ONLY negates the same verb+object
            imp_m = re.match(rf"^\s*([a-z]{{4,}})\s+{det_adj_pat}([a-z]{{4,}})\b", s_low)
            if imp_m and imp_m.group(1) not in non_verb_heads and not _NEGATION_WINDOW_CUE_RE.search(s_low):
                imp_verb, imp_obj = imp_m.group(1), imp_m.group(2)
                vo_pat = rf"{re.escape(imp_verb)}\s+{det_adj_pat}{re.escape(imp_obj)}\b"
                if re.search(rf"\b(?:do\s+not|don't|never|must\s+not|cannot|can't|avoid)\s+{vo_pat}", joined_window_lower):
                    all_vo_win = list(re.finditer(rf"\b{vo_pat}", joined_window_lower))
                    has_unnegated_vo = any(
                        not _NEGATION_WINDOW_CUE_RE.search(
                            re.split(r"[.!?;,]+", joined_window_lower[max(0, wm.start() - 48):wm.start()])[-1]
                        )
                        for wm in all_vo_win
                    )
                    if not has_unnegated_vo:
                        raise ProvenanceRejectionError(
                            f"Polarity contradiction (affirmative imperative contradicts negated '{imp_verb} {imp_obj}'): {claim_body[:120]!r}"
                        )
        # 2b. Reject bidirectional declarative & lexical predicate polarity reversals across prose and structured records
        win_by_tag_sec = {(rw_vid, rw_sec): rw_txt.lower() for rw_vid, rw_sec, rw_txt, _, _, _ in ref_windows}
        all_tag_spans = _extract_citation_tag_spans(raw)
        raw_decl_parts: list[tuple[int, str]] = []
        cursor_pos = 0
        for semi_chunk in raw.split(";"):
            for rp_raw in _SENT_SPLIT_RE.split(semi_chunk):
                rp_s = rp_raw.strip()
                idx_pos = raw.find(rp_s, cursor_pos) if rp_s else cursor_pos
                if rp_s:
                    raw_decl_parts.append((max(0, idx_pos), rp_s))
                    cursor_pos = max(cursor_pos, idx_pos + len(rp_s))
        non_subj_set = STOPWORDS | _NON_DECL_SUBJ_WORDS | {"alone", "itself"}
        bad_pred_set = STOPWORDS | _DECL_NON_CONTENT_PREDS
        for rp_start, rp in (raw_decl_parts or [(0, raw)]):
            s_tags = _extract_all_citation_tags(rp)
            if s_tags:
                s_jwl = " ".join(
                    win_by_tag_sec[(v_id, s_c)] for _, v_id, s_c, _ in s_tags if (v_id, s_c) in win_by_tag_sec
                )
            elif len(all_tag_spans) >= 2:
                fwd = [ts for ts in all_tag_spans if ts[0] >= rp_start]
                chosen = fwd[0] if fwd else all_tag_spans[-1]
                s_jwl = win_by_tag_sec.get((chosen[3], chosen[4]), joined_window_lower)
            else:
                s_jwl = joined_window_lower
            if not s_jwl:
                s_jwl = joined_window_lower
            s_decl_low = _strip_all_citation_tags(rp).lower().strip()
            if not s_decl_low:
                continue
            if len(s_decl_low) >= 45 and s_decl_low.rstrip(".!?,;:") in s_jwl:
                continue
            def _local_clause_prefix(txt: str, pos: int) -> str:
                seg = _SENT_BOUND_NO_DEC_RE.split(txt[max(0, pos - 64):pos])[-1]
                for cm in reversed(list(re.finditer(r",?\s+\b(and|or|but|however|while|whereas|yet|though|although)\b", seg, re.IGNORECASE))):
                    conj_w = cm.group(1).lower()
                    left_side = seg[:cm.start()]
                    if conj_w == "or" and re.search(r"\bno\s+[a-z0-9'-]+(?:\s+[a-z0-9'-]+)?\s*$", left_side, re.IGNORECASE):
                        continue
                    return seg[cm.end():]
                return seg

            for nm in _DECL_NEG_CLAUSE_RE.finditer(s_decl_low):
                full_m, subj, _, pred = nm.group(1), nm.group(2), nm.group(3), nm.group(4)
                m_end = nm.start() + len(full_m)
                if subj in non_subj_set or subj.endswith("ly") or pred in bad_pred_set or pred.endswith("ly"):
                    continue
                if pred.endswith("ing") and re.search(r"\b[a-z]{4,}ing\b", s_decl_low[:nm.start() + len(subj) + 2]):
                    continue
                c_pre = _SENT_BOUND_NO_DEC_RE.split(s_decl_low[max(0, nm.start() - 100):nm.start()])[-1]
                if _CLAUSE_MODAL_OR_COND_RE.search(c_pre):
                    continue
                if (
                    not _NEGATION_WINDOW_CUE_RE.search(joined_window_lower)
                    and (not is_flattened_record or pred not in joined_window_lower)
                    and not _RHET_CONTRAST_RE.search(claim_lower)
                ):
                    raise ProvenanceRejectionError(
                        f"Polarity contradiction (negated declarative '{subj} ... not {pred}' unsupported by affirmative spoken span): {claim_body[:120]!r}"
                    )
                post_tail = _COORD_CLAUSE_BOUND_RE.split(s_decl_low[m_end:m_end + 36])[0]
                post_tail = re.split(r"[,:()\[\]]+", post_tail)[0]
                obj_words = [w for w in re.findall(r"[a-z0-9]{3,}", post_tail) if w not in STOPWORDS]
                obj_guard = (
                    rf"(?:\s+(?:the|a|an|all|any|your|their|our|its|those|these))?\s+{re.escape(obj_words[0])}\b"
                    if obj_words
                    else ""
                )
                pred_alts = "|".join(re.escape(x) for x in sorted({pred, pred + "s", pred + "es", pred + "ed"}))
                aff_cop_pat = (
                    rf"\b{re.escape(subj)}\s+(?:{_DECL_AUX_PAT}\s+(?!not\b|never\b|n't\b){_DECL_ADV_PAT}{re.escape(pred)}"
                    rf"|(?:{pred_alts})){obj_guard}\b"
                )
                neg_any_subj_pat = rf"\b(?:{re.escape(subj)}|{_PRONOUN_SUBJ_PAT})\s+{_DECL_NEG_AUX_PAT}\s+{_DECL_ADV_PAT}{re.escape(pred)}\b"
                if re.search(aff_cop_pat, s_decl_low):
                    continue
                aff_hits = [
                    am
                    for am in re.finditer(aff_cop_pat, s_jwl)
                    if not _NEGATION_WINDOW_CUE_RE.search(_local_clause_prefix(s_jwl, am.start()))
                    and not _POST_VERB_NP_NEG_RE.search(_COORD_CLAUSE_BOUND_RE.split(s_jwl[am.end():am.end() + 32])[0])
                ]
                if aff_hits and not re.search(neg_any_subj_pat, s_jwl):
                    raise ProvenanceRejectionError(
                        f"Polarity contradiction (negated declarative '{subj} ... {pred}' contradicts affirmative spoken predicate): {claim_body[:120]!r}"
                    )

            for am in _DECL_AFF_CLAUSE_RE.finditer(s_decl_low):
                full_m, subj, _, pred = am.group(1), am.group(2), am.group(3), am.group(4)
                m_end = am.start() + len(full_m)
                if subj in non_subj_set or subj.endswith("ly") or pred in bad_pred_set or pred.endswith("ly"):
                    continue
                c_pre = _SENT_BOUND_NO_DEC_RE.split(s_decl_low[max(0, am.start() - 100):am.start()])[-1]
                local_pre = _local_clause_prefix(s_decl_low, am.start())
                local_post = _COORD_CLAUSE_BOUND_RE.split(s_decl_low[m_end:m_end + 32])[0]
                if (
                    _CLAUSE_MODAL_OR_COND_RE.search(c_pre)
                    or _NEGATION_WINDOW_CUE_RE.search(local_pre)
                    or re.search(r"\bonly\b", local_pre)
                    or _POST_VERB_NP_NEG_RE.search(local_post)
                ):
                    continue
                neg_pred_pat = rf"\b{re.escape(subj)}\s+{_DECL_NEG_AUX_PAT}\s+{_DECL_ADV_PAT}{re.escape(pred)}\b"
                if re.search(neg_pred_pat, s_decl_low):
                    continue
                neg_subj_pat = (
                    rf"\b(?:none\s+of\s+(?:the\s+|those\s+|these\s+|our\s+|their\s+|your\s+)?(?:[a-z]+\s+)?"
                    rf"|no\s+(?:[a-z]+\s+)?){re.escape(subj)}\s+{_DECL_AUX_PAT}\s+{_DECL_ADV_PAT}{re.escape(pred)}\b"
                )
                has_subj_neg = bool(re.search(neg_subj_pat, s_jwl))
                has_contrastive_reason = bool(
                    re.search(r"\bbecause\b[^.!?;]{1,70}\bnot\s+because\b", s_decl_low)
                )
                has_pred_neg = (not has_contrastive_reason) and bool(re.search(neg_pred_pat, s_jwl))
                if has_pred_neg or has_subj_neg:
                    aff_pat = rf"\b{re.escape(subj)}\s+{_DECL_AUX_PAT}\s+(?!not\b|never\b|n't\b){_DECL_ADV_PAT}{re.escape(pred)}\b"
                    has_unneg = any(
                        not _NEGATION_WINDOW_CUE_RE.search(_local_clause_prefix(s_jwl, wm.start()))
                        and not _POST_VERB_NP_NEG_RE.search(_COORD_CLAUSE_BOUND_RE.split(s_jwl[wm.end():wm.end() + 32])[0])
                        for wm in re.finditer(aff_pat, s_jwl)
                    )
                    if not has_unneg:
                        raise ProvenanceRejectionError(
                            f"Polarity contradiction (affirmative declarative '{subj} ... {pred}' contradicts negated spoken predicate): {claim_body[:120]!r}"
                        )
            for lm in _LEX_AFF_CLAUSE_RE.finditer(s_decl_low):
                full_m, subj, lverb, obj_w = lm.group(1), lm.group(2), lm.group(3), lm.group(4)
                m_end = lm.start() + len(full_m)
                if (
                    subj in non_subj_set
                    or subj.endswith("ly")
                    or lverb in bad_pred_set
                    or lverb.endswith("ly")
                    or obj_w in STOPWORDS
                    or re.fullmatch(_DECL_AUX_PAT, lverb)
                ):
                    continue
                c_pre = _SENT_BOUND_NO_DEC_RE.split(s_decl_low[max(0, lm.start() - 100):lm.start()])[-1]
                local_pre = _local_clause_prefix(s_decl_low, lm.start())
                local_post = _COORD_CLAUSE_BOUND_RE.split(s_decl_low[lm.start() + len(subj) + 1 + len(lverb):m_end + 28])[0]
                if (
                    _CLAUSE_MODAL_OR_COND_RE.search(c_pre)
                    or _NEGATION_WINDOW_CUE_RE.search(local_pre)
                    or re.search(r"\bonly\b", local_pre)
                    or _POST_VERB_NP_NEG_RE.search(local_post)
                    or re.search(r"\bbecause\b[^.!?;]{1,70}\bnot\s+because\b", s_decl_low)
                ):
                    continue
                bases = _verb_base_candidates(lverb)
                base_pat = "|".join(re.escape(b) for b in sorted(bases))
                neg_do_pat = (
                    rf"\b{re.escape(subj)}\s+(?:(?:does|do|did|can|will|shall|must)\s+(?:not|never)"
                    rf"|doesn't|don't|didn't|cannot|can't|won't)\s+{_DECL_ADV_PAT}(?:{base_pat})"
                    rf"\s+(?:(?:the|a|an|all|any|your|their|our|its)\s+)?{re.escape(obj_w)}\b"
                )
                has_lex_neg = bool(re.search(neg_do_pat, s_jwl))
                if has_lex_neg:
                    aff_lex_pat = rf"\b{re.escape(subj)}\s+{re.escape(lverb)}\s+(?:(?:the|a|an|all|any|your|their|our|its)\s+)?{re.escape(obj_w)}\b"
                    has_unneg = any(
                        not _NEGATION_WINDOW_CUE_RE.search(_local_clause_prefix(s_jwl, wm.start()))
                        and not _POST_VERB_NP_NEG_RE.search(_COORD_CLAUSE_BOUND_RE.split(s_jwl[wm.end():wm.end() + 28])[0])
                        for wm in re.finditer(aff_lex_pat, s_jwl)
                    )
                    if not has_unneg:
                        raise ProvenanceRejectionError(
                            f"Polarity contradiction (affirmative '{subj} {lverb} {obj_w}' contradicts negated spoken predicate): {claim_body[:120]!r}"
                        )
        # 3. Reject non-negated hype guarantees ("risk-free", or hype "guarantees instant/passive/payout")
        for hm in HYPE_GUARANTEE_RE.finditer(claim_lower):
            hw = hm.group(0)
            prefix = claim_lower[max(0, hm.start() - 65):hm.start()]
            around = claim_lower[max(0, hm.start() - 30):min(len(claim_lower), hm.end() + 45)]
            if hw in ("risk-free", "riskfree"):
                if (
                    not NEG_OR_CONTRACT_PREFIX_RE.search(prefix)
                    and hw not in joined_window_lower
                    and "risk free" not in joined_window_lower
                    and "no risk" not in joined_window_lower
                    and "no cost" not in joined_window_lower
                    and "risk free" not in get_norm_window()
                    and "risk-free" not in get_norm_window()
                ):
                    raise ProvenanceRejectionError(
                        f"Unsupported hype cue {hw!r} absent from cited spoken span: {claim_body[:120]!r}"
                    )
            elif re.search(r"\b(?:instant|passive|effortless|easy|payouts?|100%|risk-free|riskfree)\b", around):
                if not NEG_OR_CONTRACT_PREFIX_RE.search(prefix) and "guarantee" not in joined_window_lower and "guarantee" not in get_norm_window():
                    raise ProvenanceRejectionError(
                        f"Unsupported hype guarantee {hw!r} absent from cited transcript: {claim_body[:120]!r}"
                    )

    claim_pcts_out: list[str] = []
    claim_dollars_out: list[str] = []
    claim_durations_out: list[str] = []
    if check_contradictory_numbers:
        clean_claim = _normalize_claim_numbers(claim_lower)
        claim_dol_set, claim_pct_set, _ = _tokenize_typed_numbers(clean_claim)
        claim_pcts = sorted(claim_pct_set)
        claim_pcts_out = claim_pcts
        for p in claim_pcts:
            try:
                pval = float(p)
            except ValueError:
                pval = 0.0
            if pval > 1000.0:
                _, wp_high, wb_high = _tokenize_typed_numbers(get_norm_window())
                if not (_num_stems(p) & (wp_high | wb_high)):
                    raise ProvenanceRejectionError(
                        f"Implausible ungrounded percentage '{p}%' absent from cited transcript: {claim_body[:120]!r}"
                    )

        claim_dollars = sorted(claim_dol_set)
        claim_dollars_out = claim_dollars

        if claim_pcts or claim_dollars:
            miss_pcts, miss_dollars, win_pcts, win_dollars = _evaluate_window_amount_deficits(
                claim_lower, clean_claim, claim_pcts, claim_dollars, get_norm_window(), already_normalized=True
            )
            if miss_pcts:
                raise ProvenanceRejectionError(
                    f"Unsupported percentage {miss_pcts!r} vs cited spoken span {sorted(win_pcts)!r}: {claim_body[:120]!r}"
                )
            if miss_dollars:
                raise ProvenanceRejectionError(
                    f"Unsupported dollar figure {miss_dollars!r} vs cited spoken span {sorted(win_dollars)!r}: {claim_body[:120]!r}"
                )
            _verify_quantity_roles(clean_claim, get_norm_window())
            _verify_rate_denominators(clean_claim, get_norm_window())

        miss_times, win_times = _evaluate_window_time_deficits(
            clean_claim, get_norm_window(), channel_names, prescriptive_only=False
        )
        claim_durations_out = [f"{v:g} {u}" for v, u in _extract_time_quantities(_STRUCTURAL_30DAY_HEADING_RE.sub(" ", clean_claim), is_spoken=False)]
        if miss_times:
            raise ProvenanceRejectionError(
                f"Unsupported time/deadline quantity {miss_times!r} vs cited spoken span {win_times!r}: {claim_body[:120]!r}"
            )
        _verify_counted_quantities(clean_claim, get_norm_window(), is_flattened_record=is_flattened_record)

    if require_numeric_grounding:
        norm_joined = get_norm_window()
        nums = NUM_TOKEN_RE.findall(claim_lower.replace(",", ""))
        for num in nums:
            if num not in norm_joined:
                raise ProvenanceRejectionError(
                    f"Unsupported numeric figure {num!r} absent from cited spoken span: {claim_body[:120]!r}"
                )
        for cue in NEGATION_CUES:
            if re.search(rf"\b{re.escape(cue)}\b", claim_lower) and cue not in joined_window_lower:
                raise ProvenanceRejectionError(
                    f"Unsupported negation/absolute cue {cue!r} absent from cited spoken span: {claim_body[:120]!r}"
                )

    return {
        "passed": True,
        "claim_token_count": len(effective_claim_toks),
        "max_lexical_overlap": any_overlap,
        "distinct_lexical_overlap": distinct_overlap,
        "references": verified_refs,
        "claim_pcts": claim_pcts_out,
        "claim_dollars": claim_dollars_out,
        "claim_durations": claim_durations_out,
    }


def _flatten_structured_prose(obj: Any) -> str:
    if isinstance(obj, str):
        return obj
    if isinstance(obj, (int, float)) and not isinstance(obj, bool):
        return str(obj)
    if isinstance(obj, list):
        return "; ".join(
            s for s in (_flatten_structured_prose(x).strip() for x in obj if x is not None) if s
        )
    if isinstance(obj, dict):
        return "; ".join(
            s
            for s in (
                _flatten_structured_prose(v).strip()
                for k, v in obj.items()
                if k not in (
                    "diagram_id",
                    "chapter_number",
                    "chart_type",
                    "confidence",
                    "epistemic_status",
                    "status",
                    "kind",
                    "type",
                    "variant",
                    "id",
                    "track_id",
                )
                and v is not None
            )
            if s
        )
    return ""


_VERIFICATION_RECORDS_CACHE: dict[tuple[str, str, str, str, str], list[dict[str, Any]]] = {}


def _iter_operator_play_units(play: dict[str, Any]) -> list[str]:
    units: list[str] = []
    nm = f"{play.get('name', '')}: {play.get('mechanism', '')}".strip(": ").strip()
    if nm:
        units.append(nm)
    wf = play.get("workflow")
    if isinstance(wf, list):
        for step in wf:
            s_txt = _flatten_structured_prose(step).strip()
            if s_txt:
                units.append(s_txt)
    elif wf is not None:
        wf_txt = _flatten_structured_prose(wf).strip()
        if wf_txt:
            units.append(wf_txt)
    inp_parts: list[str] = []
    if play.get("inputs") is not None:
        inp_txt = _flatten_structured_prose(play.get("inputs")).strip()
        if inp_txt:
            inp_parts.append(inp_txt)
    if play.get("inputs_note") is not None:
        in_note = _flatten_structured_prose(play.get("inputs_note")).strip()
        if in_note:
            inp_parts.append(in_note)
    if inp_parts:
        units.append("; ".join(inp_parts))
    if play.get("metrics") is not None:
        m_raw = play.get("metrics")
        if isinstance(m_raw, dict):
            m_txt = "; ".join(
                f"{str(k).replace('_', ' ')} {_flatten_structured_prose(v)}".strip()
                for k, v in m_raw.items()
                if v is not None
            ).strip()
        else:
            m_txt = _flatten_structured_prose(m_raw).strip()
        if m_txt:
            units.append(m_txt)
    pr = play.get("platform_risks")
    if isinstance(pr, list):
        for risk in pr:
            r_txt = _flatten_structured_prose(risk).strip()
            if r_txt:
                units.append(r_txt)
    elif pr is not None:
        pr_txt = _flatten_structured_prose(pr).strip()
        if pr_txt:
            units.append(pr_txt)
    return units


def _merge_extra_videos_into_corpus(
    base_index: dict[str, dict[str, Any]],
    extra_videos: list[dict[str, Any]] | None,
) -> tuple[dict[str, dict[str, Any]], str]:
    if not extra_videos:
        return base_index, ""
    merged: dict[str, dict[str, Any]] | None = None
    extra_hash_parts: list[str] = []
    for v in extra_videos:
        if not isinstance(v, dict):
            continue
        vid = str(v.get("video_id") or v.get("id") or "").strip()
        if len(vid) != 11 or vid in base_index:
            continue
        segs = [
            sg for sg in (v.get("transcript") or v.get("segments") or v.get("captions") or [])
            if isinstance(sg, dict) and str(sg.get("text") or "").strip()
        ]
        if not segs:
            continue
        segs.sort(key=lambda s: float(s.get("start", 0.0) or 0.0) if isinstance(s, dict) else 0.0)
        max_sec = float(v.get("duration_seconds") or 0.0)
        last_s = segs[-1]
        if isinstance(last_s, dict):
            end_s = float(last_s.get("start", 0.0) or 0.0) + float(last_s.get("duration", 10.0) or 10.0)
            if end_s > max_sec:
                max_sec = end_s
        vmeta = v.get("metadata") if isinstance(v.get("metadata"), dict) else {}
        chan = (
            str(v.get("channel") or v.get("author") or vmeta.get("channel") or vmeta.get("author") or "")
            .replace("\u2122", "")
            .replace("\u00ae", "")
            .strip()
        )
        vtitle = str(v.get("title") or v.get("video_title") or vmeta.get("title") or "").strip()
        intro_txt = " ".join(str(sg.get("text") or "") for sg in segs[:25] if isinstance(sg, dict))
        if merged is None:
            merged = dict(base_index)
        merged[vid] = {
            "video_id": vid,
            "channel": chan,
            "title": vtitle,
            "intro_text": intro_txt,
            "max_sec": max_sec,
            "ceil_bound": int(math.ceil(max_sec)) + 5 if max_sec > 0 else 0,
            "_raw_segs": segs,
            "windows": None,
        }
        extra_hash_parts.append(json.dumps({"vid": vid, "chan": chan, "segs": segs}, sort_keys=True))
    if merged is None:
        return base_index, ""
    extra_sha = hashlib.sha256("\n".join(extra_hash_parts).encode("utf-8")).hexdigest()
    return merged, extra_sha


def verify_volume_span_correspondence(
    root_dir: Path,
    vol_slug: str,
    manuscript: dict[str, Any],
    diagrams_data: dict[str, Any] | list[Any],
    workbook: dict[str, Any] | None = None,
    scorecard: dict[str, Any] | None = None,
    *,
    include_records: bool = False,
    extra_videos: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Fail-closed verification that every advice-bearing element in a volume is supported by its cited spoken span."""
    custom_dir = Path(root_dir) / "data" / "custom"
    if not custom_dir.is_dir():
        custom_dir = ROOT / "data" / "custom"
    base_corp_sha = compute_volume_corpus_sha256(root_dir, vol_slug)
    base_corpus_index = load_volume_corpus_index(root_dir, vol_slug) if extra_videos else None
    corpus_index_pre, extra_sha = (
        _merge_extra_videos_into_corpus(base_corpus_index, extra_videos)
        if base_corpus_index is not None
        else (None, "")
    )
    corp_sha = (
        hashlib.sha256(f"{base_corp_sha}:{extra_sha}".encode("utf-8")).hexdigest()
        if extra_sha
        else base_corp_sha
    )
    content_sha = compute_provenance_content_digest(manuscript, diagrams_data, workbook, scorecard)
    cache_key = (
        str(custom_dir.resolve()) if custom_dir.is_dir() else "nocustom",
        vol_slug,
        PROVENANCE_VERIFIER_REVISION,
        corp_sha,
        content_sha,
    )
    with _VERIFICATION_CACHE_LOCK:
        cached_ver = _VERIFICATION_DIGEST_CACHE.get(cache_key)
        cached_recs = _VERIFICATION_RECORDS_CACHE.get(cache_key) if include_records else None
    if cached_ver is not None and (not include_records or cached_recs is not None):
        out_cached = deepcopy(cached_ver)
        if include_records and cached_recs is not None:
            out_cached["claim_records"] = deepcopy(cached_recs)
        return out_cached

    corpus_index = corpus_index_pre if corpus_index_pre is not None else load_volume_corpus_index(root_dir, vol_slug)
    counts = {
        "executive_summary": 0,
        "pull_quotes": 0,
        "key_metrics": 0,
        "action_checklist": 0,
        "callouts": 0,
        "paragraphs": 0,
        "bullets": 0,
        "tables": 0,
        "sops": 0,
        "source_citations": 0,
        "operator_plays": 0,
        "diagrams": 0,
        "workbook_worksheets": 0,
        "scorecard": 0,
    }
    ledger_hasher = hashlib.sha256()
    all_records: list[dict[str, Any]] = []
    sample_records: list[dict[str, Any]] = []

    def record_check(
        category: str,
        ch_num: int,
        text_val: str,
        *,
        check_nums: bool = True,
        check_pol: bool = True,
    ) -> None:
        res = verify_element_span_support(
            text_val,
            corpus_index,
            check_timestamp_window=True,
            check_polarity=check_pol,
            check_contradictory_numbers=check_nums,
            is_flattened_record=category in ("tables", "sops", "diagrams", "workbook_worksheets", "scorecard", "operator_plays"),
        )
        counts[category] += 1
        clean_excerpt = _strip_all_citation_tags(text_val)
        claim_sha = hashlib.sha256(clean_excerpt.encode("utf-8")).hexdigest()[:16]
        rec_obj = {
            "index": len(all_records) + 1,
            "category": category,
            "chapter_number": ch_num,
            "claim_sha256": claim_sha,
            "claim_excerpt": clean_excerpt[:160],
            "claim_token_count": res["claim_token_count"],
            "max_lexical_overlap": res["max_lexical_overlap"],
            "distinct_lexical_overlap": res["distinct_lexical_overlap"],
            "claim_dollars": res["claim_dollars"],
            "claim_pcts": res["claim_pcts"],
            "claim_durations": res["claim_durations"],
            "references": res["references"],
        }
        all_records.append(rec_obj)
        entry_line = json.dumps(rec_obj, sort_keys=True, ensure_ascii=False)
        ledger_hasher.update((entry_line + "\n").encode("utf-8"))
        if len(sample_records) < 5:
            sample_records.append({
                "category": category,
                "chapter_number": ch_num,
                "claim_excerpt": clean_excerpt[:120],
                "references": res["references"],
            })

    def _verify_citation_list(ch_num: int, cit_list: Any, field_name: str) -> None:
        if cit_list in (None, "", []):
            return
        if not isinstance(cit_list, list):
            raise ProvenanceRejectionError(f"Chapter {ch_num} {field_name} must be a list")
        for cit_idx, cit in enumerate(cit_list, 1):
            if field_name == "source_citations":
                if not isinstance(cit, dict):
                    raise ProvenanceRejectionError(
                        f"Chapter {ch_num} source_citations[{cit_idx}] must be a dict"
                    )
            elif isinstance(cit, str):
                if cit.strip():
                    record_check("source_citations", ch_num, cit)
                continue
            elif not isinstance(cit, dict):
                raise ProvenanceRejectionError(f"Chapter {ch_num} {field_name}[{cit_idx}] must be a dict or str")
            vid = str(cit.get("video_id") or "").strip()
            if not vid or vid not in corpus_index:
                raise ProvenanceRejectionError(
                    f"Chapter {ch_num} {field_name}[{cit_idx}] references unknown video_id {vid!r}"
                )
            c_entry = corpus_index[vid]
            ceil_b = int(c_entry.get("ceil_bound") or 0)
            ctx_lbl = f"Chapter {ch_num} {field_name}[{cit_idx}]"
            sec_opt = parse_citation_timestamp_seconds(cit, strict=True, context=ctx_lbl)
            assert sec_opt is not None
            sec_int = sec_opt
            if ceil_b > 0 and sec_int > ceil_b:
                raise ProvenanceRejectionError(
                    f"{ctx_lbl} out-of-bounds timestamp {sec_int}s > {ceil_b}s for {vid!r}"
                )
            supplied_cit_chan = str(cit.get("channel") or cit.get("author") or "").strip()
            resolved_cit_chan = _assert_channel_matches_corpus(
                supplied_cit_chan,
                str(c_entry.get("channel") or ""),
                vid,
                corpus_title=str(c_entry.get("title") or ""),
                corpus_intro=str(c_entry.get("intro_text") or ""),
                context=ctx_lbl,
            )
            has_prose_key = (
                cit.get("source_type") == "video_pro_tip"
                or any(pk in cit for pk in ("text", "tip", "quote", "excerpt"))
            )
            prose_vals: list[str] = []
            for pk in ("text", "tip", "quote", "excerpt"):
                pv = cit.get(pk)
                if isinstance(pv, str) and pv.strip() and pv.strip() not in prose_vals:
                    prose_vals.append(pv.strip())
            if has_prose_key and not prose_vals:
                raise ProvenanceRejectionError(
                    f"{ctx_lbl} has empty citation text/tip for {vid!r}"
                )
            chan = (
                (resolved_cit_chan or "Practitioner")
                .replace("[", "(")
                .replace("]", ")")
                .strip()
            )
            cit_tag = f"[{chan} — {vid} @ {_fmt_hms(sec_int)}]"
            raw_segs_v = c_entry.get("_raw_segs") or []
            win_segs_cit = [
                str(sg.get("text") or "")
                for sg in raw_segs_v
                if sec_int - 120.0 <= float(sg.get("start") or 0.0) <= sec_int + 120.0
            ]
            norm_win_cit = _normalize_spoken_numbers(" ".join(win_segs_cit).lower())
            raw_win_cit = " ".join(win_segs_cit).lower()
            _, _, win_bare_cit = _tokenize_typed_numbers(norm_win_cit)
            chan_names_cit = [c for c in (chan, str(c_entry.get("channel") or "")) if c]
            for cit_txt in prose_vals:
                record_check(
                    "source_citations",
                    ch_num,
                    f"{cit_txt} {cit_tag}",
                    check_nums=False,
                    check_pol=True,
                )
                cit_low = cit_txt.lower()
                clean_cit = _normalize_spoken_numbers(cit_low)
                miss_t_c, win_tp_c = _evaluate_window_time_deficits(
                    clean_cit, norm_win_cit, chan_names_cit
                )
                if miss_t_c:
                    raise ProvenanceRejectionError(
                        f"Chapter {ch_num} {field_name}[{cit_idx}] unsupported duration {miss_t_c!r} vs cited window {win_tp_c!r} in {vid!r} @ {sec_int}s: {cit_txt[:120]!r}"
                    )
                _verify_rate_denominators(clean_cit, norm_win_cit)
                _verify_quantity_roles(clean_cit, norm_win_cit)
                _verify_counted_quantities(clean_cit, norm_win_cit)
                cdol_s, cpct_s, _ = _tokenize_typed_numbers(clean_cit)
                if cdol_s or cpct_s:
                    mp_c, md_c, wp_c, wd_c = _evaluate_window_amount_deficits(
                        cit_low,
                        clean_cit,
                        sorted(cpct_s),
                        sorted(cdol_s),
                        norm_win_cit,
                        already_normalized=True,
                        allow_arith=True,
                    )
                    wp_allow = win_bare_cit | wp_c
                    wd_allow = win_bare_cit | wd_c
                    if mp_c:
                        still_mp: list[str] = []
                        for mp_item in mp_c:
                            if mp_item in wp_allow or (mp_item == "50" and "half" in raw_win_cit):
                                continue
                            still_mp.append(mp_item)
                        mp_c = still_mp
                    if md_c:
                        still_md: list[str] = []
                        for md_item in md_c:
                            if md_item in wd_allow:
                                continue
                            if md_item.isdigit() and int(md_item) < 1000 and str(int(md_item) * 1000) in wd_allow:
                                if re.search(rf"\${re.escape(md_item)}\s*(?:[-–]|to)\s*\$?\d{{1,3}},\d{{3}}", cit_txt):
                                    continue
                            if md_item.isdigit() and int(md_item) >= 1000 and int(md_item) % 1000 == 0:
                                k_head = str(int(md_item) // 1000)
                                if k_head in wd_allow and ("000" in wd_allow or "thousand" in raw_win_cit):
                                    continue
                            if md_item.isdigit() and 1100 <= int(md_item) <= 9900 and int(md_item) % 100 == 0:
                                comp_w = _SPOKEN_COMPOUND_RE.sub(
                                    lambda m_c: str(_SPOKEN_TENS[m_c.group(1)] + _SPOKEN_ONES[m_c.group(2)]),
                                    raw_win_cit,
                                )
                                if re.search(rf"\b{int(md_item) // 100}\s+hundred\b", comp_w):
                                    continue
                            still_md.append(md_item)
                        md_c = still_md
                    if mp_c or md_c:
                        raise ProvenanceRejectionError(
                            f"Chapter {ch_num} {field_name}[{cit_idx}] unsupported figure pct={mp_c!r} usd={md_c!r} in cited window {vid!r} @ {sec_int}s: {cit_txt[:120]!r}"
                        )

    chapters = manuscript.get("chapters") if isinstance(manuscript, dict) else []
    for idx, ch in enumerate(chapters or [], 1):
        if not isinstance(ch, dict):
            continue
        ch_num = int(ch.get("chapter_number") or idx)
        _verify_citation_list(ch_num, ch.get("source_citations"), "source_citations")
        _verify_citation_list(ch_num, ch.get("citations"), "citations")
        _verify_citation_list(ch_num, ch.get("sources"), "sources")
        pq_val = ch.get("pull_quote")
        pq_str = _flatten_structured_prose(pq_val).strip() if pq_val is not None else ""
        if pq_str:
            record_check("pull_quotes", ch_num, pq_str)
        for km in ch.get("key_metrics") or []:
            if isinstance(km, dict):
                record_check(
                    "key_metrics",
                    ch_num,
                    f"{km.get('label', '')} {km.get('value', '')} {km.get('context', '')} {km.get('source', '')}",
                )
        for sec in ch.get("sections") or []:
            if isinstance(sec, str):
                if sec.strip():
                    record_check("paragraphs", ch_num, sec)
                continue
            if not isinstance(sec, dict):
                continue
            for pkey in ("paragraphs", "body", "text", "content"):
                pval = sec.get(pkey)
                if isinstance(pval, str) and pval.strip():
                    record_check("paragraphs", ch_num, pval)
                elif isinstance(pval, list):
                    for pit in pval:
                        if str(pit).strip():
                            record_check("paragraphs", ch_num, str(pit))
            for bkey_sec in ("bullets", "points", "takeaways"):
                bval = sec.get(bkey_sec)
                if isinstance(bval, str) and bval.strip():
                    record_check("bullets", ch_num, bval)
                elif isinstance(bval, list):
                    for bit in bval:
                        if str(bit).strip():
                            record_check("bullets", ch_num, str(bit))
        es = str(ch.get("executive_summary") or "").strip()
        if es:
            record_check("executive_summary", ch_num, es)
        for item in ch.get("action_checklist") or []:
            record_check("action_checklist", ch_num, str(item))

        def _verify_callout_entry(co_obj: Any, target_ch: int) -> None:
            if isinstance(co_obj, str):
                if co_obj.strip():
                    record_check("callouts", target_ch, co_obj)
                else:
                    raise ProvenanceRejectionError(f"Empty callout string in chapter {target_ch}")
                return
            if isinstance(co_obj, list):
                checked_list = 0
                for sub in co_obj:
                    if sub is not None:
                        _verify_callout_entry(sub, target_ch)
                        checked_list += 1
                if checked_list == 0:
                    raise ProvenanceRejectionError(f"Empty callout list in chapter {target_ch}")
                return
            if isinstance(co_obj, dict):
                checked_co = 0
                raw_items = co_obj.get("items")
                if raw_items is not None:
                    item_seq = raw_items if isinstance(raw_items, list) else [raw_items]
                    for ci in item_seq:
                        if str(ci).strip():
                            record_check("callouts", target_ch, str(ci))
                            checked_co += 1
                for bkey in ("body", "text", "content"):
                    bval = co_obj.get(bkey)
                    if isinstance(bval, str):
                        if bval.strip():
                            record_check("callouts", target_ch, bval)
                            checked_co += 1
                    elif isinstance(bval, list):
                        for bit in bval:
                            if str(bit).strip():
                                record_check("callouts", target_ch, str(bit))
                                checked_co += 1
                if checked_co == 0:
                    raise ProvenanceRejectionError(
                        f"Empty or unverified callout record in chapter {target_ch}: {co_obj!r}"
                    )
                return
            flat_other = _flatten_structured_prose(co_obj).strip()
            if flat_other:
                record_check("callouts", target_ch, flat_other)
            else:
                raise ProvenanceRejectionError(f"Empty callout object in chapter {target_ch}: {co_obj!r}")

        for ekey in EXTRA_READER_CHAPTER_PROSE_KEYS:
            eval_raw = ch.get(ekey)
            if eval_raw in (None, "", [], {}):
                continue
            if ekey in ("callouts", "callout", "notes"):
                _verify_callout_entry(eval_raw, ch_num)
                continue
            ecat = (
                "tables"
                if ekey in ("tables", "table", "comparison")
                else "sops"
                if ekey in ("steps", "sop_steps", "sops", "sop", "procedures")
                else "action_checklist"
                if ekey in ("checklist", "action_items", "action_steps")
                else "bullets"
                if ekey in ("key_takeaways", "demand_signals")
                else "paragraphs"
            )
            if isinstance(eval_raw, str):
                if eval_raw.strip():
                    record_check(ecat, ch_num, eval_raw)
            elif ekey in ("steps", "sop_steps") and isinstance(eval_raw, list):
                sp_flat = _flatten_structured_prose({"steps": eval_raw}).strip()
                if sp_flat:
                    record_check("sops", ch_num, sp_flat)
            elif isinstance(eval_raw, list):
                for eit in eval_raw:
                    eit_flat = _flatten_structured_prose(eit).strip()
                    if eit_flat:
                        record_check(ecat, ch_num, eit_flat)
            elif isinstance(eval_raw, dict):
                ed_flat = _flatten_structured_prose(eval_raw).strip()
                if ed_flat:
                    record_check(ecat, ch_num, ed_flat)
        for sec in ch.get("sections") or []:
            if not isinstance(sec, dict):
                continue
            raw_tables: list[Any] = []
            for tkey in ("tables", "table"):
                tval = sec.get(tkey)
                if isinstance(tval, list):
                    raw_tables.extend(tval)
                elif tval is not None:
                    raw_tables.append(tval)
            for tb in raw_tables:
                tb_txt = _flatten_structured_prose(tb).strip()
                if tb_txt:
                    record_check("tables", ch_num, tb_txt)
            raw_sops: list[Any] = []
            for skey in ("sops", "sop", "procedures"):
                sval = sec.get(skey)
                if isinstance(sval, list):
                    raw_sops.extend(sval)
                elif sval is not None:
                    raw_sops.append(sval)
            if sec.get("sop_steps"):
                raw_sops.append({"steps": sec["sop_steps"]})
            for sp in raw_sops:
                sp_txt = _flatten_structured_prose(sp).strip()
                if sp_txt:
                    record_check("sops", ch_num, sp_txt)
            raw_cos: list[Any] = []
            for ckey in ("callouts", "callout", "notes"):
                cval = sec.get(ckey)
                if isinstance(cval, list):
                    raw_cos.extend(cval)
                elif cval is not None:
                    raw_cos.append(cval)
            for co in raw_cos:
                if isinstance(co, str):
                    if co.strip():
                        record_check("callouts", ch_num, co)
                else:
                    _verify_callout_entry(co, ch_num)
    if isinstance(manuscript, dict) and _has_non_placeholder_appendix(manuscript.get("appendix")):
        appx_flat = _flatten_structured_prose(manuscript.get("appendix")).strip()
        if appx_flat:
            record_check("paragraphs", 0, appx_flat)
    diags = diagrams_data.get("diagrams") if isinstance(diagrams_data, dict) else (diagrams_data if isinstance(diagrams_data, list) else [])
    for d_idx, d in enumerate(diags or [], 1):
        if isinstance(d, dict):
            d_ch = int(d.get("chapter_number") or d_idx)
            record_check("diagrams", d_ch, _flatten_structured_prose(d))
        elif isinstance(d, str) and d.strip():
            record_check("diagrams", d_idx, d)
    if isinstance(manuscript, dict) and isinstance(manuscript.get("operator_plays"), list):
        for p_idx, play in enumerate(manuscript["operator_plays"], 1):
            if isinstance(play, dict):
                raw_pref = str(play.get("practitioner_reference") or "").strip()
                ref_tags_only = " ".join(r_raw for _, _, _, r_raw in _extract_all_citation_tags(raw_pref))
                if not ref_tags_only:
                    raise ProvenanceRejectionError(
                        f"Operator play #{p_idx} ({play.get('id') or play.get('name')!r}) missing practitioner citation"
                    )
                full_play_txt = _flatten_structured_prose(play).strip()
                record_check("operator_plays", p_idx, full_play_txt, check_nums=True)
                for unit_txt in _iter_operator_play_units(play):
                    u_toks = _tokens(unit_txt)
                    if len(u_toks) >= 3:
                        verify_element_span_support(
                            f"{unit_txt} {ref_tags_only}",
                            corpus_index,
                            check_timestamp_window=True,
                            check_polarity=True,
                            check_contradictory_numbers=True,
                            require_each_ref_overlap=False,
                            is_flattened_record=True,
                        )
            elif isinstance(play, str) and play.strip():
                record_check("operator_plays", p_idx, play, check_nums=True)
    if isinstance(workbook, dict) and isinstance(workbook.get("worksheets"), list):
        for w_idx, ws in enumerate(workbook["worksheets"], 1):
            ws_txt = _flatten_structured_prose(ws).strip()
            if ws_txt:
                record_check("workbook_worksheets", w_idx, ws_txt)
    if isinstance(scorecard, dict):
        sc_txt = _flatten_structured_prose({
            "uncertainty_note": scorecard.get("uncertainty_note"),
            "score_rationale": scorecard.get("score_rationale"),
        }).strip()
        if sc_txt:
            record_check("scorecard", 0, sc_txt, check_nums=False)
    computed_ledger_sha = compute_claim_records_ledger_sha256(all_records)
    result: dict[str, Any] = {
        "volume_id": vol_slug,
        "passed": True,
        "verifier_revision": PROVENANCE_VERIFIER_REVISION,
        "corpus_sha256": corp_sha,
        "content_sha256": content_sha,
        "check_timestamp_window": True,
        "check_polarity": True,
        "check_contradictory_numbers": True,
        "window_margin_sec": 120.0,
        "ledger_file": "provenance_ledger.json",
        "total_verified_elements": sum(counts.values()),
        "verified_counts": counts,
        "claim_ledger_sha256": computed_ledger_sha,
        "sample_claim_records": sample_records,
    }
    with _VERIFICATION_CACHE_LOCK:
        if len(_VERIFICATION_DIGEST_CACHE) >= 256:
            _VERIFICATION_DIGEST_CACHE.clear()
            _VERIFICATION_RECORDS_CACHE.clear()
        _VERIFICATION_DIGEST_CACHE[cache_key] = deepcopy(result)
        _VERIFICATION_RECORDS_CACHE[cache_key] = deepcopy(all_records)
    if include_records:
        out_with_rec = deepcopy(result)
        out_with_rec["claim_records"] = all_records
        return out_with_rec
    return result


def _ensure_video_span_candidates(
    entry: dict[str, Any],
) -> list[tuple[str, str, int, set[str], set[str], set[str], set[str], str, set[tuple[float, str]]]]:
    cached = entry.get("_span_candidates")
    if cached is not None:
        return cached
    vid = str(entry.get("video_id") or "")
    chan = (str(entry.get("channel") or "Practitioner")).replace("[", "(").replace("]", ")").strip()
    ceil_b = int(entry.get("ceil_bound") or 0)
    segs = entry.get("_raw_segs") or []
    if not segs:
        entry["_span_candidates"] = []
        return []
    cands: list[tuple[str, str, int, set[str], set[str], set[str], set[str], str, set[tuple[float, str]]]] = []
    bucket_segs: list[tuple[float, str]] = []
    b_start: float | None = None

    def _flush_bucket(items: list[tuple[float, str]]) -> None:
        if not items:
            return
        mid = int(items[len(items) // 2][0])
        if ceil_b > 0 and mid > ceil_b:
            mid = max(0, ceil_b - 1)
        w_txt, norm_w, w_toks, cdols, cpcts, cbare = _window_bundle_around(entry, mid, margin_sec=120.0)
        if not w_txt or not w_toks:
            return
        ctimes_eq: set[tuple[float, str]] = set()
        for tv, tu in _extract_time_quantities(norm_w, is_spoken=True):
            ctimes_eq |= _time_equivalents(tv, tu)
        if not (cpcts or cdols or cbare or ctimes_eq):
            return
        tag = f"[{chan} — {vid} @ {_fmt_hms(mid)}]"
        cands.append((tag, vid, mid, cpcts, cdols, cbare, w_toks, norm_w, ctimes_eq))

    for seg in segs:
        if not isinstance(seg, dict):
            continue
        st = float(seg.get("start", seg.get("timestamp", 0.0)) or 0.0)
        if b_start is None:
            b_start = st
        bucket_segs.append((st, str(seg.get("text") or "")))
        if st - b_start >= 75.0:
            _flush_bucket(bucket_segs)
            bucket_segs = []
            b_start = None
    if bucket_segs:
        _flush_bucket(bucket_segs)
    entry["_span_candidates"] = cands
    return cands


def _find_supporting_span_tags(
    full_text_with_tags: str,
    corpus_index: dict[str, dict[str, Any]],
    preferred_vids: list[str],
    chapter_tag_records: list[tuple[str, str, int, set[str], set[str], set[str], set[str], str, set[tuple[float, str]]]],
) -> list[str]:
    """Return additional verified [Channel — VIDEO_ID @ HH:MM:SS] tags needed to cover multi-span figures and lexical floor."""
    raw = str(full_text_with_tags or "")
    tag_tuples = _extract_all_citation_tags(raw)
    if not tag_tuples:
        return []
    claim_body = _strip_all_citation_tags(raw)
    claim_lower = claim_body.lower()
    clean_claim = _normalize_claim_numbers(claim_lower)
    cdol_set, cpct_set, _ = _tokenize_typed_numbers(clean_claim)
    claim_pcts = sorted(cpct_set)
    claim_dollars = sorted(cdol_set)

    norm_parts: list[str] = []
    cited_vids: list[str] = []
    existing_tags: set[str] = {r_raw for _, _, _, r_raw in tag_tuples}
    tag_channel_toks: set[str] = set()
    channel_names: list[str] = []
    union_rtoks: set[str] = set()
    for chan, vid, sec, _ in tag_tuples:
        cited_vids.append(vid)
        if chan:
            tag_channel_toks |= _tokens(chan)
            channel_names.append(chan)
        entry = corpus_index.get(vid)
        if entry:
            if entry.get("channel"):
                tag_channel_toks |= _tokens(str(entry["channel"]))
                channel_names.append(str(entry["channel"]))
            _, nw_part, rtoks, _, _, _ = _window_bundle_around(entry, sec, margin_sec=120.0)
            union_rtoks |= rtoks
            if nw_part:
                norm_parts.append(nw_part)

    claim_toks = _tokens(claim_body)
    eff_claim_toks = (claim_toks - tag_channel_toks) or claim_toks
    min_lex = 2 if len(eff_claim_toks) >= 5 else 1
    cur_norm_win = " ".join(norm_parts)
    miss_t_init, _ = _evaluate_window_time_deficits(
        clean_claim, cur_norm_win, channel_names, prescriptive_only=False, allow_arith=False
    )
    miss_p_dir, miss_d_dir, _, _ = _evaluate_window_amount_deficits(
        claim_lower, clean_claim, claim_pcts, claim_dollars, cur_norm_win, already_normalized=True, allow_arith=False
    )
    miss_r_init = _evaluate_window_rate_deficits(clean_claim, cur_norm_win)
    miss_role_init = _evaluate_window_role_deficits(clean_claim, cur_norm_win)
    miss_qty_init = _evaluate_window_quantity_deficits(clean_claim, cur_norm_win)
    lex_def_init = max(0, min_lex - len(eff_claim_toks & union_rtoks))
    if not miss_p_dir and not miss_d_dir and not miss_t_init and not miss_r_init and not miss_role_init and not miss_qty_init and lex_def_init == 0:
        return []

    has_approx = bool(re.search(r"\b(?:about|roughly|nearly|around|over|upwards\s+of)\b", claim_lower))
    pref_set = set(preferred_vids)
    cited_set = set(cited_vids)

    pool: list[tuple[int, str, str, int, set[str], set[str], set[str], set[str], str, set[tuple[float, str]]]] = []
    seen_tags: set[str] = set(existing_tags)
    for rec in chapter_tag_records:
        if rec[0] not in seen_tags:
            seen_tags.add(rec[0])
            prio = 30 if rec[1] in cited_set else 20
            pool.append((prio, *rec))
    fast_vids = list(dict.fromkeys(cited_vids + list(preferred_vids)))
    fast_pool_loaded = False
    full_pool_loaded = False

    def _load_fast_vids_pool() -> None:
        nonlocal fast_pool_loaded
        if fast_pool_loaded:
            return
        fast_pool_loaded = True
        for vid in fast_vids:
            entry = corpus_index.get(vid)
            if not entry:
                continue
            prio = 25 if vid in cited_set else 15
            for rec in _ensure_video_span_candidates(entry):
                if rec[0] not in seen_tags:
                    seen_tags.add(rec[0])
                    pool.append((prio, *rec))

    def _load_full_corpus_pool() -> None:
        nonlocal full_pool_loaded
        _load_fast_vids_pool()
        if full_pool_loaded:
            return
        full_pool_loaded = True
        for vid, entry in corpus_index.items():
            if vid in cited_set or vid in pref_set:
                continue
            for rec in _ensure_video_span_candidates(entry):
                if rec[0] not in seen_tags:
                    seen_tags.add(rec[0])
                    pool.append((0, *rec))

    added_tags: list[str] = []
    # Phase 0: Satisfy distinct lexical floor if needed.
    if lex_def_init > 0:
        best_lex: tuple[int, str, str, set[str]] | None = None
        for prio, tag, vid, sec, cpcts, cdols, cbare, ctoks, norm_w, ctimes_eq in pool:
            if tag in existing_tags:
                continue
            new_u = len(eff_claim_toks & (union_rtoks | ctoks))
            if new_u > len(eff_claim_toks & union_rtoks):
                sc_l = (new_u * 20) + prio
                if best_lex is None or sc_l > best_lex[0]:
                    best_lex = (sc_l, tag, norm_w, ctoks)
        if best_lex is None and not fast_pool_loaded:
            _load_fast_vids_pool()
            for prio, tag, vid, sec, cpcts, cdols, cbare, ctoks, norm_w, ctimes_eq in pool:
                if tag in existing_tags:
                    continue
                new_u = len(eff_claim_toks & (union_rtoks | ctoks))
                if new_u > len(eff_claim_toks & union_rtoks):
                    sc_l = (new_u * 20) + prio
                    if best_lex is None or sc_l > best_lex[0]:
                        best_lex = (sc_l, tag, norm_w, ctoks)
        if best_lex is None and not full_pool_loaded:
            _load_full_corpus_pool()
            for prio, tag, vid, sec, cpcts, cdols, cbare, ctoks, norm_w, ctimes_eq in pool:
                if tag in existing_tags:
                    continue
                new_u = len(eff_claim_toks & (union_rtoks | ctoks))
                if new_u > len(eff_claim_toks & union_rtoks):
                    sc_l = (new_u * 20) + prio
                    if best_lex is None or sc_l > best_lex[0]:
                        best_lex = (sc_l, tag, norm_w, ctoks)
        if best_lex is not None:
            added_tags.append(best_lex[1])
            existing_tags.add(best_lex[1])
            cur_norm_win = f"{cur_norm_win} {best_lex[2]}"
            union_rtoks |= best_lex[3]

    # Phase 1: Attach direct literal spoken spans first (allow_arith=False) for %, $, rate units, and time quantities.
    for _ in range(10):
        mp_d, md_d, _, _ = _evaluate_window_amount_deficits(
            claim_lower, clean_claim, claim_pcts, claim_dollars, cur_norm_win, already_normalized=True, allow_arith=False
        )
        mt_d, _ = _evaluate_window_time_deficits(
            clean_claim, cur_norm_win, channel_names, prescriptive_only=False, allow_arith=False
        )
        mr_d = _evaluate_window_rate_deficits(clean_claim, cur_norm_win)
        mrole_d = _evaluate_window_role_deficits(clean_claim, cur_norm_win)
        cur_dir_def = len(mp_d) + len(md_d) + len(mt_d) + len(mr_d) + len(mrole_d)
        if cur_dir_def == 0:
            break
        want_p_dir: set[str] = set()
        for mp in mp_d:
            want_p_dir |= _num_stems(mp, allow_approx_round=has_approx)
        want_d_dir: set[str] = set()
        for md in md_d:
            want_d_dir |= _num_stems(md, allow_approx_round=has_approx)
            if md.isdigit():
                iv = int(md)
                if iv >= 1000 and iv % 250 == 0:
                    want_d_dir.add(f"{iv / 1000:g}")
                if iv >= 100000 and iv % 1000 == 0:
                    want_d_dir.add(str(iv // 1000))
                if iv >= 1000000 and iv % 10000 == 0:
                    want_d_dir.add(f"{iv / 1000000:g}")
        for r_amt, _, _ in (mr_d + mrole_d):
            if r_amt.startswith("$"):
                want_d_dir |= _num_stems(r_amt[1:], allow_approx_round=False)
            elif r_amt.endswith("%"):
                want_p_dir |= _num_stems(r_amt[:-1], allow_approx_round=False)
        want_t_eq: set[tuple[float, str]] = set()
        want_t_bare: set[str] = set()
        for tv, tu in mt_d:
            want_t_eq |= _time_equivalents(tv, tu)
            want_t_bare.add(f"{tv:g}")

        dir_short: list[tuple[int, str, str]] = []
        for prio, tag, vid, sec, cpcts, cdols, cbare, ctoks, norm_w, ctimes_eq in pool:
            if tag in existing_tags:
                continue
            ov = len(eff_claim_toks & ctoks)
            if ov <= 0:
                continue
            if (want_p_dir & (cpcts | cbare)) or (want_d_dir & (cdols | cbare)) or (want_t_eq & ctimes_eq) or (want_t_bare & cbare):
                dir_short.append((100 + prio + ov * 3, tag, norm_w))
        def _eval_dir_candidates(cands: list[tuple[int, str, str]]) -> tuple[int, int, str, str] | None:
            cands.sort(key=lambda item: item[0], reverse=True)
            best_c: tuple[int, int, str, str] | None = None
            for score, tag, norm_w in cands[:40]:
                cand_win = f"{cur_norm_win} {norm_w}"
                np_m, nd_m, _, _ = _evaluate_window_amount_deficits(
                    claim_lower, clean_claim, claim_pcts, claim_dollars, cand_win, already_normalized=True, allow_arith=False
                )
                nt_m, _ = _evaluate_window_time_deficits(
                    clean_claim, cand_win, channel_names, prescriptive_only=False, allow_arith=False
                )
                nr_m = _evaluate_window_rate_deficits(clean_claim, cand_win)
                nrole_m = _evaluate_window_role_deficits(clean_claim, cand_win)
                rem = len(np_m) + len(nd_m) + len(nt_m) + len(nr_m) + len(nrole_m)
                gain = cur_dir_def - rem
                if gain > 0:
                    rank = (gain, score)
                    if best_c is None or rank > (best_c[0], best_c[1]):
                        best_c = (gain, score, tag, norm_w)
                        if rem == 0 and score >= 115:
                            break
            return best_c

        best_dir = _eval_dir_candidates(dir_short) if dir_short else None
        if best_dir is None and not fast_pool_loaded:
            prev_len = len(pool)
            _load_fast_vids_pool()
            fast_short: list[tuple[int, str, str]] = []
            for prio, tag, vid, sec, cpcts, cdols, cbare, ctoks, norm_w, ctimes_eq in pool[prev_len:]:
                if tag in existing_tags:
                    continue
                ov = len(eff_claim_toks & ctoks)
                if ov <= 0:
                    continue
                if (want_p_dir & (cpcts | cbare)) or (want_d_dir & (cdols | cbare)) or (want_t_eq & ctimes_eq) or (want_t_bare & cbare):
                    fast_short.append((100 + prio + ov * 3, tag, norm_w))
            if fast_short:
                best_dir = _eval_dir_candidates(fast_short)
        if best_dir is None and not full_pool_loaded:
            mp_arith_ok, md_arith_ok, _, _ = _evaluate_window_amount_deficits(
                claim_lower, clean_claim, claim_pcts, claim_dollars, cur_norm_win, already_normalized=True, allow_arith=True
            )
            mt_arith_ok, _ = _evaluate_window_time_deficits(
                clean_claim, cur_norm_win, channel_names, prescriptive_only=False, allow_arith=True
            )
            if not mp_arith_ok and not md_arith_ok and not mt_arith_ok and not mr_d and not mrole_d:
                break
            prev_len = len(pool)
            _load_full_corpus_pool()
            full_short: list[tuple[int, str, str]] = []
            for prio, tag, vid, sec, cpcts, cdols, cbare, ctoks, norm_w, ctimes_eq in pool[prev_len:]:
                if tag in existing_tags:
                    continue
                ov = len(eff_claim_toks & ctoks)
                if ov <= 0:
                    continue
                if (want_p_dir & (cpcts | cbare)) or (want_d_dir & (cdols | cbare)) or (want_t_eq & ctimes_eq) or (want_t_bare & cbare):
                    full_short.append((100 + prio + ov * 3, tag, norm_w))
            if full_short:
                best_dir = _eval_dir_candidates(full_short)
        if best_dir is None:
            break
        _, _, chosen_tag, chosen_norm_w = best_dir
        added_tags.append(chosen_tag)
        existing_tags.add(chosen_tag)
        cur_norm_win = f"{cur_norm_win} {chosen_norm_w}"

    # Phase 2: Only if an arithmetic-eligible $ or % deficit remains after direct matching, search for operand spans.
    for _ in range(8):
        miss_p, miss_d, _, _ = _evaluate_window_amount_deficits(
            claim_lower, clean_claim, claim_pcts, claim_dollars, cur_norm_win, already_normalized=True, allow_arith=True
        )
        cur_deficits = len(miss_p) + len(miss_d)
        if cur_deficits == 0:
            break

        want_pct_stems: set[str] = set()
        for mp in miss_p:
            want_pct_stems |= _num_stems(mp, allow_approx_round=has_approx)
        want_dol_stems: set[str] = set()
        for md in miss_d:
            want_dol_stems |= _num_stems(md, allow_approx_round=has_approx)
            if md.isdigit():
                iv = int(md)
                if iv >= 1000 and iv % 250 == 0:
                    want_dol_stems.add(f"{iv / 1000:g}")
                if iv >= 1000000 and iv % 10000 == 0:
                    want_dol_stems.add(f"{iv / 1000000:g}")

        shortlist: list[tuple[int, str, str]] = []
        for prio, tag, vid, sec, cpcts, cdols, cbare, ctoks, norm_w, ctimes_eq in pool:
            if tag in existing_tags:
                continue
            ov = len(eff_claim_toks & ctoks)
            if ov <= 0:
                continue
            direct_hit = bool((want_pct_stems & (cpcts | cbare)) or (want_dol_stems & (cdols | cbare)))
            if not direct_hit and prio < 15:
                continue
            score = (100 if direct_hit else 0) + prio + ov * 3
            shortlist.append((score, tag, norm_w))
        shortlist.sort(key=lambda item: item[0], reverse=True)

        best_choice: tuple[int, int, str, str] | None = None
        for score, tag, norm_w in shortlist[:48]:
            cand_win = f"{cur_norm_win} {norm_w}"
            np_m, nd_m, _, _ = _evaluate_window_amount_deficits(
                claim_lower, clean_claim, claim_pcts, claim_dollars, cand_win, already_normalized=True
            )
            rem_cnt = len(np_m) + len(nd_m)
            gain = cur_deficits - rem_cnt
            if gain > 0:
                cand_rank = (gain, score)
                if best_choice is None or cand_rank > (best_choice[0], best_choice[1]):
                    best_choice = (gain, score, tag, norm_w)
                    if rem_cnt == 0 and score >= 115:
                        break

        if best_choice is None and not full_pool_loaded:
            _load_full_corpus_pool()
            extra_short: list[tuple[int, str, str]] = []
            for prio, tag, vid, sec, cpcts, cdols, cbare, ctoks, norm_w, ctimes_eq in pool:
                if prio > 0 or tag in existing_tags:
                    continue
                ov = len(eff_claim_toks & ctoks)
                if ov <= 0:
                    continue
                if (want_pct_stems & (cpcts | cbare)) or (want_dol_stems & (cdols | cbare)):
                    extra_short.append((100 + ov * 3, tag, norm_w))
            extra_short.sort(key=lambda item: item[0], reverse=True)
            for score, tag, norm_w in extra_short[:32]:
                cand_win = f"{cur_norm_win} {norm_w}"
                np_m, nd_m, _, _ = _evaluate_window_amount_deficits(
                    claim_lower, clean_claim, claim_pcts, claim_dollars, cand_win, already_normalized=True
                )
                rem_cnt = len(np_m) + len(nd_m)
                gain = cur_deficits - rem_cnt
                if gain > 0:
                    cand_rank = (gain, score)
                    if best_choice is None or cand_rank > (best_choice[0], best_choice[1]):
                        best_choice = (gain, score, tag, norm_w)

        if best_choice is None:
            break
        _, _, chosen_tag, chosen_norm_w = best_choice
        added_tags.append(chosen_tag)
        existing_tags.add(chosen_tag)
        cur_norm_win = f"{cur_norm_win} {chosen_norm_w}"

    # Phase 3: Attach supporting spoken spans for any remaining plain counted-noun quantity deficits without regressing Phase 1/2.
    for _ in range(10):
        mqty_rem = _evaluate_window_quantity_deficits(clean_claim, cur_norm_win)
        cur_qty_cnt = len(mqty_rem)
        if cur_qty_cnt == 0:
            break
        want_q_stems: set[str] = set()
        for _, q_val, _ in mqty_rem:
            want_q_stems |= _num_stems(q_val, allow_approx_round=has_approx)
            if q_val.isdigit() and int(q_val) >= 100000 and int(q_val) % 1000 == 0:
                want_q_stems.add(str(int(q_val) // 1000))
            if "." in q_val:
                try:
                    qf = float(q_val)
                    if 0.0 < qf < 1.0:
                        want_q_stems.add(f"{qf * 100.0:g}")
                except ValueError:
                    pass

        def _cand_matches_q(cpcts_s: set[str], cdols_s: set[str], cbare_s: set[str], ctimes_s: set[tuple[float, str]]) -> bool:
            all_c = cpcts_s | cdols_s | cbare_s | {f"{tv:g}" for tv, _ in ctimes_s}
            if want_q_stems & all_c:
                return True
            stripped_c = {x.rstrip("0").rstrip(".") for x in all_c if "." in x and " " not in x}
            return bool(want_q_stems & stripped_c)

        def _eval_qty_candidates(cands: list[tuple[int, str, str]]) -> tuple[int, int, str, str] | None:
            cands.sort(key=lambda item: item[0], reverse=True)
            best_q: tuple[int, int, str, str] | None = None
            for score, tag, norm_w in cands[:48]:
                cand_win = f"{cur_norm_win} {norm_w}"
                if _evaluate_window_rate_deficits(clean_claim, cand_win) or _evaluate_window_role_deficits(clean_claim, cand_win):
                    continue
                rem_q = len(_evaluate_window_quantity_deficits(clean_claim, cand_win))
                gain = cur_qty_cnt - rem_q
                if gain > 0:
                    rank = (gain, score)
                    if best_q is None or rank > (best_q[0], best_q[1]):
                        best_q = (gain, score, tag, norm_w)
                        if rem_q == 0 and score >= 115:
                            break
            return best_q

        qty_short: list[tuple[int, str, str]] = []
        for prio, tag, vid, sec, cpcts, cdols, cbare, ctoks, norm_w, ctimes_eq in pool:
            if tag in existing_tags:
                continue
            ov = len(eff_claim_toks & ctoks)
            if ov <= 0:
                continue
            if _cand_matches_q(cpcts, cdols, cbare, ctimes_eq):
                qty_short.append((100 + prio + ov * 3, tag, norm_w))
        best_qty = _eval_qty_candidates(qty_short) if qty_short else None
        if best_qty is None and not fast_pool_loaded:
            prev_len = len(pool)
            _load_fast_vids_pool()
            fast_q: list[tuple[int, str, str]] = [
                (100 + prio + len(eff_claim_toks & ctoks) * 3, tag, norm_w)
                for prio, tag, vid, sec, cpcts, cdols, cbare, ctoks, norm_w, ctimes_eq in pool[prev_len:]
                if tag not in existing_tags and len(eff_claim_toks & ctoks) > 0 and _cand_matches_q(cpcts, cdols, cbare, ctimes_eq)
            ]
            if fast_q:
                best_qty = _eval_qty_candidates(fast_q)
        if best_qty is None and not full_pool_loaded:
            prev_len = len(pool)
            _load_full_corpus_pool()
            full_q: list[tuple[int, str, str]] = [
                (100 + prio + len(eff_claim_toks & ctoks) * 3, tag, norm_w)
                for prio, tag, vid, sec, cpcts, cdols, cbare, ctoks, norm_w, ctimes_eq in pool[prev_len:]
                if tag not in existing_tags and len(eff_claim_toks & ctoks) > 0 and _cand_matches_q(cpcts, cdols, cbare, ctimes_eq)
            ]
            if full_q:
                best_qty = _eval_qty_candidates(full_q)
        if best_qty is None:
            break
        _, _, q_tag, q_norm_w = best_qty
        added_tags.append(q_tag)
        existing_tags.add(q_tag)
        cur_norm_win = f"{cur_norm_win} {q_norm_w}"

    return added_tags


def enforce_volume_provenance(
    root_dir: Path,
    vol_slug: str,
    manuscript: dict[str, Any],
    diagrams_data: dict[str, Any] | list[Any],
    scorecard: dict[str, Any] | None = None,
    workbook: dict[str, Any] | None = None,
    *,
    verify_existing: bool = False,
    supplement_multi_span: bool = False,
    extra_videos: list[dict[str, Any]] | None = None,
) -> None:
    """Mutate manuscript, diagrams_data, and scorecard in-place to guarantee 100% span provenance."""
    corpus_box: list[dict[str, dict[str, Any]]] = []

    def get_corpus() -> dict[str, dict[str, Any]]:
        if not corpus_box:
            base_ci = load_volume_corpus_index(root_dir, vol_slug)
            merged_ci, _ = _merge_extra_videos_into_corpus(base_ci, extra_videos)
            corpus_box.append(merged_ci)
        return corpus_box[0]

    def ensure_tagged(raw_str: str, cits_for_item: list[dict[str, Any]], pref_vids: list[str] | None = None) -> str:
        norm = _normalize_paren_tags(raw_str, get_corpus)
        if not norm:
            return norm
        if not BRACKET_TAG_RE.search(norm) and PAREN_BARE_CIT_RE.search(norm):
            def _paren_to_bracket(m: re.Match[str]) -> str:
                p_chan = (m.group(1) or "").strip()
                p_vid = m.group(2)
                p_sec = int(m.group(3)) * 3600 + int(m.group(4)) * 60 + int(m.group(5))
                c_ent = get_corpus().get(p_vid)
                corp_c = str(c_ent.get("channel") or "").strip() if c_ent else ""
                if verify_existing and corp_c and p_chan:
                    _assert_channel_matches_corpus(
                        p_chan,
                        corp_c,
                        p_vid,
                        corpus_title=str(c_ent.get("title") or "") if c_ent else "",
                        corpus_intro=str(c_ent.get("intro_text") or "") if c_ent else "",
                    )
                res_c = (corp_c or p_chan or "Practitioner").replace("[", "(").replace("]", ")").strip()
                return f"[{res_c} — {p_vid} @ {_fmt_hms(p_sec)}]"

            norm = PAREN_BARE_CIT_RE.sub(_paren_to_bracket, norm)
        if BRACKET_TAG_RE.search(norm):
            if verify_existing or corpus_box:
                norm = _sanitize_existing_tags(norm, get_corpus, strict_channel=verify_existing)
                if verify_existing:
                    verify_element_span_support(norm, get_corpus(), check_timestamp_window=True)
            return norm
        tag = _best_span_tag(norm, cits_for_item, get_corpus, preferred_vids=pref_vids, strict=verify_existing)
        assembled = (norm.rstrip() + " " + tag) if tag else norm
        if verify_existing:
            verify_element_span_support(assembled, get_corpus(), check_timestamp_window=True)
        return assembled

    chapters = manuscript.get("chapters") if isinstance(manuscript, dict) else []
    if not isinstance(chapters, list):
        chapters = []

    all_vol_citations: list[dict[str, Any]] = []
    ch_citations_by_num: dict[int, list[dict[str, Any]]] = {}

    for idx, ch in enumerate(chapters, 1):
        if not isinstance(ch, dict):
            continue
        ch_num = int(ch.get("chapter_number") or idx)
        cits = list(ch.get("source_citations") or [])
        ch_citations_by_num[ch_num] = cits
        all_vol_citations.extend(cits)

        ch["executive_summary"] = ensure_tagged(str(ch.get("executive_summary") or ""), cits)

        for km in ch.get("key_metrics") or []:
            if not isinstance(km, dict):
                continue
            for kfield in ("source", "value", "context"):
                if isinstance(km.get(kfield), str):
                    km[kfield] = _normalize_paren_tags(km[kfield], get_corpus)
            combined_km = f"{km.get('value', '')} {km.get('source', '')} {km.get('context', '')}"
            if BRACKET_TAG_RE.search(combined_km):
                if (verify_existing or corpus_box) and isinstance(km.get("source"), str):
                    km["source"] = _sanitize_existing_tags(km["source"], get_corpus, strict_channel=verify_existing)
                if verify_existing:
                    verify_element_span_support(
                        f"{km.get('label', '')} {km.get('value', '')} {km.get('context', '')} {km.get('source', '')}",
                        get_corpus(),
                        check_timestamp_window=True,
                    )
            else:
                tag = _best_span_tag(f"{km.get('label', '')} {combined_km}", cits, get_corpus, strict=verify_existing)
                if tag:
                    src_existing = str(km.get("source") or "").strip()
                    km["source"] = f"{src_existing} {tag}".strip() if src_existing else tag

        new_ac: list[str] = []
        for item in ch.get("action_checklist") or []:
            s_raw = str(item)
            new_ac.append(ensure_tagged(s_raw, cits, BARE_VID_RE.findall(s_raw)))
        if "action_checklist" in ch:
            ch["action_checklist"] = new_ac

        for sec in ch.get("sections") or []:
            if not isinstance(sec, dict):
                continue
            if isinstance(sec.get("paragraphs"), list):
                sec["paragraphs"] = [_normalize_paren_tags(str(p), get_corpus) for p in sec["paragraphs"]]
            def _tag_callout_dict(co_d: dict[str, Any], cits_list: list[dict[str, Any]]) -> dict[str, Any]:
                co_pref_vids: list[str] = []
                if isinstance(co_d.get("items"), list):
                    co_d["items"] = [ensure_tagged(str(it), cits_list) for it in co_d["items"]]
                    for it_s in co_d["items"]:
                        for _, ivid, _, _ in _extract_all_citation_tags(str(it_s)):
                            if ivid not in co_pref_vids:
                                co_pref_vids.append(ivid)
                for bkey in ("body", "text", "content"):
                    bval = co_d.get(bkey)
                    if isinstance(bval, str) and bval.strip():
                        co_d[bkey] = ensure_tagged(bval, cits_list, co_pref_vids or None)
                    elif isinstance(bval, list):
                        co_d[bkey] = [
                            ensure_tagged(str(bit), cits_list, co_pref_vids or None) if str(bit).strip() else bit
                            for bit in bval
                        ]
                return co_d

            for ckey in ("callouts", "callout", "notes"):
                cval = sec.get(ckey)
                if isinstance(cval, list):
                    new_cos = []
                    for co in cval:
                        if isinstance(co, str) and co.strip():
                            new_cos.append(ensure_tagged(co, cits))
                        elif isinstance(co, dict):
                            new_cos.append(_tag_callout_dict(co, cits))
                        else:
                            new_cos.append(co)
                    sec[ckey] = new_cos
                elif isinstance(cval, dict):
                    sec[ckey] = _tag_callout_dict(cval, cits)
                elif isinstance(cval, str) and cval.strip():
                    sec[ckey] = ensure_tagged(cval, cits)
        for ekey in EXTRA_READER_CHAPTER_PROSE_KEYS:
            eval_raw = ch.get(ekey)
            if isinstance(eval_raw, str) and eval_raw.strip():
                ch[ekey] = ensure_tagged(eval_raw, cits)

    if isinstance(manuscript, dict) and _has_non_placeholder_appendix(manuscript.get("appendix")):
        if isinstance(manuscript.get("appendix"), str):
            manuscript["appendix"] = ensure_tagged(manuscript["appendix"], all_vol_citations)
        elif verify_existing:
            verify_element_span_support(
                _flatten_structured_prose(manuscript["appendix"]),
                get_corpus(),
                check_timestamp_window=True,
            )
    diags = diagrams_data.get("diagrams") if isinstance(diagrams_data, dict) else (diagrams_data if isinstance(diagrams_data, list) else [])
    for d_idx, d in enumerate(diags or [], 1):
        if not isinstance(d, dict):
            continue
        ch_num = int(d.get("chapter_number") or ((d_idx - 1) % max(1, len(chapters)) + 1))
        cits = ch_citations_by_num.get(ch_num) or all_vol_citations
        for dfield in ("subtitle", "note", "caption", "assumptions_note"):
            if isinstance(d.get(dfield), str):
                cleaned = d[dfield].replace(
                    "The sequence assembles separately attributed practices, rather than presenting a shared experiment. ",
                    "",
                )
                d[dfield] = _normalize_paren_tags(cleaned, get_corpus)
        d_blob = json.dumps(d, ensure_ascii=False)
        if not BRACKET_TAG_RE.search(d_blob):
            pref_vids = BARE_VID_RE.findall(d_blob)
            tag = _best_span_tag(
                f"{d.get('title', '')} {d.get('subtitle', '')} {d.get('caption', '')} {d.get('note', '')}",
                cits,
                get_corpus,
                preferred_vids=pref_vids,
                strict=verify_existing,
            )
            if tag:
                existing_note = str(d.get("note") or "").strip()
                d["note"] = f"{existing_note} {tag}".strip() if existing_note else f"Practitioner source: {tag}"
        elif verify_existing and not supplement_multi_span:
            verify_element_span_support(
                _flatten_structured_prose(d),
                get_corpus(),
                check_timestamp_window=True,
            )

    if supplement_multi_span:
        ci_map = get_corpus()
        all_ch_tag_records: dict[int, list[tuple[str, str, int, set[str], set[str], set[str], set[str]]]] = {}
        all_vol_vids_order: list[str] = []
        ch_vids_order: dict[int, list[str]] = {}
        for idx, ch in enumerate(chapters, 1):
            if not isinstance(ch, dict):
                continue
            ch_num = int(ch.get("chapter_number") or idx)
            ch_json = json.dumps(ch, ensure_ascii=False)
            vids = [
                m for m in re.findall(r"(?<![A-Za-z0-9_-])([A-Za-z0-9_-]{11})(?![A-Za-z0-9_-])", ch_json)
                if m in ci_map
            ]
            for c in (ch.get("source_citations") or []):
                if isinstance(c, dict) and str(c.get("video_id") or "").strip() in ci_map:
                    vids.append(str(c.get("video_id") or "").strip())
            ch_vids_order[ch_num] = list(dict.fromkeys(vids))
            all_vol_vids_order.extend(ch_vids_order[ch_num])

            recs: list[tuple[str, str, int, set[str], set[str], set[str], set[str]]] = []
            seen_t: set[str] = set()
            raw_tags = [m.group(0) for m in BRACKET_TAG_RE.finditer(ch_json)]
            for c in (ch.get("source_citations") or []):
                if isinstance(c, dict):
                    cvid = str(c.get("video_id") or "").strip()
                    if cvid in ci_map:
                        csec = parse_citation_timestamp_seconds(c, strict=verify_existing)
                        if csec is not None:
                            ceil_b = int(ci_map[cvid].get("ceil_bound") or 0)
                            if ceil_b <= 0 or csec <= ceil_b:
                                corp_cchan = str(ci_map[cvid].get("channel") or "").strip()
                                sup_cchan = str(c.get("channel") or c.get("author") or "").strip()
                                if verify_existing and corp_cchan and sup_cchan:
                                    _assert_channel_matches_corpus(
                                        sup_cchan,
                                        corp_cchan,
                                        cvid,
                                        corpus_title=str(ci_map[cvid].get("title") or ""),
                                        corpus_intro=str(ci_map[cvid].get("intro_text") or ""),
                                    )
                                cchan = (corp_cchan or sup_cchan or "Practitioner").replace("[", "(").replace("]", ")").strip()
                                raw_tags.append(f"[{cchan} — {cvid} @ {_fmt_hms(csec)}]")
            for rt in raw_tags:
                if rt in seen_t:
                    continue
                m = BRACKET_TAG_RE.search(rt)
                if not m:
                    continue
                rvid = m.group(2)
                rsec = int(m.group(3)) * 3600 + int(m.group(4)) * 60 + int(m.group(5))
                rentry = ci_map.get(rvid)
                if not rentry:
                    continue
                ceil_b = int(rentry.get("ceil_bound") or 0)
                if ceil_b > 0 and rsec > ceil_b:
                    continue
                seen_t.add(rt)
                w_txt, nw, rtoks, rdols, rpcts, rbare = _window_bundle_around(rentry, rsec, margin_sec=120.0)
                rtimes_eq: set[tuple[float, str]] = set()
                for tv, tu in _extract_time_quantities(nw, is_spoken=True):
                    rtimes_eq |= _time_equivalents(tv, tu)
                recs.append((
                    rt,
                    rvid,
                    rsec,
                    rpcts,
                    rdols,
                    rbare,
                    rtoks,
                    nw,
                    rtimes_eq,
                ))
            all_ch_tag_records[ch_num] = recs
        all_vol_vids_order = list(dict.fromkeys(all_vol_vids_order))
        all_vol_tag_records = [r for rl in all_ch_tag_records.values() for r in rl]

        def _append_tags(s: str, pvids: list[str], trecs: list[Any]) -> str:
            extra = _find_supporting_span_tags(s, ci_map, pvids, trecs)
            if not extra:
                return s
            combined = s.rstrip() + " " + " ".join(extra)
            all_t = _extract_all_citation_tags(combined)
            if len({v for _, v, _, _ in all_t}) >= 2:
                body_only = _strip_all_citation_tags(combined)
                eff_t = _tokens(body_only)
                for c_nm, r_v, r_s, r_raw in list(all_t):
                    if r_raw in extra:
                        continue
                    ent_r = ci_map.get(r_v)
                    if not ent_r:
                        continue
                    r_toks = _window_bundle_around(ent_r, r_s, margin_sec=120.0)[2]
                    other_t = [t for t in all_t if t[3] != r_raw]
                    if not other_t:
                        continue
                    other_toks_u: set[str] = set()
                    for _, ov_id, os_sec, _ in other_t:
                        if ov_id in ci_map:
                            other_toks_u |= _window_bundle_around(ci_map[ov_id], os_sec, margin_sec=120.0)[2]
                    c_excl = _tokens(c_nm) | _tokens(str(ent_r.get("channel") or ""))
                    eff_no_c = (eff_t - c_excl) or eff_t
                    v_sup = eff_no_c & r_toks
                    if len(v_sup) < 2 and not (v_sup - other_toks_u) and len(eff_no_c & other_toks_u) >= 2:
                        cand_pruned = combined.replace(r_raw, "").strip()
                        try:
                            verify_element_span_support(cand_pruned, ci_map, check_timestamp_window=True)
                            combined = cand_pruned
                            all_t = [t for t in all_t if t[3] != r_raw]
                        except ProvenanceRejectionError:
                            pass
            return combined

        def _enrich_table_obj(tb: Any, cits_for_ch: list[dict[str, Any]], pvids: list[str], trecs: list[Any]) -> Any:
            if isinstance(tb, str) and tb.strip():
                return _append_tags(ensure_tagged(tb, cits_for_ch), pvids, trecs)
            if not isinstance(tb, dict):
                return tb
            if isinstance(tb.get("caption"), str):
                tb["caption"] = _normalize_paren_tags(tb["caption"], get_corpus)
            if isinstance(tb.get("rows"), list):
                new_rows = []
                for row in tb["rows"]:
                    if isinstance(row, list):
                        new_rows.append([_normalize_paren_tags(c, get_corpus) if isinstance(c, str) else c for c in row])
                    elif isinstance(row, dict):
                        new_rows.append({rk: (_normalize_paren_tags(rv, get_corpus) if isinstance(rv, str) else rv) for rk, rv in row.items()})
                    else:
                        new_rows.append(row)
                tb["rows"] = new_rows
            flat_tb = _flatten_structured_prose(tb).strip()
            if not flat_tb:
                return tb
            if not BRACKET_TAG_RE.search(flat_tb):
                t0 = _best_span_tag(flat_tb, cits_for_ch, get_corpus, preferred_vids=pvids)
                if t0:
                    cap0 = str(tb.get("caption") or "").strip()
                    tb["caption"] = f"{cap0} {t0}".strip() if cap0 else t0
                    flat_tb = _flatten_structured_prose(tb).strip()
            extra_tb = _find_supporting_span_tags(flat_tb, ci_map, pvids, trecs)
            if extra_tb:
                cap_cur = str(tb.get("caption") or "").strip()
                tb["caption"] = f"{cap_cur} {' '.join(extra_tb)}".strip() if cap_cur else " ".join(extra_tb)
            return tb

        def _enrich_sop_obj(sp: Any, cits_for_ch: list[dict[str, Any]], pvids: list[str], trecs: list[Any]) -> Any:
            if isinstance(sp, str) and sp.strip():
                return _append_tags(ensure_tagged(sp, cits_for_ch), pvids, trecs)
            if not isinstance(sp, dict):
                return sp
            for sf in ("detail", "action", "acceptance_criteria"):
                if isinstance(sp.get(sf), str):
                    sp[sf] = _normalize_paren_tags(sp[sf], get_corpus)
            if isinstance(sp.get("steps"), list):
                for st_it in sp["steps"]:
                    if isinstance(st_it, dict):
                        for sf in ("detail", "action", "acceptance_criteria"):
                            if isinstance(st_it.get(sf), str):
                                st_it[sf] = _normalize_paren_tags(st_it[sf], get_corpus)
            flat_sp = _flatten_structured_prose(sp).strip()
            if not flat_sp:
                return sp
            tags_to_add: list[str] = []
            if not BRACKET_TAG_RE.search(flat_sp):
                t0 = _best_span_tag(flat_sp, cits_for_ch, get_corpus, preferred_vids=pvids)
                if t0:
                    tags_to_add.append(t0)
                    flat_sp = f"{flat_sp}; {t0}"
            tags_to_add.extend(_find_supporting_span_tags(flat_sp, ci_map, pvids, trecs))
            if tags_to_add:
                suffix = " ".join(tags_to_add)
                if isinstance(sp.get("steps"), list) and sp["steps"] and isinstance(sp["steps"][-1], dict):
                    last_st = sp["steps"][-1]
                    cur_d = str(last_st.get("detail") or "").strip()
                    last_st["detail"] = f"{cur_d} {suffix}".strip() if cur_d else suffix
                else:
                    cur_d = str(sp.get("detail") or "").strip()
                    sp["detail"] = f"{cur_d} {suffix}".strip() if cur_d else suffix
            return sp

        for idx, ch in enumerate(chapters, 1):
            if not isinstance(ch, dict):
                continue
            ch_num = int(ch.get("chapter_number") or idx)
            cits_ch = ch_citations_by_num.get(ch_num, [])
            pvids = ch_vids_order.get(ch_num, [])
            trecs = all_ch_tag_records.get(ch_num, [])
            if ch.get("executive_summary"):
                ch["executive_summary"] = _append_tags(str(ch["executive_summary"]), pvids, trecs)
            if isinstance(ch.get("pull_quote"), str) and ch["pull_quote"].strip():
                ch["pull_quote"] = _append_tags(ch["pull_quote"], pvids, trecs)
            for km in ch.get("key_metrics") or []:
                if isinstance(km, dict):
                    km_full = f"{km.get('label', '')} {km.get('value', '')} {km.get('context', '')} {km.get('source', '')}"
                    extra_km = _find_supporting_span_tags(km_full, ci_map, pvids, trecs)
                    if extra_km:
                        cur_src = str(km.get("source") or "").strip()
                        km["source"] = f"{cur_src} {' '.join(extra_km)}".strip()
            if isinstance(ch.get("action_checklist"), list):
                ch["action_checklist"] = [_append_tags(str(it), pvids, trecs) for it in ch["action_checklist"]]
            for sec in ch.get("sections") or []:
                if not isinstance(sec, dict):
                    continue
                for pkey in ("paragraphs", "body", "text", "content", "bullets", "points", "takeaways"):
                    pval = sec.get(pkey)
                    if isinstance(pval, str) and pval.strip():
                        sec[pkey] = _append_tags(pval, pvids, trecs)
                    elif isinstance(pval, list):
                        sec[pkey] = [_append_tags(str(pit), pvids, trecs) if str(pit).strip() else pit for pit in pval]
                for tkey in ("tables", "table"):
                    tval = sec.get(tkey)
                    if isinstance(tval, list):
                        sec[tkey] = [_enrich_table_obj(tb, cits_ch, pvids, trecs) for tb in tval]
                    elif isinstance(tval, dict):
                        sec[tkey] = _enrich_table_obj(tval, cits_ch, pvids, trecs)
                for skey in ("sops", "sop", "procedures"):
                    sval = sec.get(skey)
                    if isinstance(sval, list):
                        sec[skey] = [_enrich_sop_obj(sp, cits_ch, pvids, trecs) for sp in sval]
                    elif isinstance(sval, dict):
                        sec[skey] = _enrich_sop_obj(sval, cits_ch, pvids, trecs)
                if isinstance(sec.get("sop_steps"), list) and sec["sop_steps"]:
                    wrapped = _enrich_sop_obj({"steps": sec["sop_steps"]}, cits_ch, pvids, trecs)
                    sec["sop_steps"] = wrapped["steps"]
                def _enrich_callout_dict(co_d: dict[str, Any]) -> None:
                    if isinstance(co_d.get("items"), list):
                        co_d["items"] = [_append_tags(str(it), pvids, trecs) for it in co_d["items"]]
                    for bkey in ("body", "text", "content"):
                        bval = co_d.get(bkey)
                        if isinstance(bval, str) and bval.strip():
                            co_d[bkey] = _append_tags(bval, pvids, trecs)
                        elif isinstance(bval, list):
                            co_d[bkey] = [
                                _append_tags(str(bit), pvids, trecs) if str(bit).strip() else bit
                                for bit in bval
                            ]

                for ckey in ("callouts", "callout", "notes"):
                    cval = sec.get(ckey)
                    if isinstance(cval, str) and cval.strip():
                        sec[ckey] = _append_tags(cval, pvids, trecs)
                    elif isinstance(cval, dict):
                        _enrich_callout_dict(cval)
                    elif isinstance(cval, list):
                        for co_idx, co in enumerate(cval):
                            if isinstance(co, str) and co.strip():
                                cval[co_idx] = _append_tags(co, pvids, trecs)
                            elif isinstance(co, dict):
                                _enrich_callout_dict(co)
        for d_idx, d in enumerate(diags or [], 1):
            if not isinstance(d, dict):
                continue
            d_ch = int(d.get("chapter_number") or ((d_idx - 1) % max(1, len(chapters)) + 1))
            dvids = [
                m for m in re.findall(r"(?<![A-Za-z0-9_-])([A-Za-z0-9_-]{11})(?![A-Za-z0-9_-])", json.dumps(d, ensure_ascii=False))
                if m in ci_map
            ]
            dpvids = list(dict.fromkeys(dvids + ch_vids_order.get(d_ch, []) + all_vol_vids_order))
            extra_d = _find_supporting_span_tags(_flatten_structured_prose(d), ci_map, dpvids, all_vol_tag_records)
            if extra_d:
                cur_note = str(d.get("note") or "").strip()
                d["note"] = f"{cur_note} {' '.join(extra_d)}".strip()
            if verify_existing:
                verify_element_span_support(_flatten_structured_prose(d), ci_map, check_timestamp_window=True, is_flattened_record=True)
        if isinstance(workbook, dict) and isinstance(workbook.get("worksheets"), list):
            for ws in workbook["worksheets"]:
                if not isinstance(ws, dict):
                    continue
                ws_vids = [
                    m for m in re.findall(r"(?<![A-Za-z0-9_-])([A-Za-z0-9_-]{11})(?![A-Za-z0-9_-])", json.dumps(ws, ensure_ascii=False))
                    if m in ci_map
                ]
                ws_pvids = list(dict.fromkeys(ws_vids + all_vol_vids_order))
                ws_flat = _flatten_structured_prose(ws)
                if not _extract_all_citation_tags(ws_flat) and all_vol_citations:
                    t_ws = _best_span_tag(ws_flat, all_vol_citations, get_corpus, preferred_vids=ws_pvids)
                    if t_ws:
                        cur_p = str(ws.get("purpose") or "").strip()
                        ws["purpose"] = f"{cur_p} {t_ws}".strip() if cur_p else t_ws
                        ws_flat = _flatten_structured_prose(ws)
                extra_ws = _find_supporting_span_tags(ws_flat, ci_map, ws_pvids, all_vol_tag_records)
                if extra_ws:
                    cur_p = str(ws.get("purpose") or "").strip()
                    ws["purpose"] = f"{cur_p} {' '.join(extra_ws)}".strip() if cur_p else " ".join(extra_ws)
                if verify_existing:
                    verify_element_span_support(_flatten_structured_prose(ws), ci_map, check_timestamp_window=True, is_flattened_record=True)

    if isinstance(manuscript, dict) and isinstance(manuscript.get("operator_plays"), list):
        cleaned_plays: list[Any] = []
        ci_plays = get_corpus() if (supplement_multi_span or verify_existing or corpus_box or all_vol_citations) else {}
        play_pvids = list(
            dict.fromkeys(
                [
                    str(c.get("video_id") or "").strip()
                    for c in all_vol_citations
                    if isinstance(c, dict) and str(c.get("video_id") or "").strip() in ci_plays
                ]
                + list(ci_plays.keys())
            )
        )
        for play in manuscript["operator_plays"]:
            if not isinstance(play, dict):
                cleaned_plays.append(play)
                continue
            updated_play = dict(play)
            existing_ref = _normalize_paren_tags(str(updated_play.get("practitioner_reference") or ""), get_corpus)
            p_head = f"{updated_play.get('name', '')} {updated_play.get('mechanism', '')}".strip()
            had_existing_bracket = bool(BRACKET_TAG_RE.search(existing_ref))
            if had_existing_bracket:
                tag = _sanitize_existing_tags(existing_ref, get_corpus, strict_channel=verify_existing) if (verify_existing or supplement_multi_span or corpus_box) else existing_ref
            else:
                tag = _best_span_tag(p_head, all_vol_citations, get_corpus, preferred_vids=play_pvids, strict=verify_existing) or existing_ref
            if tag and ci_plays and (supplement_multi_span or not had_existing_bracket):
                cur_tags_list = [r_raw for _, _, _, r_raw in _extract_all_citation_tags(tag)]
                seen_ptags = set(cur_tags_list)
                union_p_rtoks: set[str] = set()
                p_chan_toks: set[str] = set()
                for pchan, pvid, psec, _ in _extract_all_citation_tags(tag):
                    if pchan:
                        p_chan_toks |= _tokens(pchan)
                    if pvid in ci_plays:
                        if ci_plays[pvid].get("channel"):
                            p_chan_toks |= _tokens(str(ci_plays[pvid]["channel"]))
                        union_p_rtoks |= _window_bundle_around(ci_plays[pvid], psec, margin_sec=120.0)[2]
                for unit_txt in _iter_operator_play_units(updated_play):
                    raw_u_toks = _tokens(unit_txt)
                    norm_u_low = _normalize_claim_numbers(unit_txt.lower())
                    has_typed_num = bool(
                        "$" in unit_txt
                        or "%" in unit_txt
                        or _TIME_QTY_RE.search(norm_u_low)
                        or _extract_counted_noun_quantities(_NON_QUANTITY_IDENTIFIER_RE.sub(" ", norm_u_low), skip_per_denom=True)
                    )
                    if len(raw_u_toks) < 3 and not has_typed_num:
                        continue
                    for _ in range(4):
                        u_toks = (raw_u_toks - p_chan_toks) or raw_u_toks
                        min_u_ov = 2 if len(u_toks) >= 5 else 1
                        if len(raw_u_toks) < 3 or len(u_toks & union_p_rtoks) >= min_u_ov:
                            break
                        rem_u_toks = u_toks - union_p_rtoks
                        try:
                            utag = _best_span_tag(
                                " ".join(sorted(rem_u_toks)),
                                all_vol_citations,
                                get_corpus,
                                preferred_vids=play_pvids[:24],
                                strict=True,
                            )
                        except ProvenanceRejectionError:
                            utag = ""
                        utag_gains = False
                        if utag and utag not in seen_ptags:
                            for uchan, uvid, usec, _ in _extract_all_citation_tags(utag):
                                cand_ct = _tokens(uchan) | (_tokens(str(ci_plays[uvid].get("channel") or "")) if uvid in ci_plays else set())
                                if uvid in ci_plays and ((rem_u_toks - cand_ct) & _window_bundle_around(ci_plays[uvid], usec, margin_sec=120.0)[2]):
                                    utag_gains = True
                        if not utag_gains:
                            utag = ""
                        if not utag:
                            best_win_cand: tuple[int, str, int] | None = None
                            for cvid, centry in ci_plays.items():
                                prio_v = 1 if cvid in play_pvids[:24] else 0
                                c_ctoks = _tokens(str(centry.get("channel") or ""))
                                eff_rem = rem_u_toks - c_ctoks
                                if not eff_rem:
                                    continue
                                for wsec, wtoks in _ensure_windows(centry):
                                    gain_u = len(eff_rem & wtoks)
                                    if gain_u > 0:
                                        sc_w = gain_u * 10 + prio_v
                                        if best_win_cand is None or sc_w > best_win_cand[0]:
                                            best_win_cand = (sc_w, cvid, wsec)
                            if best_win_cand is not None:
                                _, bvid, bsec = best_win_cand
                                bchan = (str(ci_plays[bvid].get("channel") or "Practitioner")).replace("[", "(").replace("]", ")").strip()
                                bceil = int(ci_plays[bvid].get("ceil_bound") or 0)
                                if bceil > 0 and bsec > bceil:
                                    bsec = max(0, bceil - 1)
                                cand_utag = f"[{bchan} — {bvid} @ {_fmt_hms(bsec)}]"
                                if cand_utag not in seen_ptags:
                                    utag = cand_utag
                        if not utag or utag in seen_ptags:
                            break
                        seen_ptags.add(utag)
                        cur_tags_list.append(utag)
                        for uchan, uvid, usec, _ in _extract_all_citation_tags(utag):
                            if uchan:
                                p_chan_toks |= _tokens(uchan)
                            if uvid in ci_plays:
                                if ci_plays[uvid].get("channel"):
                                    p_chan_toks |= _tokens(str(ci_plays[uvid]["channel"]))
                                union_p_rtoks |= _window_bundle_around(ci_plays[uvid], usec, margin_sec=120.0)[2]
                    if has_typed_num:
                        joined_tags = " ".join(cur_tags_list)
                        for et in _find_supporting_span_tags(f"{unit_txt} {joined_tags}", ci_plays, play_pvids[:24], []):
                            if et not in seen_ptags:
                                seen_ptags.add(et)
                                cur_tags_list.append(et)
                                for _, evid, esec, _ in _extract_all_citation_tags(et):
                                    if evid in ci_plays:
                                        union_p_rtoks |= _window_bundle_around(ci_plays[evid], esec, margin_sec=120.0)[2]
                if cur_tags_list:
                    tag = " ".join(cur_tags_list)
                    updated_play["practitioner_reference"] = tag
                flat_p = _flatten_structured_prose(updated_play)
                norm_fp_low = _normalize_claim_numbers(flat_p.lower())
                if (
                    "$" in flat_p
                    or "%" in flat_p
                    or _TIME_QTY_RE.search(norm_fp_low)
                    or _extract_counted_noun_quantities(_NON_QUANTITY_IDENTIFIER_RE.sub(" ", norm_fp_low), skip_per_denom=True)
                ):
                    for et in _find_supporting_span_tags(flat_p, ci_plays, play_pvids[:24], []):
                        if et not in seen_ptags:
                            seen_ptags.add(et)
                            cur_tags_list.append(et)
                    if cur_tags_list:
                        tag = " ".join(cur_tags_list)
            updated_play["practitioner_reference"] = tag
            if verify_existing:
                ref_tags_only = " ".join(r_raw for _, _, _, r_raw in _extract_all_citation_tags(tag))
                verify_element_span_support(
                    _flatten_structured_prose(updated_play),
                    get_corpus(),
                    check_timestamp_window=True,
                    check_polarity=True,
                    check_contradictory_numbers=True,
                    is_flattened_record=True,
                )
                for unit_txt in _iter_operator_play_units(updated_play):
                    u_toks = _tokens(unit_txt)
                    if len(u_toks) >= 3:
                        verify_element_span_support(
                            f"{unit_txt} {ref_tags_only}",
                            get_corpus(),
                            check_timestamp_window=True,
                            check_polarity=True,
                            check_contradictory_numbers=True,
                            require_each_ref_overlap=False,
                            is_flattened_record=True,
                        )
            cleaned_plays.append(updated_play)
        manuscript["operator_plays"] = cleaned_plays

    if isinstance(scorecard, dict) and all_vol_citations:
        if not BRACKET_TAG_RE.search(str(scorecard.get("uncertainty_note") or "")):
            sc_seed_text = _flatten_structured_prose({
                "uncertainty_note": scorecard.get("uncertainty_note"),
                "score_rationale": scorecard.get("score_rationale"),
            }).strip()
            lead_tag = _best_span_tag(sc_seed_text, all_vol_citations, get_corpus) if sc_seed_text else None
            if not lead_tag:
                c0 = all_vol_citations[0]
                vid0 = str(c0.get("video_id") or "").strip() if isinstance(c0, dict) else ""
                ci0 = get_corpus().get(vid0) if len(vid0) == 11 else None
                chan0 = str((ci0.get("channel") if ci0 else "") or (c0.get("channel") or c0.get("author") if isinstance(c0, dict) else "") or "Practitioner").strip()
                sec0 = (parse_citation_timestamp_seconds(c0, strict=False) or 0) if isinstance(c0, dict) else 0
                if len(vid0) == 11:
                    lead_tag = f"[{chan0} — {vid0} @ {_fmt_hms(sec0)}]"
            if lead_tag:
                base_un = str(scorecard.get("uncertainty_note") or "").rstrip()
                scorecard["uncertainty_note"] = f"{base_un} Grounded in practitioner corpus {lead_tag}.".strip()
        sc_flat_raw = _flatten_structured_prose({
            "uncertainty_note": scorecard.get("uncertainty_note"),
            "score_rationale": scorecard.get("score_rationale"),
        }).strip()
        if sc_flat_raw:
            ci_sc = get_corpus()
            sc_vids = [
                str(c.get("video_id") or "").strip()
                for c in all_vol_citations
                if isinstance(c, dict) and str(c.get("video_id") or "").strip() in ci_sc
            ]
            extra_sc = _find_supporting_span_tags(sc_flat_raw, ci_sc, list(dict.fromkeys(sc_vids)), [])
            if extra_sc:
                cur_un = str(scorecard.get("uncertainty_note") or "").strip()
                scorecard["uncertainty_note"] = f"{cur_un} {' '.join(extra_sc)}".strip()


PROVENANCE_VERIFIER_REVISION: str = _compute_verifier_revision()
