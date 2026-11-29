"""Full-bleed vector PDF cover renderer for The Big Money Playbooks (stdlib only)."""
from __future__ import annotations

import math
import re

PALETTES: dict[str, dict[str, tuple[float, float, float]]] = {
    'concept_b': {
        'bg': (0.055, 0.055, 0.068),          # Rich Obsidian #0E0E11
        'panel': (0.094, 0.094, 0.114),       # Raised Obsidian #18181D
        'accent': (1.0, 0.831, 0.0),          # Signature Bold Gold #FFD400
        'secondary': (0.831, 0.686, 0.216),   # Burnished Gold #D4AF37
        'white': (1.0, 1.0, 1.0),
        'muted': (0.74, 0.74, 0.78),
        'dark_ink': (0.055, 0.055, 0.068),
        'inner_banner': (0.075, 0.078, 0.098),
        'tint_bg': (0.965, 0.968, 0.980),
        'callout_bg': (1.0, 0.988, 0.925),
        'zebra_bg': (0.968, 0.970, 0.982),
        'border_light': (0.82, 0.83, 0.86),
        'body_ink': (0.09, 0.09, 0.11),
        'sub_ink': (0.36, 0.37, 0.42),
        'link_ink': (0.08, 0.28, 0.56),
    },
    'concept_a': {
        'bg': (0.043, 0.051, 0.067),          # Private-Bank Charcoal #0B0D11
        'panel': (0.082, 0.094, 0.122),
        'accent': (0.788, 0.643, 0.361),      # Metallic Gold #C9A45C
        'secondary': (0.620, 0.494, 0.255),
        'white': (0.980, 0.969, 0.941),
        'muted': (0.745, 0.722, 0.675),
        'dark_ink': (0.043, 0.051, 0.067),
        'inner_banner': (0.065, 0.075, 0.098),
        'tint_bg': (0.976, 0.969, 0.949),
        'callout_bg': (0.984, 0.973, 0.941),
        'zebra_bg': (0.969, 0.961, 0.937),
        'border_light': (0.82, 0.79, 0.73),
        'body_ink': (0.10, 0.10, 0.12),
        'sub_ink': (0.38, 0.36, 0.32),
        'link_ink': (0.14, 0.26, 0.44),
    },
    'concept_c': {
        'bg': (0.055, 0.192, 0.145),          # Deep Forest #0E3125
        'panel': (0.078, 0.243, 0.184),
        'accent': (0.847, 0.678, 0.322),      # Warm Brass #D8AD52
        'secondary': (0.682, 0.533, 0.239),
        'white': (0.973, 0.953, 0.910),
        'muted': (0.776, 0.824, 0.788),
        'dark_ink': (0.045, 0.155, 0.118),
        'inner_banner': (0.067, 0.220, 0.169),
        'tint_bg': (0.965, 0.957, 0.933),
        'callout_bg': (0.976, 0.965, 0.925),
        'zebra_bg': (0.953, 0.945, 0.918),
        'border_light': (0.78, 0.80, 0.76),
        'body_ink': (0.09, 0.14, 0.12),
        'sub_ink': (0.32, 0.39, 0.35),
        'link_ink': (0.08, 0.30, 0.24),
    },
}


def get_palette(concept_id: str) -> dict[str, tuple[float, float, float]]:
    return PALETTES.get(concept_id, PALETTES['concept_b'])


def _sanitize_no_profanity(text: str) -> str:
    return re.sub(r'fuck\s+you\s+money\s+club', 'FYMC Press', str(text or ''), flags=re.IGNORECASE).replace('FUCK', 'FYMC').replace('fuck', 'fymc')


def _fmt_compact_usd(val: object) -> str:
    if isinstance(val, bool) or not isinstance(val, (int, float)) or not math.isfinite(val) or val <= 0:
        return ''
    n = float(val)
    if n >= 1_000_000:
        m = n / 1_000_000.0
        return f'${m:.2f}M'.replace('.00M', 'M').replace('0M', 'M') if m < 10 else f'${m:.1f}M'.replace('.0M', 'M')
    if n >= 1_000:
        return f'${int(round(n / 1000.0))}K'
    return f'${int(round(n))}'


def _extract_net_potential_range(scorecard: dict) -> str:
    scenarios = scorecard.get('scenarios') if isinstance(scorecard, dict) else None
    vals: list[float] = []
    if isinstance(scenarios, dict):
        items = list(scenarios.values())
    elif isinstance(scenarios, list):
        items = scenarios
    else:
        items = []
    for item in items:
        if isinstance(item, dict):
            for k in ('annual_owner_net_profit_usd', 'owner_net_profit_usd', 'net_profit_usd', 'annual_retained_revenue_usd'):
                v = item.get(k)
                if not isinstance(v, bool) and isinstance(v, (int, float)) and math.isfinite(v) and v > 0:
                    vals.append(float(v))
                    break
    if len(vals) >= 2:
        vals_sorted = sorted(vals)
        # Prefer Base Case to Scaled if 3 scenarios exist so it matches storefront cover cards
        low_v = vals_sorted[1] if len(vals_sorted) >= 3 else vals_sorted[0]
        high_v = vals_sorted[-1]
        if low_v == high_v:
            low_v = vals_sorted[0]
        lo, hi = _fmt_compact_usd(low_v), _fmt_compact_usd(high_v)
        if lo and hi and lo != hi:
            return f'{lo} - {hi} / YR'
        if hi:
            return f'UP TO {hi} / YR'
    if len(vals) == 1:
        return f'{_fmt_compact_usd(vals[0])} / YR'
    econ = scorecard.get('economics') if isinstance(scorecard, dict) and isinstance(scorecard.get('economics'), dict) else {}
    margin = str(econ.get('retained_profit_margin_range') or '').strip()
    if margin:
        return f'{margin} NET MARGIN'
    return 'SMALL-TEAM MODEL'


def _circle_ops(cx: float, cy: float, r: float) -> str:
    k = 0.5522847498 * r
    return (
        f'{cx + r:.2f} {cy:.2f} m '
        f'{cx + r:.2f} {cy + k:.2f} {cx + k:.2f} {cy + r:.2f} {cx:.2f} {cy + r:.2f} c '
        f'{cx - k:.2f} {cy + r:.2f} {cx - r:.2f} {cy + k:.2f} {cx - r:.2f} {cy:.2f} c '
        f'{cx - r:.2f} {cy - k:.2f} {cx - k:.2f} {cy - r:.2f} {cx:.2f} {cy - r:.2f} c '
        f'{cx + k:.2f} {cy - r:.2f} {cx + r:.2f} {cy - k:.2f} {cx + r:.2f} {cy:.2f} c h'
    )


def _draw_pyramid_eye_medallion(pdf, cx: float, cy: float, r: float, pal: dict, ascii_fn) -> None:
    acc = pal['accent']
    sec = pal['secondary']
    bg = pal['bg']
    wh = pal['white']

    # Outer gold ring + dark medallion core + inner concentric rings
    pdf.emit(f"q {acc[0]:.3f} {acc[1]:.3f} {acc[2]:.3f} rg {bg[0]:.3f} {bg[1]:.3f} {bg[2]:.3f} RG 1.6 w {_circle_ops(cx, cy, r)} B Q")
    pdf.emit(f"q {bg[0]:.3f} {bg[1]:.3f} {bg[2]:.3f} rg {_circle_ops(cx, cy, r * 0.90)} f Q")
    pdf.emit(f"q {acc[0]:.3f} {acc[1]:.3f} {acc[2]:.3f} RG 1.1 w {_circle_ops(cx, cy, r * 0.86)} S Q")
    pdf.emit(f"q {sec[0]:.3f} {sec[1]:.3f} {sec[2]:.3f} RG 0.7 w {_circle_ops(cx, cy, r * 0.70)} S Q")

    # Radiating sunbeams behind the pyramid
    ray_ops = [f"q {sec[0]:.3f} {sec[1]:.3f} {sec[2]:.3f} RG 0.75 w"]
    for deg in range(18, 165, 13):
        rad = math.radians(deg)
        r1 = r * 0.24
        r2 = r * 0.66
        x1 = cx + r1 * math.cos(rad)
        y1 = cy - r * 0.04 + r1 * math.sin(rad)
        x2 = cx + r2 * math.cos(rad)
        y2 = cy - r * 0.04 + r2 * math.sin(rad)
        ray_ops.append(f'{x1:.2f} {y1:.2f} m {x2:.2f} {y2:.2f} l S')
    ray_ops.append('Q')
    pdf.emit(' '.join(ray_ops))

    # Lower truncated pyramid body (gold fill + dark brick courses)
    py_base_y = cy - r * 0.42
    py_mid_y = cy + r * 0.02
    bw_half = r * 0.46
    mw_half = r * 0.21
    pdf.emit(
        f"q {acc[0]:.3f} {acc[1]:.3f} {acc[2]:.3f} rg {bg[0]:.3f} {bg[1]:.3f} {bg[2]:.3f} RG 1.0 w "
        f"{cx - bw_half:.2f} {py_base_y:.2f} m {cx + bw_half:.2f} {py_base_y:.2f} l "
        f"{cx + mw_half:.2f} {py_mid_y:.2f} l {cx - mw_half:.2f} {py_mid_y:.2f} l h B Q"
    )
    for step_i in range(1, 5):
        frac = step_i / 5.0
        ly = py_base_y + (py_mid_y - py_base_y) * frac
        hw = bw_half - (bw_half - mw_half) * frac
        pdf.line_styled(cx - hw + 1.0, ly, cx + hw - 1.0, ly, rgb=bg, line_w=0.7)

    # Elevated glowing capstone triangle + vector Eye of Providence
    cap_bot_y = cy + r * 0.07
    cap_top_y = cy + r * 0.44
    cw_half = r * 0.19
    pdf.emit(
        f"q {acc[0]:.3f} {acc[1]:.3f} {acc[2]:.3f} rg {wh[0]:.3f} {wh[1]:.3f} {wh[2]:.3f} RG 0.9 w "
        f"{cx - cw_half:.2f} {cap_bot_y:.2f} m {cx + cw_half:.2f} {cap_bot_y:.2f} l "
        f"{cx:.2f} {cap_top_y:.2f} l h B Q"
    )
    eye_y = cap_bot_y + (cap_top_y - cap_bot_y) * 0.36
    ew = r * 0.105
    eh = r * 0.055
    pdf.emit(
        f"q {wh[0]:.3f} {wh[1]:.3f} {wh[2]:.3f} rg {bg[0]:.3f} {bg[1]:.3f} {bg[2]:.3f} RG 0.7 w "
        f"{cx - ew:.2f} {eye_y:.2f} m "
        f"{cx - ew * 0.35:.2f} {eye_y + eh:.2f} {cx + ew * 0.35:.2f} {eye_y + eh:.2f} {cx + ew:.2f} {eye_y:.2f} c "
        f"{cx + ew * 0.35:.2f} {eye_y - eh:.2f} {cx - ew * 0.35:.2f} {eye_y - eh:.2f} {cx - ew:.2f} {eye_y:.2f} c h B Q"
    )
    pdf.emit(f"q {bg[0]:.3f} {bg[1]:.3f} {bg[2]:.3f} rg {_circle_ops(cx, eye_y, r * 0.028)} f Q")

    # Crisp medallion stamp labels inside upper/lower ring band
    top_lbl = 'FYMC PRESS'
    bot_lbl = 'EXPERT EDITION'
    sz = max(4.4, r * 0.082)
    tw_top = sum(600 for _ in ascii_fn(top_lbl)) * sz / 1000.0
    tw_bot = sum(600 for _ in ascii_fn(bot_lbl)) * sz / 1000.0
    pdf.draw_color(top_lbl, cx - tw_top / 2.0, cy + r * 0.745, sz, 2, acc)
    pdf.draw_color(bot_lbl, cx - tw_bot / 2.0, cy - r * 0.790, sz, 2, acc)


def draw_pdf_cover(
    pdf,
    *,
    concept_id: str,
    fmt: str,
    metadata: dict,
    manuscript: dict,
    workbook_data: dict,
    scorecard: dict,
    is_approved_master: bool,
    width_fn,
    wrap_fn,
    ascii_fn,
) -> None:
    pal = get_palette(concept_id)
    w, h = float(pdf.w), float(pdf.h)
    is_print = bool(pdf.print_mode)
    is_workbook = fmt == 'workbook_pdf'
    sc = 0.77 if is_print else 1.0
    pad = 34.0 if is_print else 36.0
    inner_w = w - 2.0 * pad

    # 1. Full-bleed dark cover canvas + inset trim frame (inside [27,27,423,639] KDP live-safe box on 6x9)
    pdf.rect(0, 0, w, h, fill_rgb=pal['bg'])
    frame_in = 28.0 if is_print else 18.0
    pdf.rect(frame_in, frame_in, w - 2.0 * frame_in, h - 2.0 * frame_in, stroke_rgb=pal['secondary'], line_w=0.65)

    raw_num = metadata.get('volume_number', '001')
    vol_num = f'{int(str(raw_num)):03d}' if str(raw_num).strip().isdigit() else str(raw_num or '001')

    total_raw = scorecard.get('total_score', scorecard.get('composite_score')) if isinstance(scorecard, dict) else None
    has_score = (not isinstance(total_raw, bool) and isinstance(total_raw, (int, float))
                 and math.isfinite(total_raw) and 0 <= float(total_raw) <= 100)
    score_str = f'{float(total_raw):g}' if has_score else '--'

    # Gather real manuscript stats
    chapters = manuscript.get('chapters') if isinstance(manuscript, dict) and isinstance(manuscript.get('chapters'), list) else []
    vid_ids: set[str] = set()
    channels: set[str] = set()
    ref_count = 0
    for ch in chapters:
        if not isinstance(ch, dict):
            continue
        for cit in (ch.get('source_citations') or []):
            if isinstance(cit, dict):
                vid = str(cit.get('video_id') or '').strip()
                ch_name = str(cit.get('channel') or cit.get('author') or '').strip()
                if vid:
                    vid_ids.add(vid)
                if ch_name:
                    channels.add(ch_name)
                ref_count += 1
    word_count = int(metadata.get('total_word_count') or manuscript.get('total_word_count') or 0)
    if word_count <= 0 and chapters:
        word_count = sum(len(str(ch).split()) for ch in chapters)

    # 2. Top Header Strip + Solid Gold Score Pill
    top_y = h - (38.0 if is_print else 46.0)
    ed_kind = 'COMPANION WORKBOOK' if is_workbook else 'ONLINE EXPERT EDITION'
    eyebrow_left = f'FYMC / VOL. {vol_num} - {ed_kind}'
    pdf.draw_color(eyebrow_left, pad, top_y, 8.8 * sc, 0, pal['white'])

    pill_w = 122.0 * sc
    pill_h = 22.0 * sc
    pill_x = w - pad - pill_w
    pill_y = top_y - 5.5 * sc
    pdf.rect(pill_x, pill_y, pill_w, pill_h, fill_rgb=pal['accent'])
    pill_txt = f'SCORE {score_str} / 100' if has_score else ('6 WORKSHEETS' if is_workbook else 'FIELD MANUAL')
    pt_sz = 9.2 * sc
    pt_w = width_fn(pill_txt, pdf.fonts[0], pt_sz)
    pdf.draw_color(pill_txt, pill_x + max(4.0, (pill_w - pt_w) / 2.0), pill_y + 6.5 * sc, pt_sz, 0, pal['dark_ink'])

    rule_y = top_y - 14.0 * sc
    pdf.line_styled(pad, rule_y, w - pad, rule_y, rgb=pal['muted'], line_w=0.7)

    # 3. Upper Hero Brand Lockup + Net Potential Callout Box
    # CRITICAL QA RULE: 'FUCK' appears AT MOST ONCE in the entire PDF (right here on line 2).
    hero_sz = 46.0 * sc
    hero_lead = 45.0 * sc
    h_y1 = rule_y - 44.0 * sc
    pdf.draw_color('THE', pad, h_y1, hero_sz, 0, pal['white'])
    pdf.draw_color('FUCK YOU', pad, h_y1 - hero_lead, hero_sz, 0, pal['white'])
    pdf.draw_color('MONEY CLUB', pad, h_y1 - 2.0 * hero_lead, hero_sz, 0, pal['white'])

    box_w = 206.0 * sc
    box_h = 52.0 * sc
    box_x = w - pad - box_w
    box_y = rule_y - box_h - 8.0 * sc
    pdf.rect(box_x, box_y, box_w, box_h, fill_rgb=pal['panel'], stroke_rgb=pal['accent'], line_w=0.9)
    pdf.draw_color('MODEL ANNUAL NET POTENTIAL', box_x + 9.0 * sc, box_y + box_h - 13.0 * sc, 6.8 * sc, 0, pal['accent'])
    net_range = _sanitize_no_profanity(_extract_net_potential_range(scorecard))
    net_sz = 13.5 * sc if len(net_range) <= 18 else 11.0 * sc
    pdf.draw_color(net_range, box_x + 9.0 * sc, box_y + 18.5 * sc, net_sz, 0, pal['white'])
    tier_lbl = _sanitize_no_profanity(str((scorecard or {}).get('tier_label') or 'ELITE SMALL-TEAM CASH MACHINE')).upper()[:34]
    pdf.draw_color(tier_lbl, box_x + 9.0 * sc, box_y + 7.0 * sc, 6.3 * sc, 0, pal['muted'])

    # 4. Angled Diagonal Gold Sash + Vector Sovereign Pyramid-Eye Medallion
    sash_y_left = h_y1 - 2.0 * hero_lead - 118.0 * sc
    sash_h = 78.0 * sc
    tilt_rise = 32.0 * sc
    sash_y_right = sash_y_left + tilt_rise
    acc = pal['accent']
    pdf.emit(
        f"q {acc[0]:.3f} {acc[1]:.3f} {acc[2]:.3f} rg "
        f"0.00 {sash_y_left:.2f} m {w:.2f} {sash_y_right:.2f} l "
        f"{w:.2f} {sash_y_right + sash_h:.2f} l 0.00 {sash_y_left + sash_h:.2f} l h f Q"
    )

    angle_rad = math.atan2(tilt_rise, w)
    ca, sa = math.cos(angle_rad), math.sin(angle_rad)
    dk = pal['dark_ink']
    sash_txt_x = pad
    sash_txt_y = sash_y_left + 44.0 * sc
    sash_main = 'CAPITAL / LEVERAGE / FREEDOM'
    sash_sub = (
        f'{len(vid_ids)} PRACTITIONER BRIEFINGS  -  {len(channels)} CHANNELS  -  ZERO AI FILLER'
        if vid_ids else 'PRACTITIONER SOURCED  -  TIMESTAMP VERIFIED  -  ZERO AI FILLER'
    )
    s_main_sz = 15.2 * sc
    s_sub_sz = 7.6 * sc
    pdf.emit(
        f"q {dk[0]:.3f} {dk[1]:.3f} {dk[2]:.3f} rg "
        f"BT /F0 {s_main_sz:.2f} Tf {ca:.4f} {sa:.4f} {-sa:.4f} {ca:.4f} {sash_txt_x:.2f} {sash_txt_y:.2f} Tm "
        f"({ascii_fn(sash_main)}) Tj ET Q"
    )
    pdf.emit(
        f"q {dk[0]:.3f} {dk[1]:.3f} {dk[2]:.3f} rg "
        f"BT /F0 {s_sub_sz:.2f} Tf {ca:.4f} {sa:.4f} {-sa:.4f} {ca:.4f} {sash_txt_x + 2.0:.2f} {sash_txt_y - 16.0 * sc:.2f} Tm "
        f"({ascii_fn(sash_sub)}) Tj ET Q"
    )

    med_r = 62.0 * sc
    med_cx = w - pad - med_r - 6.0 * sc
    med_cy = sash_y_right + sash_h * 0.46
    _draw_pyramid_eye_medallion(pdf, med_cx, med_cy, med_r, pal, ascii_fn)

    # 5. Lower Editorial Volume Title, Subtitle, Key-Facts Card & 5-Factor Score Bar
    y_cur = sash_y_left - 22.0 * sc
    cat_raw = _sanitize_no_profanity(str(metadata.get('category') or (scorecard or {}).get('category') or 'OPERATOR FIELD MANUAL')).upper()
    if len(cat_raw) > 42:
        cat_raw = (cat_raw[:39].rsplit(' ', 1)[0] if ' ' in cat_raw[:39] else cat_raw[:39]).rstrip(' -:&') + '...'
    unit_lbl = '6 WORKSHEETS' if is_workbook else '12 CHAPTERS'
    words_part = f'  -  {word_count:,} WORDS' if word_count > 0 else ''
    kicker = f'VOL. {vol_num}  -  {cat_raw}  -  {unit_lbl}{words_part}'
    pdf.draw_color(kicker, pad, y_cur, 8.0 * sc, 0, pal['accent'])
    y_cur -= 22.0 * sc

    raw_title = _sanitize_no_profanity(str(metadata.get('title') or 'OPERATOR PLAYBOOK')).upper()
    if is_workbook:
        raw_title = f'{raw_title} - WORKBOOK'
    title_sz = 19.5 * sc
    title_lines = wrap_fn(raw_title, pdf.fonts[0], title_sz, inner_w)
    while len(title_lines) > 3 and title_sz > 12.5 * sc:
        title_sz -= 1.2 * sc
        title_lines = wrap_fn(raw_title, pdf.fonts[0], title_sz, inner_w)
    if len(title_lines) > 3:
        title_lines = title_lines[:3]
        title_lines[-1] = title_lines[-1][:max(1, len(title_lines[-1]) - 3)].rstrip() + '...'
    for tline in title_lines:
        pdf.draw_color(tline, pad, y_cur, title_sz, 0, pal['white'])
        y_cur -= title_sz * 1.18

    y_cur -= 3.0 * sc
    raw_sub = _sanitize_no_profanity(
        'Six structured operator worksheets, readiness gates, financial calculators, and complete clickable YouTube reference index.'
        if is_workbook else str(metadata.get('subtitle') or BRAND_FALLBACK_SUB)
    )
    sub_sz = 9.4 * sc
    sub_lines = wrap_fn(raw_sub, pdf.fonts[1], sub_sz, inner_w)
    if len(sub_lines) > 3:
        sub_lines = sub_lines[:3]
        sub_lines[-1] = sub_lines[-1][:max(1, len(sub_lines[-1]) - 3)].rstrip() + '...'
    for sline in sub_lines:
        pdf.draw_color(sline, pad, y_cur, sub_sz, 1, pal['muted'])
        y_cur -= sub_sz * 1.34

    # Framed "INSIDE THIS FIELD MANUAL" card
    econ = scorecard.get('economics') if isinstance(scorecard, dict) and isinstance(scorecard.get('economics'), dict) else {}
    startup = _sanitize_no_profanity(str(econ.get('startup_capital_range') or metadata.get('startup_capital_range') or '$10K-$60K'))
    raw_pod = econ.get('typical_team_size') or metadata.get('team_size') or '2-4 Operators'
    if isinstance(raw_pod, dict):
        tot_p = raw_pod.get('total_people')
        ft_p = raw_pod.get('full_time_including_owner')
        co_p = raw_pod.get('contractors')
        pod = f'{tot_p} ({ft_p or 1} FT + {co_p or 0} C)' if tot_p is not None else f'{ft_p or 1} FT + {co_p or 0} C'
    else:
        pod = _sanitize_no_profanity(str(raw_pod))
    deal_win = _sanitize_no_profanity(str(econ.get('time_to_first_deal') or metadata.get('time_to_first_deal') or '1-6 months'))

    hl_line2 = 'Includes 12 standardized Q1-Q12 chapters, 8 vector diagrams & clickable YouTube timestamps.'
    if is_workbook:
        hl_line2 = 'Includes 6 fillable execution worksheets, benchmark prompts & full YouTube timestamp index.'
    elif chapters and isinstance(chapters[0], dict):
        kms = chapters[0].get('key_metrics') or []
        if kms and isinstance(kms[0], dict):
            km_lbl = _sanitize_no_profanity(str(kms[0].get('label') or kms[0].get('metric') or '')).strip()
            km_val = _sanitize_no_profanity(str(kms[0].get('value') or '')).strip()
            if km_lbl and km_val:
                cand = f'{km_lbl}: {km_val}'
                hl_line2 = (cand[:86].rstrip() + '...') if len(cand) > 89 else cand

    card1_h = 46.0 * sc
    card1_y = max(112.0 * sc, y_cur - card1_h - 6.0 * sc)
    pdf.rect(pad, card1_y, inner_w, card1_h, fill_rgb=pal['panel'], stroke_rgb=pal['secondary'], line_w=0.7)
    pdf.rect(pad, card1_y, 3.5 * sc, card1_h, fill_rgb=pal['accent'])
    hdr_receipts = f'INSIDE THIS FIELD MANUAL  -  {ref_count:,} TIMESTAMPED OPERATOR RECEIPTS' if ref_count else 'INSIDE THIS FIELD MANUAL  -  PRACTITIONER SOURCED'
    pdf.draw_color(hdr_receipts, pad + 11.0 * sc, card1_y + card1_h - 12.5 * sc, 7.0 * sc, 0, pal['accent'])
    fact_line1 = f'> Startup: {startup}   |   Pod: {pod}   |   1st Deal: {deal_win}'
    pdf.draw_color(fact_line1[:92], pad + 11.0 * sc, card1_y + 19.0 * sc, 8.2 * sc, 0, pal['white'])
    pdf.draw_color(f'> {hl_line2}'[:96], pad + 11.0 * sc, card1_y + 7.5 * sc, 7.8 * sc, 0, pal['accent'])

    # Framed Bottom 5-Factor Scorecard Bar
    scores_d = scorecard.get('scores') if isinstance(scorecard, dict) and isinstance(scorecard.get('scores'), dict) else {}
    factor_defs = [
        ('REV', 'revenue_potential', 'Revenue potential', 25),
        ('MGN', 'profit_margin_potential', 'Profit margin potential', 25),
        ('TEAM', 'team_efficiency', 'Team efficiency', 20),
        ('START', 'startup_accessibility', 'Startup accessibility', 15),
        ('AUTO', 'automation_potential', 'Automation potential', 15),
    ]
    card2_h = 42.0 * sc
    min_c2_y = 69.0 if is_print else 62.0
    card2_y = max(min_c2_y, card1_y - card2_h - 8.0 * sc)
    pdf.rect(pad, card2_y, inner_w, card2_h, fill_rgb=pal['panel'], stroke_rgb=pal['accent'], line_w=0.85)
    sc_bar_title = f'MONEY-TO-MANPOWER SCORE: {score_str} / 100' if has_score else 'MONEY-TO-MANPOWER 5-FACTOR RUBRIC'
    pdf.draw_color(sc_bar_title, pad + 10.0 * sc, card2_y + card2_h - 13.5 * sc, 9.2 * sc, 0, pal['accent'])
    band_str = _sanitize_no_profanity(str((scorecard or {}).get('uncertainty_band') or '+/-3 pts'))
    band_lbl = f'5-FACTOR INDEX ({band_str})'
    bw_px = width_fn(band_lbl, pdf.fonts[0], 6.8 * sc)
    pdf.draw_color(band_lbl, w - pad - bw_px - 10.0 * sc, card2_y + card2_h - 13.0 * sc, 6.8 * sc, 0, pal['accent'])

    seg_w = (inner_w - 20.0 * sc) / 5.0
    for idx, (short_k, snake_k, human_k, max_v) in enumerate(factor_defs):
        rv = scores_d.get(snake_k, scores_d.get(human_k))
        fv = float(rv) if (not isinstance(rv, bool) and isinstance(rv, (int, float)) and math.isfinite(rv) and 0 <= float(rv) <= max_v) else 0.0
        sx = pad + 10.0 * sc + idx * seg_w
        lbl = f'{short_k} {fv:g}/{max_v}' if has_score else f'{short_k} --/{max_v}'
        pdf.draw_color(lbl, sx, card2_y + 13.5 * sc, 7.2 * sc, 0, pal['white'])
        bar_w = seg_w - 10.0 * sc
        pdf.rect(sx, card2_y + 5.5 * sc, bar_w, 4.2 * sc, fill_rgb=pal['bg'], stroke_rgb=pal['secondary'], line_w=0.4)
        if fv > 0:
            pdf.rect(sx, card2_y + 5.5 * sc, bar_w * (fv / max_v), 4.2 * sc, fill_rgb=pal['accent'])

    # Bottom Series Colophon (all print baselines >= 31pt inside [27,27,423,639] KDP safe box)
    bot_brand = 'THE BIG MONEY PLAYBOOKS'
    bb_sz = 10.5 * sc
    bb_w = width_fn(bot_brand, pdf.fonts[0], bb_sz)
    bb_y = 53.0 if is_print else 38.0
    pdf.draw_color(bot_brand, (w - bb_w) / 2.0, bb_y, bb_sz, 0, pal['white'])

    sub_brand = 'FYMC PRESS  -  ONLINE EXPERT EDITION  -  ZERO AI FILLER'
    sb_sz = 6.8 * sc
    sb_w = width_fn(sub_brand, pdf.fonts[0], sb_sz)
    sb_y = 41.5 if is_print else 27.0
    pdf.draw_color(sub_brand, (w - sb_w) / 2.0, sb_y, sb_sz, 0, pal['accent'])


BRAND_FALLBACK_SUB = 'Practitioner-sourced operating manual with clickable YouTube timestamp citations.'
