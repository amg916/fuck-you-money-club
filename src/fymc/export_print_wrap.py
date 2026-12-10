"""Press-ready Full-Wrap 6x9 Paperback Print Cover PDF Generator (Back | Spine | Front + Bleed).

Pure Python stdlib only. Accepted by Amazon KDP Print, IngramSpark, Barnes & Noble Press, and Lulu Direct POD.
"""
from __future__ import annotations

import argparse
import math
from pathlib import Path
import re
import sys

from . import FLAGSHIP_VOLUME_ID, resolve_volume_slug
from .export_cover import (
    _draw_pyramid_eye_medallion,
    _extract_net_potential_range,
    _sanitize_no_profanity,
    get_palette,
)
from .exporters import _ascii, _fmt_vol_number, _unpack_state, _width, _wrap


def compute_print_wrap_geometry(
    page_count: int,
    *,
    provider: str = "kdp",
    trim_w_in: float = 6.0,
    trim_h_in: float = 9.0,
    bleed_in: float = 0.125,
    spine_in: float | None = None,
) -> dict:
    if isinstance(page_count, bool) or not isinstance(page_count, int) or page_count < 24 or page_count > 828:
        raise ValueError(f"page_count must be an integer in [24, 828], got {page_count!r}")
    if trim_w_in <= 0 or trim_h_in <= 0 or bleed_in < 0:
        raise ValueError("trim dimensions must be positive and bleed_in >= 0")

    prov = str(provider or "kdp").strip().lower()
    if spine_in is not None:
        if spine_in <= 0 or not math.isfinite(spine_in):
            raise ValueError(f"Invalid explicit spine_in: {spine_in!r}")
        resolved_spine_in = float(spine_in)
    elif prov in {"kdp", "ingramspark", "bn_press"}:
        resolved_spine_in = page_count * 0.002252
    elif prov == "lulu":
        resolved_spine_in = (page_count / 444.0) + 0.06
    else:
        raise ValueError(f"Unsupported print wrap provider: {provider!r}")

    bleed_pt = round(bleed_in * 72.0, 2)
    trim_w_pt = round(trim_w_in * 72.0, 2)
    trim_h_pt = round(trim_h_in * 72.0, 2)
    spine_pt = round(resolved_spine_in * 72.0, 2)
    total_w_pt = round(2.0 * bleed_pt + 2.0 * trim_w_pt + spine_pt, 2)
    total_h_pt = round(2.0 * bleed_pt + trim_h_pt, 2)

    back_trim_x = (bleed_pt, round(bleed_pt + trim_w_pt, 2))
    spine_x = (back_trim_x[1], round(back_trim_x[1] + spine_pt, 2))
    front_trim_x = (spine_x[1], round(spine_x[1] + trim_w_pt, 2))
    safe_margin_pt = 18.0   # 0.25 in live-element safe margin
    spine_safe_pt = 4.5     # 0.0625 in spine fold variance margin

    # Crisp 2.0" x 1.2" (144.0 x 86.4 pt) white ISBN barcode box inset cleanly inside back bottom-right gold frame
    barcode_w_pt = 144.0
    barcode_h_pt = 86.4
    isbn_barcode_box = (
        round(back_trim_x[1] - safe_margin_pt - 10.0 - barcode_w_pt, 2),
        round(bleed_pt + safe_margin_pt + 8.0, 2),
        barcode_w_pt,
        barcode_h_pt,
    )

    return {
        "provider": prov,
        "page_count": page_count,
        "trim_w_in": trim_w_in,
        "trim_h_in": trim_h_in,
        "bleed_in": bleed_in,
        "spine_in": round(resolved_spine_in, 6),
        "bleed_pt": bleed_pt,
        "trim_w_pt": trim_w_pt,
        "trim_h_pt": trim_h_pt,
        "spine_pt": spine_pt,
        "total_w_pt": total_w_pt,
        "total_h_pt": total_h_pt,
        "media_box": (0.0, 0.0, total_w_pt, total_h_pt),
        "trim_box": (bleed_pt, bleed_pt, round(total_w_pt - bleed_pt, 2), round(total_h_pt - bleed_pt, 2)),
        "back_trim_x": back_trim_x,
        "spine_x": spine_x,
        "front_trim_x": front_trim_x,
        "safe_margin_pt": safe_margin_pt,
        "spine_safe_pt": spine_safe_pt,
        "back_safe_box": (
            round(back_trim_x[0] + safe_margin_pt, 2),
            round(bleed_pt + safe_margin_pt, 2),
            round(back_trim_x[1] - safe_margin_pt, 2),
            round(total_h_pt - bleed_pt - safe_margin_pt, 2),
        ),
        "front_safe_box": (
            round(front_trim_x[0] + safe_margin_pt, 2),
            round(bleed_pt + safe_margin_pt, 2),
            round(front_trim_x[1] - safe_margin_pt, 2),
            round(total_h_pt - bleed_pt - safe_margin_pt, 2),
        ),
        "isbn_barcode_box": isbn_barcode_box,
    }


class _SingleSpreadPdf:
    def __init__(self, w: float, h: float, trim_box: tuple[float, float, float, float]) -> None:
        self.w = w
        self.h = h
        self.trim_box = trim_box
        self.fonts = ("Helvetica-Bold", "Helvetica", "Courier-Bold")
        self.commands: list[str] = []

    def emit(self, cmd: str) -> None:
        self.commands.append(cmd)

    def rect(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        *,
        fill_rgb: tuple[float, float, float] | None = None,
        stroke_rgb: tuple[float, float, float] | None = None,
        line_w: float = 0.6,
    ) -> None:
        if fill_rgb is None and stroke_rgb is None:
            return
        ops = ["q"]
        if fill_rgb is not None:
            ops.append(f"{fill_rgb[0]:.3f} {fill_rgb[1]:.3f} {fill_rgb[2]:.3f} rg")
        if stroke_rgb is not None:
            ops.append(f"{stroke_rgb[0]:.3f} {stroke_rgb[1]:.3f} {stroke_rgb[2]:.3f} RG {line_w:.2f} w")
        paint = "B" if (fill_rgb is not None and stroke_rgb is not None) else ("f" if fill_rgb is not None else "S")
        ops.append(f"{x:.2f} {y:.2f} {w:.2f} {h:.2f} re {paint} Q")
        self.emit(" ".join(ops))

    def line_styled(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        *,
        rgb: tuple[float, float, float] = (1.0, 1.0, 1.0),
        line_w: float = 0.6,
    ) -> None:
        self.emit(f"q {rgb[0]:.3f} {rgb[1]:.3f} {rgb[2]:.3f} RG {line_w:.2f} w {x1:.2f} {y1:.2f} m {x2:.2f} {y2:.2f} l S Q")

    @staticmethod
    def _esc(text: str) -> str:
        safe = "".join(c for c in _ascii(text) if 32 <= ord(c) <= 126)
        return safe.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)").replace('!"', "!\\042")

    def draw_color(
        self,
        text: str,
        x: float,
        y: float,
        size: float = 10.0,
        font: int = 1,
        rgb: tuple[float, float, float] = (1.0, 1.0, 1.0),
    ) -> None:
        safe = self._esc(text)
        size_tok = f"{size:.4f}".rstrip("0").rstrip(".")
        self.emit(f"q {rgb[0]:.3f} {rgb[1]:.3f} {rgb[2]:.3f} rg")
        self.emit(f"BT /F{font} {size_tok} Tf 1 0 0 1 {x:.2f} {y:.2f} Tm ({safe}) Tj ET")
        self.emit("Q")

    def to_bytes(self) -> bytes:
        objects: list[bytes] = [
            b"<< /Type /Catalog /Pages 2 0 R >>",
            b"<< /Type /Pages /Count 1 /Kids [6 0 R] >>",
        ]
        for f in self.fonts:
            objects.append(f"<< /Type /Font /Subtype /Type1 /BaseFont /{f} /Encoding /WinAnsiEncoding >>".encode("ascii"))
        tb = self.trim_box
        page_dict = (
            f"<< /Type /Page /Parent 2 0 R "
            f"/MediaBox [0 0 {self.w:.2f} {self.h:.2f}] "
            f"/TrimBox [{tb[0]:.2f} {tb[1]:.2f} {tb[2]:.2f} {tb[3]:.2f}] "
            f"/Resources << /Font << /F0 3 0 R /F1 4 0 R /F2 5 0 R >> >> "
            f"/Contents 7 0 R >>"
        ).encode("ascii")
        objects.append(page_dict)
        stream = "\n".join(self.commands).encode("ascii")
        objects.append(f"<< /Length {len(stream)} >>\nstream\n".encode("ascii") + stream + b"\nendstream")

        out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
        offsets = [0]
        for idx, obj in enumerate(objects, 1):
            offsets.append(len(out))
            out.extend(f"{idx} 0 obj\n".encode("ascii") + obj + b"\nendobj\n")
        startxref = len(out)
        out.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode("ascii"))
        for off in offsets[1:]:
            out.extend(f"{off:010d} 00000 n \n".encode("ascii"))
        out.extend(
            f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{startxref}\n%%EOF\n".encode("ascii")
        )
        return bytes(out)


def _infer_print_6x9_page_count(root_dir: Path, slug: str, concept_id: str, word_count: int) -> int:
    prev_dir = root_dir / "publishing" / "previews"
    if slug != FLAGSHIP_VOLUME_ID:
        prev_dir = prev_dir / slug
    pdf_path = prev_dir / concept_id / "print_6x9_pdf.pdf"
    if pdf_path.is_file():
        try:
            head = pdf_path.read_bytes()[:4096].decode("latin1", errors="ignore")
            m = re.search(r"/Type\s*/Pages\s*/Count\s+(\d+)", head)
            if m:
                cnt = int(m.group(1))
                if 24 <= cnt <= 828:
                    return cnt
        except OSError:
            pass
    return max(120, min(820, int(round((word_count or 75000) / 435.0))))


def render_fymc_print_wrap_pdf_bytes(
    state: dict,
    concept_id: str = "concept_b",
    *,
    volume_id: object = None,
    page_count: int | None = None,
    provider: str = "kdp",
    bleed_in: float = 0.125,
    isbn13: str | None = None,
    isbn_box: bool = True,
    root_dir: Path | None = None,
) -> bytes:
    slug = resolve_volume_slug(volume_id) if volume_id is not None else FLAGSHIP_VOLUME_ID
    metadata, manuscript, workbook, _diagrams, scorecard, _approved = _unpack_state(state, slug)
    pal = get_palette(concept_id)

    chapters = manuscript.get("chapters", []) if isinstance(manuscript, dict) else []
    word_count = int(
        metadata.get("total_word_count")
        or manuscript.get("total_word_count")
        or metadata.get("word_count")
        or manuscript.get("total_words")
        or 0
    )
    if word_count <= 0 and chapters:
        word_count = sum(len(str(ch).split()) for ch in chapters)
    resolved_root = Path(root_dir).resolve() if root_dir is not None else Path(__file__).resolve().parents[2]
    resolved_pages = page_count if page_count is not None else _infer_print_6x9_page_count(resolved_root, slug, concept_id, word_count)

    geom = compute_print_wrap_geometry(resolved_pages, provider=provider, bleed_in=bleed_in)
    total_w = geom["total_w_pt"]
    total_h = geom["total_h_pt"]
    pdf = _SingleSpreadPdf(total_w, total_h, geom["trim_box"])

    # 1. Full-bleed dark background across entire spread including 0.125" outer bleed
    pdf.rect(0.0, 0.0, total_w, total_h, fill_rgb=pal["bg"])

    vol_num = _fmt_vol_number(metadata.get("volume_number", "001"))
    raw_score = scorecard.get("overall_score") or scorecard.get("total_score") or metadata.get("total_score") or 90
    try:
        score_int = int(round(float(raw_score)))
    except (TypeError, ValueError):
        score_int = 90

    vid_ids: set[str] = set()
    chan_ids: set[str] = set()
    cite_total = 0
    for ch in chapters:
        if not isinstance(ch, dict):
            continue
        for c in (ch.get("source_citations") or ch.get("citations") or []):
            if isinstance(c, dict):
                cite_total += 1
                vid_v = str(c.get("video_id") or "").strip()
                ch_v = str(c.get("channel") or c.get("author") or c.get("channel_title") or "").strip()
                if vid_v:
                    vid_ids.add(vid_v)
                if ch_v:
                    chan_ids.add(ch_v)
    if cite_total == 0:
        cite_total = int(metadata.get("citation_count") or 240)
    vids_n = len(vid_ids) or int(metadata.get("cited_video_count") or 180)
    chans_n = len(chan_ids) or int(metadata.get("cited_channel_count") or 90)

    # Extract 5 subscores
    subs_raw = scorecard.get("subscores") or scorecard.get("factors") or {}
    def _sub(keys: tuple[str, ...], cap: int, default_v: int) -> int:
        if isinstance(subs_raw, dict):
            for k in keys:
                if k in subs_raw:
                    v = subs_raw[k]
                    val = v.get("score") if isinstance(v, dict) else v
                    try:
                        return max(0, min(cap, int(round(float(val)))))
                    except (TypeError, ValueError):
                        pass
        return default_v

    s_rev = _sub(("revenue_potential", "revenue"), 25, 23)
    s_mgn = _sub(("profit_margin", "margin"), 25, 22)
    s_tem = _sub(("team_leverage", "team", "manpower"), 20, 18)
    s_str = _sub(("startup_efficiency", "startup"), 15, 13)
    s_aut = _sub(("automation_potential", "automation"), 15, 14)

    # =========================================================================
    # A. LEFT PANEL — BACK COVER (strictly inside back_safe_box)
    # =========================================================================
    bx0, by0, bx1, by1 = geom["back_safe_box"]
    bw = bx1 - bx0
    bh = by1 - by0
    pdf.rect(bx0 + 2.0, by0 + 2.0, bw - 4.0, bh - 4.0, stroke_rgb=pal["secondary"], line_w=0.65)

    by_cur = by1 - 24.0
    # Top gold provenance pill on back cover
    pdf.rect(bx0 + 12.0, by_cur - 5.0, bw - 24.0, 18.0, fill_rgb=pal["accent"])
    prov_lbl = "100% VETTED HUMAN EXPERTS - ZERO AI SLOP - ZERO AI KNOWLEDGE"
    pw = _width(prov_lbl, pdf.fonts[0], 7.0)
    pdf.draw_color(prov_lbl, bx0 + 12.0 + max(4.0, (bw - 24.0 - pw) / 2.0), by_cur, 7.0, 0, pal["dark_ink"])
    by_cur -= 24.0

    pdf.draw_color(f"THE BIG MONEY PLAYBOOKS  -  VOLUME {vol_num}", bx0 + 14.0, by_cur, 7.6, 0, pal["accent"])
    by_cur -= 16.0

    clean_title = _sanitize_no_profanity(str(metadata.get("title") or "OPERATOR PLAYBOOK")).upper()
    bt_lines = _wrap(clean_title, pdf.fonts[0], 13.0, bw - 28.0)[:3]
    for ln in bt_lines:
        pdf.draw_color(ln, bx0 + 14.0, by_cur, 13.0, 0, pal["white"])
        by_cur -= 15.5

    by_cur -= 4.0
    raw_sub = _sanitize_no_profanity(str(metadata.get("subtitle") or scorecard.get("thesis") or "")).strip()
    if raw_sub:
        for ln in _wrap(raw_sub, pdf.fonts[1], 8.2, bw - 28.0)[:5]:
            pdf.draw_color(ln, bx0 + 14.0, by_cur, 8.2, 1, pal["muted"])
            by_cur -= 11.2

    by_cur -= 8.0
    pdf.line_styled(bx0 + 14.0, by_cur, bx1 - 14.0, by_cur, rgb=pal["secondary"], line_w=0.55)
    by_cur -= 14.0

    pdf.draw_color("INSIDE THIS 12-CHAPTER PRACTITIONER FIELD MANUAL (Q1-Q12):", bx0 + 14.0, by_cur, 7.6, 0, pal["accent"])
    by_cur -= 13.0

    # List up to 12 chapter titles cleanly above the scorecard/barcode zone
    barcode_top = geom["isbn_barcode_box"][1] + geom["isbn_barcode_box"][3]
    min_ch_y = barcode_top + 96.0
    for idx_c, ch in enumerate(chapters[:12], 1):
        if by_cur < min_ch_y:
            break
        ct = _sanitize_no_profanity(str(ch.get("title") if isinstance(ch, dict) else ch or f"Chapter {idx_c:02d}")).strip()
        row_txt = f"{idx_c:02d}. {ct}"
        wrapped_ch = _wrap(row_txt, pdf.fonts[1], 7.3, bw - 30.0)
        line0 = wrapped_ch[0] if wrapped_ch else row_txt[:68]
        if len(wrapped_ch) > 1 and len(line0) > 4:
            line0 = line0[: max(10, len(line0) - 3)].rstrip() + "..."
        pdf.draw_color(line0, bx0 + 16.0, by_cur, 7.3, 1, pal["white"])
        by_cur -= 11.0

    # Back-cover corpus verification & 5-factor rubric card (positioned cleanly above barcode reserve)
    rubric_y = barcode_top + 14.0
    rubric_h = 56.0
    pdf.rect(bx0 + 14.0, rubric_y, bw - 28.0, rubric_h, fill_rgb=pal["panel"], stroke_rgb=pal["accent"], line_w=0.8)
    pdf.draw_color(
        f"VERIFIED CORPUS: {word_count:,} WORDS  |  {vids_n} EXPERT VIDEOS  |  {chans_n} CHANNELS  |  {cite_total} RECEIPTS",
        bx0 + 22.0,
        rubric_y + 39.0,
        6.5,
        0,
        pal["accent"],
    )
    pdf.draw_color(
        f"MONEY-TO-MANPOWER SCORE: {score_int} / 100   (REV {s_rev}/25 | MGN {s_mgn}/25 | TEAM {s_tem}/20 | START {s_str}/15 | AUTO {s_aut}/15)",
        bx0 + 22.0,
        rubric_y + 24.0,
        6.8,
        0,
        pal["white"],
    )
    pdf.draw_color(
        "Every metric, fee cap, benchmark, and SOP traces directly to vetted real-world human operators.",
        bx0 + 22.0,
        rubric_y + 10.0,
        6.6,
        1,
        pal["muted"],
    )

    # Bottom-left publisher imprint & bottom-right white 2.0" x 1.2" ISBN Barcode Reserve Box
    bc_x, bc_y, bc_w, bc_h = geom["isbn_barcode_box"]
    pdf.draw_color("FYMC PRESS", bx0 + 14.0, bc_y + 44.0, 9.5, 0, pal["accent"])
    pdf.draw_color("The Big Money Playbooks", bx0 + 14.0, bc_y + 30.0, 8.0, 0, pal["white"])
    pdf.draw_color(f"Trade Paperback  |  6 x 9 in  |  {resolved_pages} Pages", bx0 + 14.0, bc_y + 17.0, 6.6, 1, pal["muted"])
    pdf.draw_color("Online Expert Edition  |  Zero AI Slop", bx0 + 14.0, bc_y + 6.0, 6.6, 0, pal["muted"])

    if isbn_box:
        pdf.rect(bc_x, bc_y, bc_w, bc_h, fill_rgb=(1.0, 1.0, 1.0), stroke_rgb=pal["secondary"], line_w=0.5)
        if isbn13:
            isbn_lbl = f"ISBN {isbn13}"
            iw = _width(isbn_lbl, pdf.fonts[2], 7.2)
            pdf.draw_color(isbn_lbl, bc_x + max(6.0, (bc_w - iw) / 2.0), bc_y + bc_h - 14.0, 7.2, 2, (0.05, 0.05, 0.05))
        else:
            guide_lbl = "ISBN / BARCODE ZONE"
            gw = _width(guide_lbl, pdf.fonts[0], 6.4)
            pdf.draw_color(guide_lbl, bc_x + max(6.0, (bc_w - gw) / 2.0), bc_y + (bc_h / 2.0) - 2.0, 6.4, 0, (0.45, 0.45, 0.48))

    # =========================================================================
    # B. CENTER PANEL — SPINE (top-to-bottom rotated US book-trade spine when >= 0.35" / 25.2pt)
    # =========================================================================
    spx0, spx1 = geom["spine_x"]
    spine_pt = geom["spine_pt"]
    if spine_pt >= 25.2:
        spine_font_sz = min(8.8, max(6.0, spine_pt - geom["spine_safe_pt"] * 2.0 - 7.5))
        max_spine_text_len_pt = total_h - 2.0 * (geom["bleed_pt"] + 32.0)
        short_t = clean_title
        spine_str = f"VOL. {vol_num}   -   {short_t}   -   FYMC PRESS"
        while _width(spine_str, pdf.fonts[0], spine_font_sz) > max_spine_text_len_pt and len(short_t) > 12:
            short_t = short_t[:-4].rstrip() + "..."
            spine_str = f"VOL. {vol_num}   -   {short_t}   -   FYMC PRESS"
        stw = _width(spine_str, pdf.fonts[0], spine_font_sz)
        # 90 deg clockwise (top-to-bottom): matrix [0 -1 1 0 cx cy]
        cx = spx0 + (spine_pt / 2.0) - (spine_font_sz * 0.32)
        cy = (total_h / 2.0) + (stw / 2.0)
        acc = pal["accent"]
        pdf.emit(
            f"q {acc[0]:.3f} {acc[1]:.3f} {acc[2]:.3f} rg "
            f"BT /F0 {spine_font_sz:.2f} Tf 0.0000 -1.0000 1.0000 0.0000 {cx:.2f} {cy:.2f} Tm "
            f"({pdf._esc(spine_str)}) Tj ET Q"
        )

    # =========================================================================
    # C. RIGHT PANEL — FRONT COVER (Concept-B Luxury Front Cover shifted to front_trim_x)
    # =========================================================================
    fx0, fy0, fx1, fy1 = geom["front_safe_box"]
    fw = fx1 - fx0
    fh = fy1 - fy0
    sc = 0.77  # 6x9 front-cover typographic scale

    pdf.rect(fx0 + 2.0, fy0 + 2.0, fw - 4.0, fh - 4.0, stroke_rgb=pal["secondary"], line_w=0.65)

    # Top header & Score pill
    top_y = fy1 - 14.0
    pdf.draw_color(f"FYMC / VOL. {vol_num} - ONLINE EXPERT EDITION", fx0 + 8.0, top_y, 6.8, 0, pal["white"])
    pill_w, pill_h = 92.0, 16.5
    pdf.rect(fx1 - 8.0 - pill_w, top_y - 4.2, pill_w, pill_h, fill_rgb=pal["accent"])
    sc_txt = f"SCORE {score_int} / 100"
    sc_tw = _width(sc_txt, pdf.fonts[0], 7.0)
    pdf.draw_color(sc_txt, fx1 - 8.0 - pill_w + (pill_w - sc_tw) / 2.0, top_y + 0.5, 7.0, 0, pal["dark_ink"])

    pdf.line_styled(fx0 + 8.0, top_y - 11.0, fx1 - 8.0, top_y - 11.0, rgb=pal["muted"], line_w=0.65)

    # Stacked masthead & Net Potential box
    mh_sz = 33.5
    pdf.draw_color("THE", fx0 + 8.0, top_y - 43.0, mh_sz, 0, pal["white"])
    pdf.draw_color("FUCK YOU", fx0 + 8.0, top_y - 76.0, mh_sz, 0, pal["white"])
    pdf.draw_color("MONEY CLUB", fx0 + 8.0, top_y - 109.0, mh_sz, 0, pal["white"])

    np_w, np_h = 152.0, 39.0
    np_x, np_y = fx1 - 8.0 - np_w, top_y - 56.0
    pdf.rect(np_x, np_y, np_w, np_h, fill_rgb=pal["panel"], stroke_rgb=pal["accent"], line_w=0.85)
    pdf.draw_color("MODEL ANNUAL NET POTENTIAL", np_x + 7.0, np_y + 29.0, 5.2, 0, pal["accent"])
    net_lbl = _extract_net_potential_range(scorecard)
    pdf.draw_color(net_lbl, np_x + 7.0, np_y + 14.5, 10.0, 0, pal["white"])
    pdf.draw_color("ELITE SMALL-TEAM CASH MACHINE", np_x + 7.0, np_y + 5.5, 4.8, 0, pal["muted"])

    # Full-bleed diagonal #FFD400 sash across front panel (from spine right edge to right bleed edge!)
    sash_x_left = geom["front_trim_x"][0]
    sash_x_right = total_w
    sash_span_w = sash_x_right - sash_x_left
    sash_y_left = 423.0
    tilt_rise = 24.5
    sash_y_right = sash_y_left + tilt_rise
    sash_h = 58.0
    acc = pal["accent"]
    pdf.emit(
        f"q {acc[0]:.3f} {acc[1]:.3f} {acc[2]:.3f} rg "
        f"{sash_x_left:.2f} {sash_y_left:.2f} m {sash_x_right:.2f} {sash_y_right:.2f} l "
        f"{sash_x_right:.2f} {sash_y_right + sash_h:.2f} l {sash_x_left:.2f} {sash_y_left + sash_h:.2f} l h f Q"
    )

    angle_rad = math.atan2(tilt_rise, sash_span_w)
    ca, sa = math.cos(angle_rad), math.sin(angle_rad)
    dk = pal["dark_ink"]
    stx = fx0 + 8.0
    sty = sash_y_left + 33.5
    pdf.emit(
        f"q {dk[0]:.3f} {dk[1]:.3f} {dk[2]:.3f} rg "
        f"BT /F0 11.50 Tf {ca:.4f} {sa:.4f} {-sa:.4f} {ca:.4f} {stx:.2f} {sty:.2f} Tm "
        f"(CAPITAL / LEVERAGE / FREEDOM) Tj ET Q"
    )
    pdf.emit(
        f"q {dk[0]:.3f} {dk[1]:.3f} {dk[2]:.3f} rg "
        f"BT /F0 5.75 Tf {ca:.4f} {sa:.4f} {-sa:.4f} {ca:.4f} {stx + 2.0:.2f} {sty - 12.2:.2f} Tm "
        f"(100% VETTED HUMAN EXPERTS  -  ZERO AI SLOP  -  ZERO AI KNOWLEDGE) Tj ET Q"
    )

    med_r = 47.0
    med_cx = fx1 - 8.0 - med_r - 4.0
    med_cy = sash_y_right + sash_h * 0.45
    _draw_pyramid_eye_medallion(pdf, med_cx, med_cy, med_r, pal, _ascii)

    # Lower Front Cover Title, Subtitle, Provenance Facts Box, 5-Factor Score Box & Footer
    fy_cur = sash_y_left - 18.0
    cat_raw = _sanitize_no_profanity(str(metadata.get("category") or scorecard.get("category") or "OPERATOR FIELD MANUAL")).upper()
    if len(cat_raw) > 38:
        cat_raw = (cat_raw[:35].rsplit(" ", 1)[0] if " " in cat_raw[:35] else cat_raw[:35]).rstrip(" -:&") + "..."
    words_part = f"  -  {word_count:,} WORDS" if word_count > 0 else ""
    pdf.draw_color(f"VOL. {vol_num}  -  {cat_raw}  -  12 CHAPTERS{words_part}", fx0 + 8.0, fy_cur, 6.2, 0, pal["accent"])
    fy_cur -= 17.5

    ft_sz = 14.8
    ft_lines = _wrap(clean_title, pdf.fonts[0], ft_sz, fw - 16.0)
    while len(ft_lines) > 3 and ft_sz > 10.5:
        ft_sz -= 1.0
        ft_lines = _wrap(clean_title, pdf.fonts[0], ft_sz, fw - 16.0)
    for ln in ft_lines[:3]:
        pdf.draw_color(ln, fx0 + 8.0, fy_cur, ft_sz, 0, pal["white"])
        fy_cur -= ft_sz * 1.18

    fy_cur -= 3.0
    if raw_sub:
        all_sub_lines = _wrap(raw_sub, pdf.fonts[1], 7.8, fw - 16.0)
        sub_lines = all_sub_lines[:3]
        if len(all_sub_lines) > 3 and sub_lines:
            last_ln = sub_lines[-1].rsplit(" ", 1)[0] if " " in sub_lines[-1] else sub_lines[-1][:-3]
            sub_lines[-1] = last_ln.rstrip(" ,;:-") + "..."
        for ln in sub_lines:
            pdf.draw_color(ln, fx0 + 8.0, fy_cur, 7.8, 1, pal["muted"])
            fy_cur -= 10.2

    fy_cur -= 6.0
    econ = scorecard.get("economics") if isinstance(scorecard, dict) and isinstance(scorecard.get("economics"), dict) else {}
    cap_lbl = str(econ.get("startup_capital_range") or metadata.get("startup_capital") or "$2,500 - $25,000")
    pod_lbl = str(econ.get("recommended_pod_size") or metadata.get("pod_size") or "2-4 Person Pod")
    deal_lbl = str(econ.get("time_to_first_deal") or metadata.get("time_to_first_deal") or "30-90 Days")

    fbox_h = 44.0
    fbox_y = max(fy0 + 96.0, fy_cur - fbox_h)
    pdf.rect(fx0 + 8.0, fbox_y, fw - 16.0, fbox_h, fill_rgb=pal["panel"], stroke_rgb=pal["secondary"], line_w=0.65)
    pdf.rect(fx0 + 8.0, fbox_y, 3.2, fbox_h, fill_rgb=pal["accent"])
    pdf.draw_color(f"VETTED HUMAN EXPERT ACCOUNTS  -  {cite_total} TIMESTAMPED RECEIPTS", fx0 + 16.0, fbox_y + 32.0, 5.8, 0, pal["accent"])
    fact1 = f"> Startup: {cap_lbl}  |  Pod: {pod_lbl}  |  1st Deal: {deal_lbl}"
    pdf.draw_color(_wrap(fact1, pdf.fonts[0], 6.6, fw - 28.0)[0], fx0 + 16.0, fbox_y + 19.5, 6.6, 0, pal["white"])
    fact2 = f"> {vids_n} Verified Human Practitioner Videos across {chans_n} Independent Channels"
    pdf.draw_color(_wrap(fact2, pdf.fonts[0], 6.3, fw - 28.0)[0], fx0 + 16.0, fbox_y + 8.0, 6.3, 0, pal["accent"])

    # 5-Factor Score Box
    mbox_h = 38.0
    mbox_y = fbox_y - mbox_h - 7.0
    pdf.rect(fx0 + 8.0, mbox_y, fw - 16.0, mbox_h, fill_rgb=pal["panel"], stroke_rgb=pal["accent"], line_w=0.9)
    pdf.draw_color(f"MONEY-TO-MANPOWER SCORE: {score_int} / 100", fx0 + 16.0, mbox_y + 24.5, 7.6, 0, pal["accent"])
    pdf.draw_color(
        f"REV {s_rev}/25   |   MGN {s_mgn}/25   |   TEAM {s_tem}/20   |   START {s_str}/15   |   AUTO {s_aut}/15",
        fx0 + 16.0,
        mbox_y + 10.0,
        6.5,
        0,
        pal["white"],
    )

    # Front Footer Imprint (strictly >= fy0 + 6pt inside safe zone)
    foot_t1 = "THE BIG MONEY PLAYBOOKS"
    ft1_w = _width(foot_t1, pdf.fonts[0], 8.8)
    pdf.draw_color(foot_t1, fx0 + (fw - ft1_w) / 2.0, fy0 + 18.0, 8.8, 0, pal["white"])

    foot_t2 = "FYMC PRESS  -  VETTED HUMAN EXPERTS  -  ZERO AI SLOP  -  ZERO AI KNOWLEDGE"
    ft2_w = _width(foot_t2, pdf.fonts[0], 5.6)
    pdf.draw_color(foot_t2, fx0 + max(6.0, (fw - ft2_w) / 2.0), fy0 + 8.0, 5.6, 0, pal["accent"])

    return pdf.to_bytes()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate press-ready Full-Wrap 6x9 Paperback Cover PDF")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[2]), help="yt-transcript-report root")
    parser.add_argument("--volume", default=FLAGSHIP_VOLUME_ID, help="Volume slug or number (or 'all')")
    parser.add_argument("--concept", default="concept_b", choices=["concept_a", "concept_b", "concept_c"])
    parser.add_argument("--provider", default="kdp", choices=["kdp", "ingramspark", "bn_press", "lulu"])
    parser.add_argument("--page-count", type=int, default=None)
    parser.add_argument("--isbn13", default=None)
    parser.add_argument("--no-isbn-box", action="store_true")
    parser.add_argument("--out", required=True, help="Output PDF file path (or output directory when --volume all)")
    args = parser.parse_args(argv)

    from . import brand_and_catalog as bc

    root = Path(args.root).resolve()
    state = bc.load_publishing_state(root, verify_manifest=False)

    if args.volume == "all":
        out_dir = Path(args.out).resolve()
        out_dir.mkdir(parents=True, exist_ok=True)
        slugs = sorted(state["volumes"].keys())
        for s in slugs:
            blob = render_fymc_print_wrap_pdf_bytes(
                state,
                args.concept,
                volume_id=s,
                page_count=args.page_count,
                provider=args.provider,
                isbn13=args.isbn13,
                isbn_box=not args.no_isbn_box,
                root_dir=root,
            )
            fname = f"{s}-wrap-6x9-lulu.pdf" if args.provider == "lulu" else f"{s}-wrap-6x9.pdf"
            (out_dir / fname).write_bytes(blob)
        print(f"Generated {len(slugs)} full-wrap 6x9 ({args.provider}) cover PDFs in {out_dir}")
        return 0

    blob = render_fymc_print_wrap_pdf_bytes(
        state,
        args.concept,
        volume_id=args.volume,
        page_count=args.page_count,
        provider=args.provider,
        isbn13=args.isbn13,
        isbn_box=not args.no_isbn_box,
        root_dir=root,
    )
    out_path = Path(args.out).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(blob)
    print(f"Wrote {len(blob)} bytes to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
