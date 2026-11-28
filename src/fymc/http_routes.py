"""HTTP adapters for the local FYMC publishing workspace."""
from __future__ import annotations

import hashlib
import os
import stat as stat_mod
import threading
import zipfile
from pathlib import Path

from . import WORKFLOW_STAGES, resolve_volume_slug
from .volume_registry import get_published_volume_ids, get_volume_spec, get_volume_spec_by_candidate
from .brand_and_catalog import (EDITABLE_CHAPTER_FIELDS, VOLUME_SLUG,
                                CorruptStoreError, _resolve_contained,
                                load_publishing_state,
                                record_newsletter_signup, sync_publishing_store,
                                update_chapter_content, update_graphic_review,
                                update_publishing_settings)
from .cover_and_mockups import MOCKUP_SPECS, render_cover_or_mockup_svg
from .design_concepts import get_all_concepts, render_scorecard_svg
from .diagrams_engine import render_diagram_svg
import html as html_mod
import json
import re
from .exporters import (EXPORT_RENDERER_REVISION, YT_VIDEO_ID_RE,
                        _canonical_youtube_url, _extract_citation_ts_fields,
                        _fmt_citation_hms, compute_export_inputs_sha256,
                        export_concept_package, project_chapter_for_reader,
                        render_fymc_bundle_zip_bytes, render_fymc_epub_bytes,
                        render_fymc_pdf_bytes)
from .provenance_normalizer import (PROVENANCE_VERIFIER_REVISION,
                                    compute_claim_records_ledger_sha256,
                                    compute_provenance_content_digest,
                                    compute_volume_corpus_sha256)
from .interior_templates import INTERIOR_TEMPLATES, render_interior_page_html
from .qa_validator import run_full_qa_suite
from .scorecard_engine import build_29_candidate_pipeline

ROOT = Path(__file__).resolve().parent.parent.parent
STATIC_STUDIO = ROOT / "src" / "static" / "studio.html"
STATIC_SITE = ROOT / "src" / "static" / "site.html"
METHODOLOGY = (
    "100-point Money-to-Manpower Score across Revenue Potential (25), "
    "Profit Margin Potential (25), Team Efficiency (20), "
    "Startup Accessibility (15), and Automation Potential (15)"
)


def _store_revision(root_dir):
    root_res = Path(root_dir).resolve()
    publishing = _resolve_contained(root_res, root_res / "publishing")
    pub_str = str(publishing)
    digest = hashlib.sha256()
    seen_dirs: set[tuple[int, int]] = set()
    files_to_hash: list[tuple[str, str, os.stat_result]] = []
    stack = [pub_str]
    while stack:
        cur = stack.pop()
        try:
            dir_st = os.stat(cur)
        except OSError:
            continue
        dir_key = (dir_st.st_dev, dir_st.st_ino)
        if dir_key in seen_dirs:
            continue
        seen_dirs.add(dir_key)
        try:
            with os.scandir(cur) as it:
                entries = list(it)
        except OSError:
            continue
        for entry in entries:
            full = entry.path
            try:
                is_sym = entry.is_symlink()
            except OSError:
                continue
            if is_sym:
                _resolve_contained(root_res, Path(full))
            try:
                st = os.stat(full) if is_sym else entry.stat(follow_symlinks=False)
            except OSError:
                continue
            mode = st.st_mode
            if stat_mod.S_ISDIR(mode):
                stack.append(full)
            elif stat_mod.S_ISREG(mode):
                rel = full[len(pub_str) + 1:]
                files_to_hash.append((rel, full, st))
    files_to_hash.sort(key=lambda item: item[0])
    for rel, full, st in files_to_hash:
        digest.update(f"{rel}\0{st.st_mtime_ns}\0{st.st_size}\n".encode())
        if st.st_size <= 65536:
            try:
                with open(full, "rb") as fh:
                    digest.update(hashlib.sha256(fh.read()).digest())
            except OSError:
                continue
    return digest.hexdigest()


def _load_cached_publishing_state(state, root_dir: Path, vol_slug: str) -> dict:
    from copy import copy
    rev = _store_revision(root_dir)
    cache = getattr(state, "_fymc_pub_cache", None)
    key = (str(root_dir.resolve()), rev)
    if isinstance(cache, tuple) and len(cache) == 2 and cache[0] == key:
        base_pub = cache[1]
        if vol_slug in base_pub.get("volumes", {}):
            out = copy(base_pub)
            out["active_volume_id"] = vol_slug
            out["volume"] = base_pub["volumes"][vol_slug]
            return out
    pub = load_publishing_state(root_dir, volume_id=vol_slug)
    state._fymc_pub_cache = (key, pub)
    return pub


def is_fymc_route(path: str) -> bool:
    return path in ("/studio", "/site", "/robots.txt", "/sitemap.xml") or path.startswith("/api/fymc/")


def _norm_concept(val, default="concept_b"):
    val = default if val is None or val == "" else val
    aliases = {"a": "concept_a", "b": "concept_b", "c": "concept_c",
               "concept_a": "concept_a", "concept_b": "concept_b", "concept_c": "concept_c"}
    if not isinstance(val, str) or val not in aliases:
        raise ValueError("Invalid concept_id")
    return aliases[val]


def _candidates(pub):
    pipeline = pub.get("pipeline_29_candidates", {})
    candidates = pipeline.get("candidates") if isinstance(pipeline, dict) else pipeline
    return candidates if isinstance(candidates, list) and candidates else build_29_candidate_pipeline()


def _candidate_summary(candidate):
    for key in ("description", "summary"):
        if isinstance(candidate.get(key), str) and candidate[key]:
            return candidate[key]
    economics = candidate.get("economics", {})
    return " ".join(str(economics[key]) for key in ("revenue_basis", "estimate_status")
                    if economics.get(key))


def _enrich_volume_meta_with_scorecard(meta: dict, sc: dict | None, spec: dict | None = None) -> dict:
    out = dict(meta)
    if isinstance(sc, dict):
        if sc.get("total_score") is not None:
            out.setdefault("composite_score", sc["total_score"])
            out["total_score"] = sc["total_score"]
        if isinstance(sc.get("scores"), dict):
            out["scores"] = dict(sc["scores"])
        for k in ("rank", "tier_label", "uncertainty_band", "evidence_confidence"):
            if sc.get(k) is not None:
                out[k] = sc[k]
        econ = sc.get("economics") if isinstance(sc.get("economics"), dict) else {}
        scen = sc.get("scenarios") if isinstance(sc.get("scenarios"), dict) else {}
        base = (scen.get("base_case") or scen.get("base")) if isinstance(scen, dict) else {}
        team = econ.get("typical_team_size") if isinstance(econ.get("typical_team_size"), dict) else {}
        if econ.get("startup_capital_range"):
            out["startup_capital_range"] = econ["startup_capital_range"]
        if econ.get("time_to_first_deal"):
            out["time_to_first_deal"] = econ["time_to_first_deal"]
        if econ.get("retained_share") is not None:
            out["retained_share"] = econ["retained_share"]
        if econ.get("retained_profit_margin_range"):
            out["retained_profit_margin_range"] = econ["retained_profit_margin_range"]
        if team:
            out["team_size"] = dict(team)
        if isinstance(base, dict) and base:
            out["base_case"] = dict(base)
    if spec and isinstance(spec.get("site_ui"), dict):
        out.setdefault("site_ui", spec["site_ui"])
    return out


def _trusted_public_origin(handler=None) -> str:
    env_origin = str(os.environ.get("FYMC_PUBLIC_ORIGIN", "") or "").strip().rstrip("/")
    if re.fullmatch(r"https?://[A-Za-z0-9.-]+(?::\d{1,5})?", env_origin):
        return env_origin
    srv = getattr(handler, "server", None)
    addr = getattr(srv, "server_address", None)
    if isinstance(addr, tuple) and len(addr) >= 2 and isinstance(addr[1], int) and addr[1] > 0:
        host = str(addr[0] or "127.0.0.1")
        if host in ("0.0.0.0", "::", ""):
            host = "127.0.0.1"
        return f"http://{host}:{addr[1]}"
    return "http://127.0.0.1:8765"


def _build_site_structured_data_blocks(origin: str, pub: dict) -> tuple[dict, dict]:
    brand = pub.get("brand_system") if isinstance(pub, dict) else {}
    pricing = (brand.get("pricing_hypotheses") if isinstance(brand, dict) else None) or {}
    gates = (brand.get("gates") if isinstance(brand, dict) else None) or {}
    avail = "https://schema.org/InStock" if gates.get("paid_sales_approved") else "https://schema.org/PreOrder"
    tier_order = (
        ("digital_playbook", "Digital Playbook Edition (PDF + EPUB 3.0)", 29),
        ("print_paperback", "6x9 Print Paperback Edition", 34),
        ("operator_bundle", "Complete Operator Bundle (Print + Digital + 6-Worksheet Workbook)", 79),
        ("founder_collection", "5-Volume Flagship Playbook Collection (Vols. 001-005)", 249),
        ("club_membership", "FYMC Annual Charter Membership", 290),
        ("club_membership_monthly", "FYMC Monthly Membership", 39),
    )
    offers = []
    for tid, fallback_label, fallback_price in tier_order:
        tcfg = pricing.get(tid) if isinstance(pricing.get(tid), dict) else {}
        raw_p = tcfg.get("test_price_usd", fallback_price)
        price_num = float(raw_p) if isinstance(raw_p, (int, float)) and not isinstance(raw_p, bool) else float(fallback_price)
        offer = {
            "@type": "Offer",
            "sku": tcfg.get("provider_plan_key") or tid,
            "name": str(tcfg.get("label") or fallback_label),
            "price": f"{price_num:.2f}",
            "priceCurrency": "USD",
            "availability": avail,
        }
        if tcfg.get("billing_period") in ("year", "month"):
            offer["priceSpecification"] = {
                "@type": "UnitPriceSpecification",
                "price": f"{price_num:.2f}",
                "priceCurrency": "USD",
                "referenceQuantity": {
                    "@type": "QuantitativeValue",
                    "value": int(tcfg.get("interval_count") or 1),
                    "unitCode": "ANN" if tcfg.get("billing_period") == "year" else "MON",
                },
            }
        if isinstance(tcfg.get("included_volume_ids"), list):
            offer["includesObject"] = [
                {
                    "@type": "TypeAndQuantityNode",
                    "amountOfThisGood": 1,
                    "typeOfGood": {
                        "@type": "Book",
                        "identifier": str(inc_vid),
                        "url": f"{origin}/site?volume={inc_vid}",
                    },
                }
                for inc_vid in tcfg["included_volume_ids"]
            ]
        offers.append(offer)

    books = []
    for slug in get_published_volume_ids():
        spec = get_volume_spec(slug)
        vbundle = (pub.get("volumes") or {}).get(slug) if isinstance(pub, dict) else None
        vmeta = (vbundle.get("metadata") if isinstance(vbundle, dict) else None) or {}
        books.append({
            "@type": "Book",
            "position": spec["volume_number"],
            "identifier": slug,
            "name": f"Vol. {spec['volume_number']:03d}: {vmeta.get('title') or spec['title']}",
            "url": f"{origin}/site?volume={slug}",
        })

    series_id = f"{origin}/site#bookseries"
    block_primary = {
        "@context": "https://schema.org",
        "@id": series_id,
        "@type": "BookSeries",
        "name": "The Big Money Playbooks",
        "url": f"{origin}/site",
        "numberOfItems": len(books),
        "description": f"{len(books)} twelve-chapter operator playbooks synthesized strictly from 9,248 cited English YouTube practitioner videos (9,274 harvested corpus videos) with 10,177 timestamped citations and deterministic Money-to-Manpower Scores.",
        "author": {"@type": "Organization", "name": "The Fuck You Money Club"},
        "publisher": {"@type": "Organization", "name": "The Fuck You Money Club"},
        "hasPart": books[:25],
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "The Big Money Playbooks Canonical Editions",
            "itemListElement": offers,
        },
    }
    block_continuation = {
        "@context": "https://schema.org",
        "@id": series_id,
        "@type": "BookSeries",
        "hasPart": books[25:],
    }
    return block_primary, block_continuation


REQUIRED_MASTER_PACKAGE_FILES = (
    "digital_pdf.pdf",
    "print_6x9_pdf.pdf",
    "workbook_pdf.pdf",
    "book.epub",
    "art/cover.svg",
    "art/scorecard.svg",
    "art/diag_01.svg",
    "art/diag_02.svg",
    "art/diag_03.svg",
    "art/diag_04.svg",
    "art/diag_05.svg",
    "art/diag_06.svg",
    "art/diag_07.svg",
    "art/diag_08.svg",
)


_MASTER_VERIFY_LOCK = threading.Lock()
_MASTER_VERIFY_CACHE: dict[tuple[str, str, str, str, str, int, str, str, str, str, tuple[tuple[str, int, int, int, int], ...]], bool] = {}


def _verify_volume_master_artifacts(
    root_dir: Path | None,
    slug: str,
    bundle: dict | None,
    spec: dict,
    *,
    top_sources: object = None,
) -> bool:
    if root_dir is None or not isinstance(bundle, dict):
        return False
    meta = bundle.get("metadata")
    ms = bundle.get("manuscript")
    if not isinstance(meta, dict) or not isinstance(ms, dict):
        return False
    meta_vid = meta.get("volume_id") or meta.get("volume_slug")
    if not meta_vid or str(meta_vid) != slug:
        return False
    pver_meta = meta.get("provenance_verification")
    if not isinstance(pver_meta, dict) or pver_meta.get("passed") is not True:
        return False
    if (
        pver_meta.get("verifier_revision") != PROVENANCE_VERIFIER_REVISION
        or pver_meta.get("check_timestamp_window") is not True
        or pver_meta.get("check_polarity") is not True
        or pver_meta.get("check_contradictory_numbers") is not True
    ):
        return False
    recorded_corpus_sha = pver_meta.get("corpus_sha256")
    recorded_ledger_sha = pver_meta.get("claim_ledger_sha256")
    recorded_total = pver_meta.get("total_verified_elements")
    if (
        not isinstance(recorded_corpus_sha, str)
        or len(recorded_corpus_sha) != 64
        or not isinstance(recorded_ledger_sha, str)
        or len(recorded_ledger_sha) != 64
        or isinstance(recorded_total, bool)
        or not isinstance(recorded_total, int)
        or recorded_total <= 0
    ):
        return False
    live_corpus_sha = compute_volume_corpus_sha256(Path(root_dir), slug)
    if recorded_corpus_sha != live_corpus_sha:
        return False
    chapters = ms.get("chapters")
    if not isinstance(chapters, list) or len(chapters) != 12:
        return False
    wb_obj = bundle.get("workbook") if isinstance(bundle.get("workbook"), dict) else {}
    diags_obj = bundle.get("diagrams_data") if bundle.get("diagrams_data") is not None else []
    sc_obj = bundle.get("scorecard") if isinstance(bundle.get("scorecard"), dict) else {}
    live_content_sha = compute_provenance_content_digest(ms, diags_obj, wb_obj, sc_obj)
    if pver_meta.get("content_sha256") != live_content_sha:
        return False
    supp_src = bundle.get("sources") if bundle.get("sources") not in (None, "") else top_sources
    expected_export_sha = compute_export_inputs_sha256(
        meta, ms, wb_obj, diags_obj, sc_obj, "concept_b", sources=supp_src
    )
    vol_dir = Path(root_dir) / "publishing" / "volumes" / slug
    ledger_path = vol_dir / "provenance_ledger.json"
    pdir = (
        Path(root_dir) / "publishing" / "previews" / "concept_b"
        if spec.get("volume_number") == 1
        else Path(root_dir) / "publishing" / "previews" / slug / "concept_b"
    )
    if not pdir.is_dir():
        return False
    man_path = pdir / "manifest.json"
    zip_path = pdir / "bundle.zip"
    try:
        man_st = man_path.lstat()
        if not stat_mod.S_ISREG(man_st.st_mode):
            return False
        man_bytes = man_path.read_bytes()
        pman = json.loads(man_bytes.decode("utf-8"))
    except (OSError, UnicodeDecodeError, ValueError):
        return False
    if not isinstance(pman, dict):
        return False
    if (
        pman.get("volume_id") != slug
        or pman.get("concept_id") != "concept_b"
        or pman.get("approved") is not True
        or pman.get("edition_status") != "approved_master"
        or pman.get("renderer_revision") != EXPORT_RENDERER_REVISION
        or pman.get("source_inputs_sha256") != expected_export_sha
    ):
        return False
    files_map = pman.get("files")
    if not isinstance(files_map, dict) or not set(REQUIRED_MASTER_PACKAGE_FILES).issubset(files_map.keys()):
        return False
    resolved_manifest_files: list[tuple[str, Path, int, str]] = []
    for rel_file in sorted(files_map.keys()):
        entry = files_map[rel_file]
        if not isinstance(rel_file, str) or not isinstance(entry, dict):
            return False
        exp_bytes = entry.get("bytes")
        exp_sha = entry.get("sha256")
        if (
            isinstance(exp_bytes, bool)
            or not isinstance(exp_bytes, int)
            or exp_bytes <= 0
            or not isinstance(exp_sha, str)
            or len(exp_sha) != 64
        ):
            return False
        try:
            fpath = _resolve_contained(pdir, pdir / rel_file)
        except ValueError:
            return False
        resolved_manifest_files.append((rel_file, fpath, exp_bytes, exp_sha))

    stat_entries: list[tuple[str, int, int, int, int]] = []
    store_paths: list[tuple[str, Path]] = [
        *((f"vol/{req_name}", vol_dir / req_name) for req_name in (
            "metadata.json",
            "manuscript.json",
            "scorecard.json",
            "diagrams_data.json",
            "workbook.json",
            "graphics_reviews.json",
            "provenance_ledger.json",
        )),
        *((f"vol/chapters/chapter-{ch_idx:02d}.md", vol_dir / "chapters" / f"chapter-{ch_idx:02d}.md") for ch_idx in range(1, 13)),
        ("pkg/manifest.json", man_path),
        ("pkg/bundle.zip", zip_path),
        *((f"pkg/{rel_file}", fpath) for rel_file, fpath, _, _ in resolved_manifest_files),
    ]
    expected_pkg_sizes = {f"pkg/{rel_file}": exp_bytes for rel_file, _, exp_bytes, _ in resolved_manifest_files}
    for label, chk_path in store_paths:
        try:
            st = chk_path.lstat()
        except OSError:
            return False
        if not stat_mod.S_ISREG(st.st_mode):
            return False
        if chk_path == zip_path and st.st_size <= 0:
            return False
        if label in expected_pkg_sizes and st.st_size != expected_pkg_sizes[label]:
            return False
        stat_entries.append((label, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns))
    man_sha256 = hashlib.sha256(man_bytes).hexdigest()
    cache_key = (
        str(Path(root_dir).resolve()),
        slug,
        live_corpus_sha,
        live_content_sha,
        recorded_ledger_sha,
        recorded_total,
        expected_export_sha,
        man_sha256,
        PROVENANCE_VERIFIER_REVISION,
        EXPORT_RENDERER_REVISION,
        tuple(stat_entries),
    )
    with _MASTER_VERIFY_LOCK:
        if _MASTER_VERIFY_CACHE.get(cache_key) is True:
            return True
    try:
        led_doc = json.loads(ledger_path.read_bytes().decode("utf-8"))
    except (OSError, UnicodeDecodeError, ValueError):
        return False
    if not isinstance(led_doc, dict):
        return False
    led_records = led_doc.get("records")
    if (
        led_doc.get("passed") is not True
        or led_doc.get("volume_id") != slug
        or led_doc.get("verifier_revision") != PROVENANCE_VERIFIER_REVISION
        or led_doc.get("corpus_sha256") != live_corpus_sha
        or led_doc.get("content_sha256") != live_content_sha
        or led_doc.get("claim_ledger_sha256") != recorded_ledger_sha
        or not isinstance(led_records, list)
        or len(led_records) != recorded_total
    ):
        return False
    try:
        recomputed_ledger_sha = compute_claim_records_ledger_sha256(led_records)
    except (TypeError, ValueError):
        return False
    if recomputed_ledger_sha != recorded_ledger_sha:
        return False
    for rel_file, fpath, exp_bytes, exp_sha in resolved_manifest_files:
        try:
            raw_bytes = fpath.read_bytes()
        except OSError:
            return False
        if len(raw_bytes) != exp_bytes or hashlib.sha256(raw_bytes).hexdigest() != exp_sha:
            return False
    try:
        with zipfile.ZipFile(zip_path, "r") as zf:
            if zf.testzip() is not None:
                return False
            znames = zf.namelist()
            expected_znames = set(files_map.keys()) | {"manifest.json"}
            if len(znames) != len(expected_znames) or set(znames) != expected_znames:
                return False
            if zf.read("manifest.json") != man_bytes:
                return False
            for rel_file, entry in files_map.items():
                zbytes = zf.read(rel_file)
                if len(zbytes) != entry["bytes"] or hashlib.sha256(zbytes).hexdigest() != entry["sha256"]:
                    return False
    except (OSError, zipfile.BadZipFile, zipfile.LargeZipFile, KeyError, RuntimeError, ValueError):
        return False
    with _MASTER_VERIFY_LOCK:
        if len(_MASTER_VERIFY_CACHE) >= 256:
            _MASTER_VERIFY_CACHE.clear()
        _MASTER_VERIFY_CACHE[cache_key] = True
    return True


def _five_volume_collection(pub, root_dir: Path | None = None):
    volumes = []
    bundles = pub.get("volumes", {})
    published_set = set(get_published_volume_ids())
    gates = pub.get("brand_system", {}).get("gates", {})
    design_approved = (
        gates.get("design_approval_status") == "approved"
        and gates.get("approved_concept_id") == "concept_b"
    )
    for slug in get_published_volume_ids():
        spec = get_volume_spec(slug)
        bundle = bundles.get(slug)
        if bundle is None and spec["volume_number"] == 1:
            bundle = pub.get("volume")
        has_verified_master = _verify_volume_master_artifacts(
            root_dir, slug, bundle, spec, top_sources=pub.get("sources")
        )
        status_val = "approved_master" if (design_approved and has_verified_master) else ("staged_preview" if slug in published_set else "proposed")
        if bundle and isinstance(bundle.get("metadata"), dict):
            enriched = _enrich_volume_meta_with_scorecard(bundle["metadata"], bundle.get("scorecard"), spec)
            enriched["status"] = status_val
            volumes.append(enriched)
        else:
            volumes.append({
                "volume_id": slug, "volume_number": spec["volume_number"],
                "title": spec["title"], "composite_score": spec["score"],
                "status": "staged_preview" if slug in published_set else "proposed",
                "public_deploy_approved": False, "paid_sales_approved": False,
            })
    return volumes


def _build_practitioner_directory(
    manuscript: dict,
    slug: str,
    origin: str = "http://127.0.0.1:8765",
    *,
    strict_citations: bool = True,
) -> dict:
    chapters = manuscript.get("chapters", []) if isinstance(manuscript, dict) else []
    channel_counts: dict[str, int] = {}
    channel_first_link: dict[str, str] = {}
    video_ids: set[str] = set()
    all_deep_links: list[dict] = []
    chapter_directories: list[dict] = []
    total_citations = 0
    for idx, ch in enumerate(chapters, 1):
        if not isinstance(ch, dict):
            continue
        ch_num = ch.get("chapter_number", idx)
        ch_links: list[dict] = []
        for cit in ch.get("source_citations") or []:
            if not isinstance(cit, dict):
                if strict_citations:
                    raise ValueError(f"Malformed non-dict source_citation in chapter {idx}")
                continue
            total_citations += 1
            vid = str(cit.get("video_id") or "").strip()
            chan = str(cit.get("channel") or cit.get("author") or "Practitioner").strip()
            raw_ts, ts_sec = _extract_citation_ts_fields(cit)
            raw_url = str(cit.get("url") or "").strip()
            has_ext_only_url = bool(not vid and re.fullmatch(r'https?://[^\s<>"\']+', raw_url, re.IGNORECASE))
            url = _canonical_youtube_url(vid, raw_ts, raw_url, ts_sec, strict=(strict_citations and not has_ext_only_url))
            is_yt = bool(YT_VIDEO_ID_RE.fullmatch(vid)) and bool(url)
            if is_yt:
                video_ids.add(vid)
            if chan:
                channel_counts[chan] = channel_counts.get(chan, 0) + 1
                if url and chan not in channel_first_link:
                    channel_first_link[chan] = url
            m_t = re.search(r"[?&]t=(\d+)s\b", url)
            disp_ts = _fmt_citation_hms(int(m_t.group(1))) if m_t else raw_ts
            entry = {
                "chapter_number": ch_num,
                "channel": chan,
                "video_id": vid,
                "timestamp_label": disp_ts,
                "url": url,
                "title": str(cit.get("title") or cit.get("video_title") or "").strip(),
            }
            ch_links.append(entry)
            all_deep_links.append(entry)
        chapter_directories.append({
            "chapter_number": ch_num,
            "title": str(ch.get("title") or f"Chapter {idx:02d}"),
            "citation_count": len(ch_links),
            "citations": ch_links,
        })
    all_channels = [
        {"channel": name, "citation_count": count, "url": channel_first_link.get(name, "")}
        for name, count in sorted(channel_counts.items(), key=lambda kv: (-kv[1], kv[0]))
    ]
    return {
        "volume_id": slug,
        "companion_url": f"{origin}/site#volume/{slug}",
        "companion_path": f"/site#volume/{slug}",
        "total_citations": total_citations,
        "distinct_videos": len(video_ids),
        "distinct_channels": len(channel_counts),
        "top_channels": all_channels[:12],
        "all_channels": all_channels,
        "featured_deep_links": all_deep_links[:12],
        "all_deep_links": all_deep_links,
        "chapters": chapter_directories,
    }


def _diagrams_list(pub):
    diagrams = pub["volume"].get("diagrams_data", [])
    return diagrams.get("diagrams", []) if isinstance(diagrams, dict) else diagrams


def _resolve_root_dir(state) -> Path:
    return Path(getattr(state, "fymc_root_dir", None) or (
        ROOT if state.data_dir.resolve() == (ROOT / "data").resolve() else state.data_dir))


def _ensure_pub_loaded(state, root_dir: Path, vol_slug: str) -> dict:
    with state.lock:
        published_slugs = get_published_volume_ids()
        root_key = (str(root_dir.resolve()), published_slugs)
        initialized = getattr(state, "_fymc_initialized_roots", set())
        if root_key not in initialized:
            if not ((root_dir / "publishing" / "brand" / "brand_system.json").is_file()
                    and all((root_dir / "publishing" / "volumes" / slug / "manuscript.json").is_file()
                            for slug in published_slugs)):
                sync_publishing_store(root_dir, state.abridged_list, state.raw_videos, force=False)
            state._fymc_initialized_roots = initialized | {root_key}
        return _load_cached_publishing_state(state, root_dir, vol_slug)


def handle_fymc_http(handler, state, method: str, path: str, query: dict, body: dict | None):
    def q(key):
        value = query.get(key)
        return (value[0] if value else None) if isinstance(value, (list, tuple)) else value

    def text_response(value, content_type):
        return handler._raw(200, value.encode("utf-8"), content_type + "; charset=utf-8")

    def mutation(func, *args):
        with state.lock:
            state._fymc_pub_cache = None
            result = func(root_dir, *args)
            state._fymc_pub_cache = None
            if result.get("ok", True):
                state._fymc_qa_cache = None
            return result

    try:
        origin = _trusted_public_origin(handler)
        if method == "GET" and path == "/robots.txt":
            robots = f"User-agent: *\nAllow: /\nSitemap: {origin}/sitemap.xml\n"
            return text_response(robots, "text/plain")
        if method == "GET" and path == "/sitemap.xml":
            urls = [f"{origin}/site"] + [
                f"{origin}/site?volume={slug}" for slug in get_published_volume_ids()
            ]
            xml_items = "".join(
                f"<url><loc>{html_mod.escape(u, quote=True)}</loc><changefreq>weekly</changefreq></url>"
                for u in urls
            )
            sitemap = (
                '<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                + xml_items
                + "</urlset>\n"
            )
            return text_response(sitemap, "application/xml")
        if method == "GET" and path == "/studio":
            return handler._raw(200, STATIC_STUDIO.read_bytes(), "text/html; charset=utf-8")
        if method == "GET" and path == "/site":
            site_html = STATIC_SITE.read_text(encoding="utf-8")
            site_root = _resolve_root_dir(state)
            req_vol = resolve_volume_slug(q("volume"))
            if (site_root / "publishing" / "brand" / "brand_system.json").is_file():
                with state.lock:
                    pub_for_site = _load_cached_publishing_state(state, site_root, req_vol)
            else:
                pub_for_site = {"brand_system": {}, "volumes": {}}
            canonical_href = f"{origin}/site" + (f"?volume={req_vol}" if q("volume") else "")
            canonical_tag = f'<link rel="canonical" href="{html_mod.escape(canonical_href, quote=True)}">'
            site_html = re.sub(
                r'<link rel="canonical" href="[^"]*">',
                lambda _: canonical_tag,
                site_html,
                count=1,
            )
            ld_primary, ld_cont = _build_site_structured_data_blocks(origin, pub_for_site)
            ld_p_safe = json.dumps(ld_primary, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
            ld_c_safe = json.dumps(ld_cont, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
            ld_script_tags = (
                f'<script id="fymc-jsonld" type="application/ld+json">{ld_p_safe}</script>\n'
                f'<script id="fymc-jsonld-vol26-49" type="application/ld+json">{ld_c_safe}</script>'
            )
            site_html = re.sub(
                r'<script(?: id="fymc-jsonld")? type="application/ld\+json">.*?</script>',
                lambda _: ld_script_tags,
                site_html,
                count=1,
                flags=re.DOTALL,
            )
            pricing_boot = json.dumps(
                (pub_for_site.get("brand_system") or {}).get("pricing_hypotheses") or {},
                ensure_ascii=False,
            ).replace("</", "<\\/")
            origin_boot = json.dumps(origin).replace("</", "<\\/")
            site_html = site_html.replace(
                "window.__FYMC_BOOTSTRAP__ = null;",
                f"window.__FYMC_BOOTSTRAP__ = {{origin: {origin_boot}, pricing_hypotheses: {pricing_boot}}};",
                1,
            )
            return handler._raw(200, site_html.encode("utf-8"), "text/html; charset=utf-8")
        if not path.startswith("/api/fymc/"):
            return handler._json({"ok": False, "error": "Not found"}, 404)
        if body is None:
            body = {}
        if not isinstance(body, dict):
            raise ValueError("JSON body must be an object")
        raw_vol = q("volume") if q("volume") is not None else (
            q("volume_id") if q("volume_id") is not None else (
                body.get("volume_id") if "volume_id" in body else body.get("volume")))
        vol_slug = resolve_volume_slug(raw_vol)
        root_dir = _resolve_root_dir(state)
        root_key = (str(root_dir.resolve()), get_published_volume_ids())
        pub = _ensure_pub_loaded(state, root_dir, vol_slug)
        volume = pub["volume"]
        default_concept = pub["brand_system"].get("active_preview_concept", "concept_b")
        if method == "GET" and path == "/api/fymc/overview":
            pub_vols = []
            for s in get_published_volume_ids():
                if s in pub.get("volumes", {}):
                    vb = pub["volumes"][s]
                    pub_vols.append(_enrich_volume_meta_with_scorecard(vb["metadata"], vb.get("scorecard"), get_volume_spec(s)))
            vol_payload = {key: volume[key] for key in (
                "metadata", "scorecard", "diagrams_data", "graphics_reviews")}
            vol_pver = (volume.get("metadata") or {}).get("provenance_verification")
            is_draft_vol = isinstance(vol_pver, dict) and vol_pver.get("passed") is False
            vol_payload["practitioner_directory"] = _build_practitioner_directory(
                volume.get("manuscript", {}), vol_slug, origin, strict_citations=not is_draft_vol
            )
            return handler._json({"ok": True, "brand_system": pub["brand_system"],
                "public_origin": origin,
                "gates": pub["brand_system"].get("gates", {}), "workflow_stages": WORKFLOW_STAGES,
                "concepts": get_all_concepts(), "mockup_specs": MOCKUP_SPECS,
                "interior_templates": INTERIOR_TEMPLATES,
                "active_volume_id": pub.get("active_volume_id", vol_slug),
                "published_volumes": pub_vols,
                "volume": vol_payload,
                "counts": pub["counts"],
                "audit_summary": pub["existing_work_audit"].get("summary", pub["existing_work_audit"]),
                "volumes": _five_volume_collection(pub, root_dir)})
        if method == "GET" and path == "/api/fymc/sample-chapter":
            chapters = volume.get("manuscript", {}).get("chapters", [])
            ch1 = chapters[0] if chapters else {}
            projected_ch1 = project_chapter_for_reader(ch1)
            projected_ch1["chapter_number"] = ch1.get("chapter_number", 1)
            projected_ch1["title"] = ch1.get("title", "")
            matrix = []
            for c in _candidates(pub):
                econ = c.get("economics") if isinstance(c.get("economics"), dict) else {}
                scen = c.get("scenarios") if isinstance(c.get("scenarios"), dict) else {}
                base = (scen.get("base_case") or scen.get("base")) if isinstance(scen, dict) else {}
                team = econ.get("typical_team_size") if isinstance(econ.get("typical_team_size"), dict) else {}
                matrix.append({
                    "rank": c.get("rank"),
                    "candidate_number": c.get("candidate_number"),
                    "volume_id": (get_volume_spec_by_candidate(c.get("candidate_number")) or {}).get("volume_id"),
                    "title": c.get("title"),
                    "score": c.get("total_score"),
                    "scores": c.get("scores"),
                    "startup_capital_range": econ.get("startup_capital_range"),
                    "time_to_first_deal": econ.get("time_to_first_deal"),
                    "team_size": team if team else econ.get("typical_team_size"),
                    "base_owner_net_profit_usd": base.get("annual_owner_net_profit_usd") if isinstance(base, dict) else None,
                })
            return handler._json({
                "ok": True,
                "volume_id": vol_slug,
                "volume_number": volume.get("metadata", {}).get("volume_number", 1),
                "title": volume.get("metadata", {}).get("title", ""),
                "score": volume.get("scorecard", {}).get("total_score"),
                "chapter": projected_ch1,
                "practitioner_directory": _build_practitioner_directory(volume.get("manuscript", {}), vol_slug, origin),
                "matrix_49": matrix,
            })
        if method == "GET" and path == "/api/fymc/audit":
            return handler._json({"ok": True, **pub["existing_work_audit"]})
        if method == "GET" and path == "/api/fymc/catalog":
            candidates = _candidates(pub)
            published_set = set(get_published_volume_ids())
            enriched_candidates = []
            businesses = []
            for c in candidates:
                vspec = get_volume_spec_by_candidate(c.get("candidate_number"))
                vid = vspec["volume_id"] if vspec else None
                vnum = vspec["volume_number"] if vspec else None
                c_out = dict(c)
                c_out["volume_id"] = vid if vid in published_set else None
                c_out["volume_number"] = vnum if vid in published_set else None
                enriched_candidates.append(c_out)
                econ = c.get("economics") if isinstance(c.get("economics"), dict) else {}
                scen = c.get("scenarios") if isinstance(c.get("scenarios"), dict) else {}
                base = (scen.get("base_case") or scen.get("base")) if isinstance(scen, dict) else {}
                team = econ.get("typical_team_size") if isinstance(econ.get("typical_team_size"), dict) else {}
                businesses.append({
                    "id": c.get("slug") or str(c.get("candidate_number")),
                    "candidate_number": c.get("candidate_number"),
                    "rank": c.get("rank"),
                    "volume_id": vid if vid in published_set else None,
                    "volume_number": vnum if vid in published_set else None,
                    "name": c.get("title"),
                    "title": c.get("title"),
                    "category": c.get("category"),
                    "money_to_manpower_score": c.get("total_score"),
                    "total_score": c.get("total_score"),
                    "scores": c.get("scores") if isinstance(c.get("scores"), dict) else None,
                    "uncertainty_band": c.get("uncertainty_band"),
                    "tier_label": c.get("tier_label"),
                    "startup_capital_range": econ.get("startup_capital_range"),
                    "time_to_first_deal": econ.get("time_to_first_deal"),
                    "retained_share": econ.get("retained_share"),
                    "retained_profit_margin_range": econ.get("retained_profit_margin_range"),
                    "team_size": team if team else None,
                    "base_case": base if isinstance(base, dict) and base else None,
                    "description": _candidate_summary(c),
                    "methodology": METHODOLOGY + ".",
                    "scorecard": c_out,
                })
            return handler._json({"ok": True, "candidates": enriched_candidates,
                "pipeline_29_candidates": pub["pipeline_29_candidates"], "businesses": businesses,
                "volumes": _five_volume_collection(pub, root_dir), "methodology": METHODOLOGY +
                ", separating gross revenue from net owner profit and counting full labor hours."})
        if method == "GET" and path == "/api/fymc/research":
            return handler._json({"ok": True, "research_database": pub["research_database_summary"],
                                  **pub["research_database_summary"]})
        if method == "GET" and path == "/api/fymc/manuscript":
            return handler._json({"ok": True, "manuscript": volume["manuscript"],
                "chapters": volume["manuscript"].get("chapters", []),
                "workbook": volume["workbook"], "diagrams": _diagrams_list(pub),
                "editable_fields": list(EDITABLE_CHAPTER_FIELDS),
                "chapter_markdown": volume["chapter_markdown"]})
        if method in ("POST", "PATCH") and path in (
                "/api/fymc/manuscript", "/api/fymc/manuscript/update"):
            raw_ch = body.get("chapter_number", body.get("chapter_id"))
            if isinstance(raw_ch, bool) or raw_ch is None:
                raise ValueError("invalid_chapter_number")
            patch = body.get("patch", {
                k: v for k, v in body.items()
                if k not in ("chapter_number", "chapter_id", "volume", "volume_id", "expected_revision")
            })
            if not isinstance(patch, dict):
                raise ValueError("patch must be an object")
            res = mutation(lambda r, *a: update_chapter_content(r, *a, volume_id=vol_slug),
                           raw_ch, patch, body.get("expected_revision"))
            if res.get("error") == "revision_conflict":
                return handler._json(res, 409)
            if res.get("error") == "invalid_chapter_number":
                raise ValueError("invalid_chapter_number")
            status = 200 if res["ok"] else (404 if res.get("error") == "chapter_not_found" else 400)
            return handler._json(res, status)
        if method == "GET" and path == "/api/fymc/svg/mockup":
            concept = _norm_concept(q("concept"), default_concept)
            asset = q("asset") or "05_3d_hardcover_mockup"
            clean = str(q("clean") or "0").lower() in ("1", "true", "yes")
            return text_response(render_cover_or_mockup_svg(concept, asset, volume["metadata"],
                volume["scorecard"], marketplace_clean=clean), "image/svg+xml")
        if method == "GET" and path == "/api/fymc/svg/diagram":
            concept = _norm_concept(q("concept"), default_concept)
            diag_id = q("diagram") or "1"
            diag = next((d for i, d in enumerate(_diagrams_list(pub), 1)
                         if str(diag_id) in (str(d.get("diagram_id")), str(i))), None)
            if diag is None:
                return handler._json({"ok": False, "error": "Unknown diagram"}, 404)
            return text_response(render_diagram_svg(diag, concept), "image/svg+xml")
        if method == "GET" and path == "/api/fymc/svg/scorecard":
            concept = _norm_concept(q("concept"), default_concept)
            selector = q("candidate") or q("candidate_number") or q("business_id") or q("slug")
            target = str(selector or "1")
            cand = next((c for c in _candidates(pub) if target in (
                str(c.get("candidate_number")), str(c.get("slug")), str(c.get("id", "")))), None)
            if cand is None:
                return handler._json({"ok": False, "error": "Unknown candidate"}, 404)
            return text_response(render_scorecard_svg(cand, concept), "image/svg+xml")
        if method == "GET" and path == "/api/fymc/preview-page":
            concept = _norm_concept(q("concept"), default_concept)
            chapter = q("chapter") or q("page")
            ch = int(chapter or 1) if chapter else None
            guides = str(q("guides") or "0").lower() in ("1", "true", "yes")
            return text_response(render_interior_page_html(q("template") or "chapter_opener",
                concept, volume["manuscript"], volume["scorecard"], _diagrams_list(pub),
                chapter_number=ch, viewport_mode=q("viewport") or "desktop",
                show_print_guides=guides), "text/html")
        if method == "POST" and path == "/api/fymc/graphics/review":
            concept = _norm_concept(body.get("concept_id") or body.get("concept"))
            res = mutation(lambda r, *a: update_graphic_review(r, *a, volume_id=vol_slug),
                           str(body.get("graphic_id") or body.get("asset_id") or ""),
                           concept, str(body.get("status") or ""), body.get("notes") if "notes" in body else None)
            return handler._json(res, 200 if res["ok"] else 400)
        if method == "POST" and path == "/api/fymc/export":
            concept = _norm_concept(body.get("concept_id") or body.get("concept"))
            with state.lock:
                res = export_concept_package(root_dir,
                    load_publishing_state(root_dir, volume_id=vol_slug), concept, volume_id=vol_slug)
                state._fymc_qa_cache = None
            return handler._json({"ok": True, **res})
        if method == "GET" and path == "/api/fymc/download":
            concept = _norm_concept(q("concept"), default_concept)
            raw_fmt = (q("fmt") or q("format") or "digital_pdf").lower()
            fmt = {"pdf": "digital_pdf", "digital_pdf": "digital_pdf", "print": "print_6x9_pdf",
                   "print_6x9_pdf": "print_6x9_pdf", "epub": "epub", "workbook": "workbook_pdf",
                   "workbook_pdf": "workbook_pdf", "zip": "bundle_zip", "bundle_zip": "bundle_zip"}.get(raw_fmt)
            if fmt is None:
                raise ValueError("Invalid download format")
            if fmt == "epub":
                data = render_fymc_epub_bytes(pub, concept, volume_id=vol_slug)
                mime, ext = "application/epub+zip", "epub"
            elif fmt == "bundle_zip":
                data = render_fymc_bundle_zip_bytes(pub, concept, volume_id=vol_slug)
                mime, ext = "application/zip", "zip"
            else:
                data = render_fymc_pdf_bytes(pub, concept, fmt, volume_id=vol_slug)
                mime, ext = "application/pdf", "pdf"
            filename_prefix = "fymc" if vol_slug == VOLUME_SLUG else f"fymc-{vol_slug}"
            return handler._raw(200, data, mime, {"Content-Disposition":
                f'attachment; filename="{filename_prefix}-{concept}-{fmt}.{ext}"'})
        if method == "GET" and path == "/api/fymc/qa":
            refresh = str(q("refresh") or "0").lower() in ("1", "true")
            with state.lock:
                cache = getattr(state, "_fymc_qa_cache", None)
                cache_key = (root_key,
                    vol_slug if (q("volume") is not None or q("volume_id") is not None) else "all",
                    _store_revision(root_dir))
                if refresh or cache is None or cache[0] != cache_key:
                    report = run_full_qa_suite(root_dir,
                        load_publishing_state(root_dir, volume_id=vol_slug),
                        volume_id=vol_slug if (q("volume") is not None or q("volume_id") is not None) else None)
                    state._fymc_qa_cache = (cache_key, report)
                else:
                    report = cache[1]
            return handler._json({"ok": True, **report})
        if path == "/api/fymc/settings":
            if method == "GET":
                return handler._json({"ok": True, "brand_system": pub["brand_system"],
                    "pricing_hypotheses": pub["brand_system"].get("pricing_hypotheses", {}),
                    "gates": pub["brand_system"].get("gates", {})})
            if method in ("POST", "PATCH"):
                patch = dict(body)
                patch.pop("owner_explicit_deploy_approval", None)
                patch.pop("owner_explicit_sales_approval", None)
                patch.pop("owner_explicit_concept_approval", None)
                patch.pop("gates", None)
                for key in ("active_preview_concept", "approved_concept_id"):
                    if key in patch and patch[key] is not None:
                        patch[key] = _norm_concept(patch[key])
                res = mutation(update_publishing_settings, patch)
                res["settings"] = res.get("gates", {})
                return handler._json(res, 200 if res["ok"] else 400)
        if method == "POST" and path == "/api/fymc/newsletter":
            email = str(body.get("email") or "").strip()
            tier = str(body.get("tier_interest") or body.get("tier") or "operator_dispatch")
            source = str(body.get("source") or "staging_site")
            res = mutation(record_newsletter_signup, email, tier, source)
            if not res["ok"]:
                return handler._json(res, 400)
            return handler._json({"ok": True, "success": True, "status": "subscribed",
                                  "subscribed": True, **res})
        return handler._json({"ok": False, "error": "Not found"}, 404)
    except CorruptStoreError as exc:
        return handler._json({"ok": False, "error": "corrupt_store", "detail": str(exc)}, 500)
    except ValueError as exc:
        return handler._json({"ok": False, "error": str(exc)}, 400)
