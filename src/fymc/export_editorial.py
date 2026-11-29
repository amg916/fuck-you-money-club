"""Magazine-grade PDF editorial components: Fancy TOC, Scorecard, Chapters & Workbooks (stdlib only)."""
from __future__ import annotations

import math
import re

from .export_cover import get_palette


def _clean(text: object) -> str:
    """Sanitize inner-page text so Page 1 Cover holds the sole allowed 'FUCK' in the PDF."""
    raw = '' if text is None else str(text)
    raw = re.sub(r'the\s+fuck\s+you\s+money\s+club', 'FYMC Press', raw, flags=re.IGNORECASE)
    raw = re.sub(r'fuck\s+you\s+money\s+club', 'FYMC Press', raw, flags=re.IGNORECASE)
    raw = re.sub(r'fuck', 'FYMC', raw, flags=re.IGNORECASE)
    return raw


def _fmt_usd(val: object) -> str:
    if isinstance(val, bool) or not isinstance(val, (int, float)) or not math.isfinite(val):
        return str(val or '--')
    if abs(val - round(val)) < 1e-6:
        return f'${int(round(val)):,}'
    return f'${val:,.2f}'


def _fmt_pct(val: object) -> str:
    if isinstance(val, bool) or not isinstance(val, (int, float)) or not math.isfinite(val):
        return str(val or '--')
    return f'{float(val):g}%'


def _draw_wrapped_block(
    pdf,
    text: str,
    x: float,
    y_top: float,
    max_w: float,
    *,
    size: float = 9.8,
    font: int = 1,
    rgb: tuple[float, float, float] = (0.09, 0.09, 0.11),
    lead: float = 1.42,
    wrap_links_fn,
    width_fn,
) -> float:
    """Render wrapped lines at fixed x without triggering page breaks (caller pre-checks height)."""
    cleaned = _clean(text)
    rows = wrap_links_fn(cleaned, pdf.fonts[font], size, max_w)
    y = y_top
    for line, links in rows:
        pdf.draw_color(line, x, y, size, font, rgb)
        for s_i, e_i, uri in links:
            x1 = x + width_fn(line[:s_i], pdf.fonts[font], size)
            x2 = max(x1 + 4.0, x + width_fn(line[:e_i], pdf.fonts[font], size))
            pdf.add_link(x1, y - 2.0, x2, y + size, uri)
        y -= size * lead
    return y


def _draw_flowing_text(
    pdf,
    text: str,
    *,
    size: float = 10.0,
    font: int = 1,
    rgb: tuple[float, float, float] | None = None,
    indent: float = 0.0,
    right_pad: float = 0.0,
    lead: float = 1.44,
    after_gap: float = 6.0,
    left_bar_rgb: tuple[float, float, float] | None = None,
    wrap_links_fn,
    width_fn,
) -> None:
    pal = get_palette(pdf.concept_id)
    ink = rgb or pal['body_ink']
    cleaned = _clean(text)
    avail_w = max(40.0, pdf.usable - indent - right_pad)
    for line, links in wrap_links_fn(cleaned, pdf.fonts[font], size, avail_w):
        lh = size * lead
        pdf.need(lh + 2.0)
        tx = pdf.left + indent
        if left_bar_rgb is not None:
            pdf.rect(pdf.left + max(0.0, indent - 9.0), pdf.y - 3.0, 2.6, lh, fill_rgb=left_bar_rgb)
        pdf.draw_color(line, tx, pdf.y, size, font, ink)
        for s_i, e_i, uri in links:
            x1 = tx + width_fn(line[:s_i], pdf.fonts[font], size)
            x2 = max(x1 + 4.0, tx + width_fn(line[:e_i], pdf.fonts[font], size))
            pdf.add_link(x1, pdf.y - 2.0, x2, pdf.y + size, uri)
        pdf.y -= lh
    pdf.y -= after_gap


def _draw_section_header(pdf, title: str, *, pal: dict, sc: float = 1.0) -> None:
    clean_t = _clean(title).strip()
    if not clean_t:
        return
    sz = 12.2 * sc
    lines = pdf._wrap_plain(clean_t, 0, sz, pdf.usable - 12.0)
    block_h = len(lines) * (sz * 1.28) + 14.0
    pdf.need(block_h + 26.0)
    pdf.y -= 4.0
    bar_top = pdf.y + sz - 1.0
    total_text_h = len(lines) * (sz * 1.28)
    pdf.rect(pdf.left, bar_top - total_text_h + 2.0, 3.6, total_text_h, fill_rgb=pal['accent'])
    for ln in lines:
        pdf.draw_color(ln, pdf.left + 10.0, pdf.y, sz, 0, pal['dark_ink'])
        pdf.y -= sz * 1.28
    pdf.line_styled(pdf.left, pdf.y + 3.0, pdf.left + pdf.usable, pdf.y + 3.0, rgb=pal['border_light'], line_w=0.7)
    pdf.y -= 7.0


def _draw_sub_label(pdf, label: str, *, pal: dict, sc: float = 1.0) -> None:
    clean_l = _clean(label).upper().strip()
    if not clean_l:
        return
    pdf.need(28.0)
    pdf.y -= 2.0
    pdf.rect(pdf.left, pdf.y - 3.5, pdf.usable, 16.0 * sc, fill_rgb=pal['inner_banner'])
    pdf.rect(pdf.left, pdf.y - 3.5, 3.5, 16.0 * sc, fill_rgb=pal['accent'])
    pdf.draw_color(clean_l[:82], pdf.left + 9.0, pdf.y + (1.2 if not pdf.print_mode else 0.5), 7.8 * sc, 0, pal['accent'])
    pdf.y -= 21.0 * sc


def reserve_toc_pages(pdf, *, workbook: bool) -> list[int]:
    count = 1 if workbook else 2
    indices: list[int] = []
    for i in range(count):
        pdf.new('Contents' if i == 0 else 'Contents (Continued)')
        indices.append(len(pdf.pages) - 1)
    return indices


def fill_toc_pages(
    pdf,
    toc_page_indices: list[int],
    toc_entries: list[dict],
    *,
    concept_id: str,
    metadata: dict,
    manuscript: dict,
    is_approved_master: bool,
    workbook: bool,
    width_fn,
    wrap_fn,
) -> None:
    pal = get_palette(concept_id)
    sc = 0.84 if pdf.print_mode else 1.0
    raw_num = metadata.get('volume_number', '001')
    vol_num = f'{int(str(raw_num)):03d}' if str(raw_num).strip().isdigit() else str(raw_num or '001')
    vol_title = _clean(metadata.get('title') or 'OPERATOR PLAYBOOK').upper()
    edition_str = (
        f"OWNER-APPROVED MASTER EDITION - {concept_id.upper().replace('_', ' ')}"
        if is_approved_master
        else 'CONCEPT PREVIEW EDITION - AWAITING OWNER DESIGN APPROVAL'
    )

    # Split entries across reserved TOC pages
    if len(toc_page_indices) == 1:
        splits = [toc_entries]
    else:
        mid = min(len(toc_entries), 8)
        splits = [toc_entries[:mid], toc_entries[mid:]]

    saved_pages = pdf.pages
    saved_annots = pdf.annots
    saved_dests = pdf.page_dests
    saved_left, saved_right, saved_usable, saved_y = pdf.left, pdf.right, pdf.usable, pdf.y

    try:
        for p_ord, page_idx in enumerate(toc_page_indices):
            page_num_1based = page_idx + 1
            left = (63.0 if page_num_1based % 2 else 45.0) if pdf.print_mode else 54.0
            right = (45.0 if page_num_1based % 2 else 63.0) if pdf.print_mode else 54.0
            usable = pdf.w - left - right
            pdf.pages = [saved_pages[page_idx]]
            pdf.annots = [saved_annots[page_idx]]
            pdf.page_dests = [saved_dests[page_idx]]
            pdf.left, pdf.right, pdf.usable = left, right, usable

            y_top = pdf.h - 58.0
            if p_ord == 0:
                t_lines = wrap_fn(vol_title, pdf.fonts[0], 13.5 * sc, usable - 26.0)[:2]
                ban_h = (48.0 + len(t_lines) * 16.0) * sc
                ban_bot = y_top - ban_h
                pdf.rect(left, ban_bot, usable, ban_h, fill_rgb=pal['inner_banner'])
                pdf.rect(left, ban_bot, 4.5, ban_h, fill_rgb=pal['accent'])
                kicker = f"VOLUME {vol_num}  -  {'WORKBOOK CONTENTS' if workbook else 'TABLE OF CONTENTS'}"
                pdf.draw_color(kicker, left + 14.0, y_top - 16.0 * sc, 7.8 * sc, 0, pal['accent'])
                ty = y_top - 33.0 * sc
                for tl in t_lines:
                    pdf.draw_color(tl, left + 14.0, ty, 13.5 * sc, 0, pal['white'])
                    ty -= 15.8 * sc
                sub_k = '6 Fillable Operator Worksheets + Clickable YouTube Reference Index' if workbook else '12 Practitioner Q1-Q12 Chapters + Scorecard + Source Directory'
                pdf.draw_color(sub_k, left + 14.0, ban_bot + 8.0 * sc, 7.8 * sc, 1, pal['muted'])

                # Required Edition Status Strip (preserves test_28 exact strings)
                ed_h = 19.0 * sc
                ed_bot = ban_bot - ed_h - 6.0
                pdf.rect(left, ed_bot, usable, ed_h, fill_rgb=pal['tint_bg'], stroke_rgb=pal['border_light'], line_w=0.6)
                pdf.rect(left, ed_bot, 3.5, ed_h, fill_rgb=pal['secondary'])
                pdf.draw_color(edition_str, left + 10.0, ed_bot + 5.5 * sc, 7.4 * sc, 0, pal['dark_ink'])
                row_y = ed_bot - 10.0
            else:
                ban_h = 34.0 * sc
                ban_bot = y_top - ban_h
                pdf.rect(left, ban_bot, usable, ban_h, fill_rgb=pal['inner_banner'])
                pdf.rect(left, ban_bot, 4.5, ban_h, fill_rgb=pal['accent'])
                pdf.draw_color(f'VOLUME {vol_num}  -  TABLE OF CONTENTS (CONTINUED)', left + 14.0, ban_bot + 12.0 * sc, 9.2 * sc, 0, pal['accent'])
                row_y = ban_bot - 14.0

            entries_here = splits[p_ord] if p_ord < len(splits) else []
            avail_h = row_y - (132.0 if (p_ord == len(toc_page_indices) - 1) else 58.0)
            slot_h = min(46.0 * sc, max(31.0 * sc, avail_h / max(1, len(entries_here))))

            for entry in entries_here:
                badge = _clean(entry.get('badge') or '').upper()[:4]
                title = _clean(entry.get('title') or '')
                sub = _clean(entry.get('subtitle') or '')
                pnum = int(entry.get('page', 1))
                page_lbl = f'p. {pnum:02d}'

                badge_w = 24.0 * sc
                badge_h = 16.5 * sc
                badge_y = row_y - badge_h + 2.0
                pdf.rect(left, badge_y, badge_w, badge_h, fill_rgb=pal['inner_banner'])
                pdf.rect(left, badge_y, 2.5, badge_h, fill_rgb=pal['accent'])
                bw_txt = width_fn(badge, pdf.fonts[0], 7.6 * sc)
                pdf.draw_color(badge, left + max(3.0, (badge_w - bw_txt) / 2.0), badge_y + 4.5 * sc, 7.6 * sc, 0, pal['accent'])

                pg_sz = 9.2 * sc
                pg_w = width_fn(page_lbl, pdf.fonts[0], pg_sz)
                pg_x = left + usable - pg_w

                tx = left + badge_w + 9.0
                title_max_w = max(80.0, pg_x - tx - 16.0)
                t_sz = 9.6 * sc
                t_wrapped = wrap_fn(title, pdf.fonts[0], t_sz, title_max_w)
                t_line1 = t_wrapped[0] if t_wrapped else title
                if len(t_wrapped) > 1:
                    t_line1 = t_line1[:max(1, len(t_line1) - 3)].rstrip() + '...'

                base_y = badge_y + 4.5 * sc
                pdf.draw_color(t_line1, tx, base_y, t_sz, 0, pal['dark_ink'])
                pdf.draw_color(page_lbl, pg_x, base_y, pg_sz, 0, pal['dark_ink'])

                # Crisp dotted leader between title end and page number
                dots_start = tx + width_fn(t_line1, pdf.fonts[0], t_sz) + 6.0
                dots_end = pg_x - 6.0
                if dots_end - dots_start > 14.0:
                    dot_step = 5.2 * sc
                    dot_count = int((dots_end - dots_start) // dot_step)
                    dots_str = '. ' * max(1, min(60, dot_count // 2))
                    while dots_str and width_fn(dots_str, pdf.fonts[1], 7.5 * sc) > (dots_end - dots_start):
                        dots_str = dots_str[:-2]
                    if dots_str:
                        pdf.draw_color(dots_str, dots_start, base_y + 0.5, 7.5 * sc, 1, pal['sub_ink'])

                if sub:
                    sub_sz = 7.6 * sc
                    s_wrapped = wrap_fn(sub, pdf.fonts[1], sub_sz, usable - badge_w - 14.0)
                    s_line = s_wrapped[0] if s_wrapped else ''
                    if len(s_wrapped) > 1:
                        s_line = s_line[:max(1, len(s_line) - 3)].rstrip() + '...'
                    pdf.draw_color(s_line, tx, base_y - 11.2 * sc, sub_sz, 1, pal['sub_ink'])

                sep_y = row_y - slot_h + 5.0
                pdf.line_styled(left, sep_y, left + usable, sep_y, rgb=pal['border_light'], line_w=0.45)
                pdf.add_page_link(left, sep_y, left + usable, row_y + 4.0, pnum)
                row_y -= slot_h

            # Footer callout card on the final TOC page
            if p_ord == len(toc_page_indices) - 1 and row_y > 118.0:
                chapters = manuscript.get('chapters') if isinstance(manuscript, dict) and isinstance(manuscript.get('chapters'), list) else []
                vids, chans, ccount = set(), set(), 0
                for ch in chapters:
                    if isinstance(ch, dict):
                        for cit in (ch.get('source_citations') or []):
                            if isinstance(cit, dict):
                                if cit.get('video_id'):
                                    vids.add(str(cit['video_id']))
                                if cit.get('channel') or cit.get('author'):
                                    chans.add(str(cit.get('channel') or cit.get('author')))
                                ccount += 1
                box_h = min(56.0 * sc, row_y - 56.0)
                if box_h >= 38.0 * sc:
                    by = 56.0
                    pdf.rect(left, by, usable, box_h, fill_rgb=pal['tint_bg'], stroke_rgb=pal['secondary'], line_w=0.7)
                    pdf.rect(left, by, 4.0, box_h, fill_rgb=pal['accent'])
                    hdr = 'WORKBOOK PROVENANCE  -  100% VETTED HUMAN EXPERTS' if workbook else '100% VETTED HUMAN EXPERTS  -  ZERO AI SLOP OR AI KNOWLEDGE'
                    pdf.draw_color(hdr, left + 11.0, by + box_h - 13.0 * sc, 7.6 * sc, 0, pal['dark_ink'])
                    msg = (
                        f'Built strictly from vetted human experts (zero AI slop or AI knowledge). Every https://www.youtube.com/watch link is clickable ({ccount} timestamped video receipts).'
                        if workbook else
                        f'Every account, number, and SOP comes from real human experts ({ccount} clickable receipts across {len(vids)} vetted videos & {len(chans)} channels) - zero AI slop or synthetic AI knowledge.'
                    )
                    for idx_m, mline in enumerate(wrap_fn(msg, pdf.fonts[1], 7.6 * sc, usable - 22.0)[:2]):
                        pdf.draw_color(mline, left + 11.0, by + box_h - (24.5 + idx_m * 10.5) * sc, 7.6 * sc, 1, pal['sub_ink'])
    finally:
        pdf.pages = saved_pages
        pdf.annots = saved_annots
        pdf.page_dests = saved_dests
        pdf.left, pdf.right, pdf.usable, pdf.y = saved_left, saved_right, saved_usable, saved_y


def render_scorecard_spread(
    pdf,
    scorecard: dict,
    *,
    concept_id: str,
    rating_system_name: str,
    valid_factor_fn,
    text_fn,
    width_fn,
    wrap_fn,
    wrap_links_fn,
) -> None:
    pal = get_palette(concept_id)
    sc = 0.84 if pdf.print_mode else 1.0
    pdf.new('Money-to-Manpower Scorecard')
    sc_page = len(pdf.pages)
    pdf.toc.append(('Money-to-Manpower Scorecard', sc_page))
    pdf.toc_items.append({
        'badge': 'SC',
        'title': 'Money-to-Manpower Scorecard & 3 Scenarios',
        'subtitle': 'Five-factor rubric, capital & margin benchmarks, and Conservative / Base / Scaled P&L.',
        'page': sc_page,
    })

    sc_dict = scorecard if isinstance(scorecard, dict) else {}
    total_val = valid_factor_fn(sc_dict.get('total_score', sc_dict.get('composite_score')), 100)
    score_txt = f'{total_val:g}' if total_val is not None else '--'
    tier_txt = _clean(sc_dict.get('tier_label') or 'SMALL-TEAM OPERATOR MODEL').upper()
    band_txt = _clean(sc_dict.get('uncertainty_band') or '+/-3 pts')

    # 1. Dark Executive Scorecard Hero Banner
    ban_h = 66.0 * sc
    ban_bot = pdf.y - ban_h + 10.0
    pdf.rect(pdf.left, ban_bot, pdf.usable, ban_h, fill_rgb=pal['inner_banner'])
    pdf.rect(pdf.left, ban_bot, 4.5, ban_h, fill_rgb=pal['accent'])

    score_box_w = 94.0 * sc
    score_box_h = ban_h - 14.0 * sc
    sb_x = pdf.left + pdf.usable - score_box_w - 8.0 * sc
    sb_y = ban_bot + 7.0 * sc
    pdf.rect(sb_x, sb_y, score_box_w, score_box_h, fill_rgb=pal['bg'], stroke_rgb=pal['accent'], line_w=1.0)
    st_w = width_fn(score_txt, pdf.fonts[0], 22.0 * sc)
    pdf.draw_color(score_txt, sb_x + (score_box_w - st_w) / 2.0, sb_y + 20.0 * sc, 22.0 * sc, 0, pal['accent'])
    of_lbl = f'OUT OF 100 ({band_txt})'[:20]
    of_w = width_fn(of_lbl, pdf.fonts[0], 6.2 * sc)
    pdf.draw_color(of_lbl, sb_x + max(3.0, (score_box_w - of_w) / 2.0), sb_y + 7.0 * sc, 6.2 * sc, 0, pal['muted'])

    pdf.draw_color(_clean(rating_system_name).upper(), pdf.left + 13.0, ban_bot + ban_h - 16.0 * sc, 7.6 * sc, 0, pal['accent'])
    pdf.draw_color('Money-to-Manpower Scorecard', pdf.left + 13.0, ban_bot + ban_h - 35.0 * sc, 15.5 * sc, 0, pal['white'])
    pdf.draw_color(tier_txt[:54], pdf.left + 13.0, ban_bot + 10.0 * sc, 8.2 * sc, 0, pal['muted'])
    pdf.y = ban_bot - 10.0

    # 2. Four-Column Operating KPI Strip (when economics present)
    econ = sc_dict.get('economics') if isinstance(sc_dict.get('economics'), dict) else {}
    if econ:
        raw_pod = econ.get('typical_team_size')
        if isinstance(raw_pod, dict):
            tot_p = raw_pod.get('total_people')
            ft_p = raw_pod.get('full_time_including_owner')
            co_p = raw_pod.get('contractors')
            pod_str = f'{tot_p} ({ft_p or 1} FT + {co_p or 0} C)' if tot_p is not None else f'{ft_p or 1} FT + {co_p or 0} C'
        else:
            pod_str = _clean(raw_pod or '--')
        kpis = [
            ('STARTUP CAPITAL', _clean(econ.get('startup_capital_range') or '--')),
            ('TIME TO 1ST DEAL', _clean(econ.get('time_to_first_deal') or '--')),
            ('RETAINED MARGIN', _clean(econ.get('retained_profit_margin_range') or '--')),
            ('TYPICAL POD SIZE', pod_str),
        ]
        gap = 6.0 * sc
        kw = (pdf.usable - 3.0 * gap) / 4.0
        kh = 38.0 * sc
        ky = pdf.y - kh
        for idx_k, (klbl, kval) in enumerate(kpis):
            kx = pdf.left + idx_k * (kw + gap)
            pdf.rect(kx, ky, kw, kh, fill_rgb=pal['tint_bg'], stroke_rgb=pal['border_light'], line_w=0.6)
            pdf.rect(kx, ky + kh - 2.2, kw, 2.2, fill_rgb=pal['accent'])
            pdf.draw_color(klbl, kx + 6.0, ky + kh - 11.5 * sc, 6.2 * sc, 0, pal['sub_ink'])
            v_lines = wrap_fn(kval, pdf.fonts[0], 8.6 * sc, kw - 12.0)
            v_str = v_lines[0] if v_lines else kval
            pdf.draw_color(v_str, kx + 6.0, ky + 9.0 * sc, 8.6 * sc, 0, pal['dark_ink'])
        pdf.y = ky - 12.0

    # 3. Five-Factor Rubric Breakdown with Progress Bars & Rationales
    _draw_sub_label(pdf, 'Five-Factor Scoring Rubric', pal=pal, sc=sc)
    scores = sc_dict.get('scores')
    metrics = scores if isinstance(scores, dict) else (sc_dict.get('metrics') if isinstance(sc_dict.get('metrics'), dict) else {})
    rationale_map = sc_dict.get('score_rationale') if isinstance(sc_dict.get('score_rationale'), dict) else {}
    factors = [
        ('Revenue potential', 'revenue_potential', 25),
        ('Profit margin potential', 'profit_margin_potential', 25),
        ('Team efficiency', 'team_efficiency', 20),
        ('Startup accessibility', 'startup_accessibility', 15),
        ('Automation potential', 'automation_potential', 15),
    ] if isinstance(scores, dict) else [
        (lbl, lbl.lower().replace(' ', '_'), 100)
        for lbl in ('Capital efficiency', 'Operator workload', 'Speed to cash', 'Scalability', 'Risk control')
    ]

    for label, snake_k, maximum in factors:
        raw = metrics.get(label, metrics.get(snake_k)) if isinstance(metrics, dict) else None
        valid_val = valid_factor_fn(raw, maximum)
        assessed = valid_val is not None
        val = valid_val if assessed else 0.0
        rat_txt = _clean(rationale_map.get(snake_k) or rationale_map.get(label) or '').strip()
        rat_lines = wrap_fn(rat_txt, pdf.fonts[1], 7.8 * sc, pdf.usable - 20.0)[:2] if rat_txt else []
        card_h = (28.0 + len(rat_lines) * 10.2) * sc
        pdf.need(card_h + 6.0)
        cy = pdf.y - card_h
        pdf.rect(pdf.left, cy, pdf.usable, card_h, fill_rgb=(1.0, 1.0, 1.0), stroke_rgb=pal['border_light'], line_w=0.55)

        status_lbl = f'{val:g} / {maximum}' if assessed else 'not assessed'
        full_head = f'{label} - {status_lbl}'
        pdf.draw_color(full_head, pdf.left + 9.0, cy + card_h - 12.0 * sc, 8.8 * sc, 0, pal['dark_ink'])

        pct_str = f'{int(round(100.0 * val / maximum))}%' if assessed and maximum > 0 else '--'
        pw = width_fn(pct_str, pdf.fonts[0], 8.2 * sc)
        pdf.draw_color(pct_str, pdf.left + pdf.usable - pw - 9.0, cy + card_h - 12.0 * sc, 8.2 * sc, 0, pal['sub_ink'])

        bar_x = pdf.left + 9.0
        bar_w = pdf.usable - 18.0
        bar_y = cy + card_h - 21.0 * sc
        bar_h = 5.5 * sc
        pdf.rect(bar_x, bar_y, bar_w, bar_h, fill_rgb=pal['tint_bg'], stroke_rgb=pal['border_light'], line_w=0.4)
        if assessed and val > 0:
            fill_w = max(2.0, bar_w * (val / float(maximum)))
            pdf.rect(bar_x, bar_y, fill_w, bar_h, fill_rgb=pal['inner_banner'])
            pdf.rect(bar_x + max(0.0, fill_w - 4.0), bar_y, min(4.0, fill_w), bar_h, fill_rgb=pal['accent'])

        ry = bar_y - 10.0 * sc
        for rl in rat_lines:
            pdf.draw_color(rl, bar_x, ry, 7.8 * sc, 1, pal['sub_ink'])
            ry -= 10.0 * sc
        pdf.y = cy - 5.0 * sc

    # 4. Three Side-by-Side Operating Scenario Cards
    _draw_sub_label(pdf, 'Three Operating Scenarios', pal=pal, sc=sc)
    raw_scens = sc_dict.get('scenarios')
    if not raw_scens:
        _draw_flowing_text(pdf, 'Operating scenarios not supplied.', size=9.5 * sc, wrap_links_fn=wrap_links_fn, width_fn=width_fn)
        return

    if isinstance(raw_scens, dict):
        scen_pairs = list(raw_scens.items())
    elif isinstance(raw_scens, list):
        scen_pairs = [(f'Scenario {i + 1}', item) for i, item in enumerate(raw_scens)]
    else:
        _draw_flowing_text(pdf, text_fn(raw_scens), size=9.5 * sc, wrap_links_fn=wrap_links_fn, width_fn=width_fn)
        return

    if len(scen_pairs) >= 1 and all(isinstance(v, dict) for _, v in scen_pairs[:3]):
        cards = scen_pairs[:3]
        ncols = len(cards)
        gap = 8.0 * sc
        cw = (pdf.usable - gap * (ncols - 1)) / ncols
        ch_h = 112.0 * sc
        pdf.need(ch_h + 24.0)
        cy = pdf.y - ch_h
        assumptions: list[str] = []
        for idx_s, (s_key, s_val) in enumerate(cards):
            cx = pdf.left + idx_s * (cw + gap)
            is_mid = idx_s == 1
            pdf.rect(cx, cy, cw, ch_h, fill_rgb=pal['callout_bg'] if is_mid else pal['tint_bg'],
                     stroke_rgb=pal['accent'] if is_mid else pal['border_light'], line_w=1.0 if is_mid else 0.65)
            hdr_h = 20.0 * sc
            pdf.rect(cx, cy + ch_h - hdr_h, cw, hdr_h, fill_rgb=pal['inner_banner'])
            if is_mid:
                pdf.rect(cx, cy + ch_h - 2.6, cw, 2.6, fill_rgb=pal['accent'])
            s_title = _clean(str(s_val.get('label') or s_val.get('name') or s_key).replace('_', ' ')).upper()
            pdf.draw_color(s_title[:22], cx + 8.0, cy + ch_h - 13.8 * sc, 8.0 * sc, 0, pal['accent'] if is_mid else pal['white'])

            net_v = s_val.get('annual_owner_net_profit_usd', s_val.get('net_profit_usd'))
            gross_v = s_val.get('annual_gross_revenue_usd', s_val.get('annual_retained_revenue_usd'))
            mgn_v = s_val.get('retained_profit_margin_pct', s_val.get('net_profit_margin_pct'))
            ft_v = s_val.get('full_time_including_owner')
            con_v = s_val.get('contractors')
            tot_p = s_val.get('total_people')

            pdf.draw_color('OWNER NET PROFIT / YR', cx + 8.0, cy + ch_h - 31.0 * sc, 6.2 * sc, 0, pal['sub_ink'])
            pdf.draw_color(_fmt_usd(net_v), cx + 8.0, cy + ch_h - 46.0 * sc, 13.0 * sc, 0, pal['dark_ink'])
            pdf.line_styled(cx + 8.0, cy + ch_h - 52.0 * sc, cx + cw - 8.0, cy + ch_h - 52.0 * sc, rgb=pal['border_light'], line_w=0.5)

            rows_kv = [
                ('Gross Rev:', _fmt_usd(gross_v)),
                ('Net Margin:', _fmt_pct(mgn_v)),
                ('Team Size:', f'{tot_p} ({ft_v or 1} FT + {con_v or 0} C)' if tot_p is not None else str(ft_v or '--')),
            ]
            ry = cy + ch_h - 65.0 * sc
            for rk, rv in rows_kv:
                pdf.draw_color(rk, cx + 8.0, ry, 7.6 * sc, 1, pal['sub_ink'])
                rvw = width_fn(rv, pdf.fonts[0], 7.8 * sc)
                pdf.draw_color(rv, cx + cw - rvw - 8.0, ry, 7.8 * sc, 0, pal['dark_ink'])
                ry -= 14.5 * sc

            if s_val.get('assumption'):
                assumptions.append(_clean(str(s_val['assumption'])).strip())

        pdf.y = cy - 8.0
        unique_assumptions = list(dict.fromkeys(a for a in assumptions if a))
        for note in unique_assumptions:
            _draw_flowing_text(pdf, f'Scenario Basis: {note}', size=7.8 * sc, font=1, rgb=pal['sub_ink'],
                               lead=1.35, after_gap=4.0, wrap_links_fn=wrap_links_fn, width_fn=width_fn)
    else:
        _draw_flowing_text(pdf, text_fn(raw_scens), size=9.2 * sc, wrap_links_fn=wrap_links_fn, width_fn=width_fn)


def render_styled_table(
    pdf,
    value: object,
    *,
    pal: dict,
    aligned_cells_fn,
    text_fn,
    width_fn,
    wrap_links_fn,
) -> None:
    sc = 0.86 if pdf.print_mode else 1.0
    if not isinstance(value, dict):
        _draw_flowing_text(pdf, text_fn(value), size=9.4 * sc, left_bar_rgb=pal['accent'],
                           wrap_links_fn=wrap_links_fn, width_fn=width_fn)
        return

    caption = value.get('caption') if value.get('caption') not in (None, '') else value.get('title')
    raw_rows = list(value.get('rows', []))
    headers = list(value.get('headers') or value.get('columns') or value.get('header') or [])
    if not headers:
        for r in raw_rows:
            if isinstance(r, dict):
                for k in r:
                    if str(k) not in headers:
                        headers.append(str(k))
    if not headers and not raw_rows:
        return

    ncols = max(1, len(headers) if headers else max((len(r) if isinstance(r, (list, tuple)) else 1 for r in raw_rows), default=1))
    aligned_matrix = [aligned_cells_fn(r, headers, value.get('keys')) for r in raw_rows]

    # Compute smart proportional column widths (fixing the prior sqrt(95) < 10.0 equal-weight floor)
    weights = []
    for c_i in range(ncols):
        h_len = len(_clean(headers[c_i])) if c_i < len(headers) else 8
        max_cell = max((len(_clean(text_fn(row[c_i]))) for row in aligned_matrix if c_i < len(row)), default=8)
        eff = max(h_len * 1.25, min(max_cell, 180))
        weights.append(max(3.0, math.sqrt(eff)))
    w_sum = sum(weights) or 1.0
    min_cw = min(46.0 * sc, pdf.usable / ncols)
    raw_widths = [max(min_cw, pdf.usable * (wt / w_sum)) for wt in weights]
    scale_w = pdf.usable / sum(raw_widths)
    col_widths = [rw * scale_w for rw in raw_widths]

    pad_x = min(6.0 * sc, min(col_widths) * 0.14)
    cell_sz = max(7.2, (8.6 if ncols <= 4 else 7.9) * sc)
    hdr_sz = cell_sz
    line_h = cell_sz * 1.32

    if caption not in (None, ''):
        cap_lines = pdf._wrap_plain(_clean(text_fn(caption)), 0, max(7.8, 9.5 * sc), pdf.usable)
        pdf.need(len(cap_lines) * 13.0 + 44.0)
        for cl in cap_lines:
            pdf.draw_color(cl, pdf.left, pdf.y, max(7.8, 9.5 * sc), 0, pal['dark_ink'])
            pdf.y -= 12.5 * sc
        pdf.y -= 2.0

    # Content-based stacked fallback whenever any column interior width < 44pt or ncols > 6
    min_inner_w = min((cw - 2.0 * pad_x) for cw in col_widths)
    if ncols > 6 or min_inner_w < 44.0:
        stack_sz = max(7.5, 8.6 * sc)
        for r_idx, cells in enumerate(aligned_matrix, 1):
            rec_lines = []
            for c_i in range(ncols):
                h_lbl = _clean(headers[c_i]) if c_i < len(headers) else f'Col {c_i + 1}'
                c_txt = _clean(text_fn(cells[c_i] if c_i < len(cells) else '')).strip()
                if c_txt:
                    rec_lines.append(f'{h_lbl}: {c_txt}')
            if rec_lines:
                _draw_flowing_text(
                    pdf,
                    f'[Row {r_idx:02d}]  ' + '  |  '.join(rec_lines),
                    size=stack_sz,
                    indent=10.0,
                    left_bar_rgb=pal['accent'] if r_idx % 2 else pal['secondary'],
                    after_gap=4.5,
                    wrap_links_fn=wrap_links_fn,
                    width_fn=width_fn,
                )
        pdf.y -= 6.0 * sc
        return

    hdr_wrapped = []
    hdr_h = 0.0
    fresh_page_span = max(160.0, (pdf.h - 74.0) - pdf.bottom_limit)
    if headers:
        for c_i in range(ncols):
            htxt = _clean(headers[c_i]) if c_i < len(headers) else ''
            hw = max(12.0, col_widths[c_i] - 2.0 * pad_x)
            h_rows = wrap_links_fn(htxt, pdf.fonts[0], hdr_sz, hw)
            hdr_wrapped.append(h_rows)
        hdr_lines = max((len(x) for x in hdr_wrapped), default=1)
        raw_hdr_h = hdr_lines * (hdr_sz * 1.28) + 9.0 * sc
        if raw_hdr_h > 0.42 * fresh_page_span:
            stack_sz = max(7.5, 8.6 * sc)
            for r_idx, cells in enumerate(aligned_matrix, 1):
                rec_lines = []
                for c_i in range(ncols):
                    h_lbl = _clean(headers[c_i]) if c_i < len(headers) else f'Col {c_i + 1}'
                    c_txt = _clean(text_fn(cells[c_i] if c_i < len(cells) else '')).strip()
                    if c_txt:
                        rec_lines.append(f'{h_lbl}: {c_txt}')
                if rec_lines:
                    _draw_flowing_text(
                        pdf,
                        f'[Row {r_idx:02d}]  ' + '  |  '.join(rec_lines),
                        size=stack_sz,
                        indent=10.0,
                        left_bar_rgb=pal['accent'] if r_idx % 2 else pal['secondary'],
                        after_gap=4.5,
                        wrap_links_fn=wrap_links_fn,
                        width_fn=width_fn,
                    )
            pdf.y -= 6.0 * sc
            return
        hdr_h = raw_hdr_h

    def _paint_header(cont: bool = False) -> None:
        if not headers:
            return
        if cont:
            pdf.draw_color('(Table continued)', pdf.left, pdf.y, max(7.2, 7.6 * sc), 1, pal['sub_ink'])
            pdf.y -= 10.5 * sc
        top_y = pdf.y
        bot_y = top_y - hdr_h
        cx = pdf.left
        for c_i in range(ncols):
            cw = col_widths[c_i]
            pdf.rect(cx, bot_y, cw, hdr_h, fill_rgb=pal['inner_banner'], stroke_rgb=pal['secondary'], line_w=0.55)
            ly = top_y - hdr_sz - 3.5 * sc
            for ln, _ in hdr_wrapped[c_i]:
                pdf.draw_color(ln, cx + pad_x, ly, hdr_sz, 0, pal['accent'])
                ly -= hdr_sz * 1.28
            cx += cw
        pdf.y = bot_y

    if headers:
        if pdf.y - (hdr_h + line_h + 14.0) < pdf.bottom_limit:
            pdf.new(pdf.title)
        _paint_header(cont=False)

    for r_idx, cells in enumerate(aligned_matrix):
        while len(cells) < ncols:
            cells.append('')
        col0_ident = _clean(text_fn(cells[0])).strip()
        col_fonts = [
            0 if (c_i == 0 and ncols >= 2 and len(col0_ident) <= 48) else 1
            for c_i in range(ncols)
        ]
        wrapped_cols = [
            wrap_links_fn(_clean(text_fn(cells[c_i])), pdf.fonts[col_fonts[c_i]], cell_sz, max(12.0, col_widths[c_i] - 2.0 * pad_x))
            for c_i in range(ncols)
        ]
        total_lines = max(1, max((len(w) for w in wrapped_cols), default=1))
        row_bg = pal['zebra_bg'] if (r_idx % 2 == 1) else (1.0, 1.0, 1.0)

        def _compute_chunk(st_ln: int, avail_h: float):
            cap = max(1, int(max(line_h, avail_h - 8.5 * sc) // line_h))
            cols = [w[st_ln:st_ln + cap] for w in wrapped_cols]
            if st_ln > 0 and not cols[0] and col0_ident:
                cont_id = (col0_ident[:30].rstrip() + '... (cont.)') if len(col0_ident) > 33 else f'{col0_ident} (cont.)'
                cols[0] = wrap_links_fn(cont_id, pdf.fonts[col_fonts[0]], cell_sz, max(12.0, col_widths[0] - 2.0 * pad_x))[:min(2, cap)]
            cn = max(1, max((len(w) for w in cols), default=1))
            return cap, cols, cn, (cn * line_h + 8.0 * sc)

        start_ln = 0
        while start_ln < total_lines:
            rem_lines = total_lines - start_ln
            full_rem_h = rem_lines * line_h + 8.0 * sc
            avail_now = pdf.y - pdf.bottom_limit
            # Start a fresh page if remaining row fits on a fresh page or < 1 line fits here
            if avail_now < (line_h + 10.0 * sc) or (
                start_ln == 0 and full_rem_h > avail_now and full_rem_h <= (fresh_page_span - hdr_h - 14.0)
            ):
                pdf.new(pdf.title)
                if headers:
                    _paint_header(cont=(start_ln > 0))
                avail_now = pdf.y - pdf.bottom_limit
                if avail_now < (line_h + 8.5 * sc):
                    pdf.new(pdf.title)
                    avail_now = pdf.y - pdf.bottom_limit

            chunk_cap, chunk_cols, chunk_n, row_h = _compute_chunk(start_ln, avail_now)
            if pdf.y - row_h < pdf.bottom_limit:
                pdf.new(pdf.title)
                if headers:
                    _paint_header(cont=(start_ln > 0))
                avail_now = pdf.y - pdf.bottom_limit
                if avail_now < (line_h + 8.5 * sc):
                    pdf.new(pdf.title)
                    avail_now = pdf.y - pdf.bottom_limit
                chunk_cap, chunk_cols, chunk_n, row_h = _compute_chunk(start_ln, avail_now)

            top_y = pdf.y
            bot_y = top_y - row_h
            cx = pdf.left
            for c_i in range(ncols):
                cw = col_widths[c_i]
                pdf.rect(cx, bot_y, cw, row_h, fill_rgb=row_bg, stroke_rgb=pal['border_light'], line_w=0.5)
                ly = top_y - cell_sz - 3.2 * sc
                col_font = col_fonts[c_i]
                for ln, links in (chunk_cols[c_i] or [('', [])]):
                    pdf.draw_color(ln, cx + pad_x, ly, cell_sz, col_font, pal['body_ink'])
                    for s_i, e_i, uri in links:
                        x1 = cx + pad_x + width_fn(ln[:s_i], pdf.fonts[col_font], cell_sz)
                        x2 = max(x1 + 4.0, cx + pad_x + width_fn(ln[:e_i], pdf.fonts[col_font], cell_sz))
                        pdf.add_link(x1, ly - 2.0, x2, ly + cell_sz, uri)
                    ly -= line_h
                cx += cw
            pdf.y = bot_y
            start_ln += chunk_cap

    pdf.y -= 9.0 * sc


def _render_callout_cards(pdf, callouts_val: object, *, pal: dict, sc: float, text_fn, wrap_links_fn, width_fn) -> None:
    items = callouts_val if isinstance(callouts_val, (list, tuple)) else [callouts_val]
    for co in items:
        if isinstance(co, dict):
            head = _clean(co.get('title') or co.get('heading') or co.get('label') or co.get('kind') or 'INSIDER PRO-TIP').upper()
            body_chunks = []
            for k in ('body', 'text', 'content'):
                if co.get(k) not in (None, ''):
                    body_chunks.append(_clean(text_fn(co[k])))
            if co.get('items'):
                its = co['items'] if isinstance(co['items'], (list, tuple)) else [co['items']]
                body_chunks.extend(f'* {_clean(text_fn(x))}' for x in its if x not in (None, ''))
            body_str = '\n'.join(x for x in body_chunks if x)
        else:
            head = 'PRACTITIONER CALLOUT'
            body_str = _clean(text_fn(co))
        if not body_str and not head:
            continue
        inner_w = pdf.usable - 22.0
        b_rows = wrap_links_fn(body_str, pdf.fonts[1], 9.2 * sc, inner_w) if body_str else []
        if len(b_rows) <= 14:
            box_h = (22.0 + len(b_rows) * (9.2 * 1.38)) * sc
            pdf.need(box_h + 8.0)
            bot_y = pdf.y - box_h
            pdf.rect(pdf.left, bot_y, pdf.usable, box_h, fill_rgb=pal['callout_bg'], stroke_rgb=pal['secondary'], line_w=0.65)
            pdf.rect(pdf.left, bot_y, 4.2, box_h, fill_rgb=pal['accent'])
            pdf.draw_color(head[:78], pdf.left + 11.0, pdf.y - 12.5 * sc, 8.0 * sc, 0, pal['dark_ink'])
            _draw_wrapped_block(pdf, body_str, pdf.left + 11.0, pdf.y - 25.0 * sc, inner_w,
                                size=9.2 * sc, font=1, rgb=pal['body_ink'], lead=1.38,
                                wrap_links_fn=wrap_links_fn, width_fn=width_fn)
            pdf.y = bot_y - 8.0
        else:
            _draw_sub_label(pdf, head, pal=pal, sc=sc)
            _draw_flowing_text(pdf, body_str, size=9.3 * sc, indent=10.0, left_bar_rgb=pal['accent'],
                               wrap_links_fn=wrap_links_fn, width_fn=width_fn)


def _render_sop_cards(pdf, sop_val: object, *, pal: dict, sc: float, text_fn, wrap_links_fn, width_fn) -> None:
    raw_list = sop_val if isinstance(sop_val, (list, tuple)) else [sop_val]
    expanded = []
    for item in raw_list:
        if isinstance(item, dict) and isinstance(item.get('steps'), (list, tuple)):
            expanded.extend(item['steps'])
        else:
            expanded.append(item)
    for idx, st in enumerate(expanded, 1):
        if isinstance(st, dict):
            num_lbl = str(st.get('step') or f'{idx:02d}')
            st_title = _clean(st.get('title') or st.get('name') or f'Step {num_lbl}')
            lines_out = []
            for k, prefix in (('action', ''), ('detail', ''), ('acceptance_criteria', 'Pass Gate: ')):
                if st.get(k) not in (None, ''):
                    lines_out.append(prefix + _clean(text_fn(st[k])))
            body_str = '\n'.join(lines_out)
        else:
            num_lbl = f'{idx:02d}'
            st_title = f'Operating Step {num_lbl}'
            body_str = _clean(text_fn(st))

        inner_w = pdf.usable - 38.0
        b_rows = wrap_links_fn(body_str, pdf.fonts[1], 9.1 * sc, inner_w) if body_str else []
        if len(b_rows) <= 12:
            card_h = max(30.0 * sc, (22.0 + len(b_rows) * (9.1 * 1.36)) * sc)
            pdf.need(card_h + 6.0)
            bot_y = pdf.y - card_h
            pdf.rect(pdf.left, bot_y, pdf.usable, card_h, fill_rgb=pal['tint_bg'], stroke_rgb=pal['border_light'], line_w=0.55)
            badge_s = 20.0 * sc
            pdf.rect(pdf.left + 7.0, pdf.y - badge_s - 5.0, badge_s, badge_s, fill_rgb=pal['inner_banner'])
            nw = width_fn(num_lbl[:3], pdf.fonts[0], 7.8 * sc)
            pdf.draw_color(num_lbl[:3], pdf.left + 7.0 + max(2.0, (badge_s - nw) / 2.0), pdf.y - 18.0 * sc, 7.8 * sc, 0, pal['accent'])
            pdf.draw_color(st_title[:76], pdf.left + 32.0, pdf.y - 13.5 * sc, 9.4 * sc, 0, pal['dark_ink'])
            if body_str:
                _draw_wrapped_block(pdf, body_str, pdf.left + 32.0, pdf.y - 25.5 * sc, inner_w,
                                    size=9.1 * sc, font=1, rgb=pal['body_ink'], lead=1.36,
                                    wrap_links_fn=wrap_links_fn, width_fn=width_fn)
            pdf.y = bot_y - 6.0
        else:
            _draw_flowing_text(pdf, f'[{num_lbl}] {st_title}', size=9.6 * sc, font=0, rgb=pal['dark_ink'],
                               after_gap=2.0, wrap_links_fn=wrap_links_fn, width_fn=width_fn)
            _draw_flowing_text(pdf, body_str, size=9.1 * sc, indent=14.0, left_bar_rgb=pal['secondary'],
                               wrap_links_fn=wrap_links_fn, width_fn=width_fn)


def _render_metric_cards(pdf, metrics_val: object, *, pal: dict, sc: float, text_fn, wrap_links_fn, width_fn) -> None:
    items = metrics_val if isinstance(metrics_val, (list, tuple)) else [metrics_val]
    _draw_sub_label(pdf, 'Key Practitioner Benchmarks', pal=pal, sc=sc)
    for m in items:
        if isinstance(m, dict):
            lbl = _clean(m.get('label') or m.get('metric') or 'Benchmark').strip()
            met = _clean(m.get('metric') or '').strip()
            raw_mv = m.get('value')
            val = '' if raw_mv is None else _clean(raw_mv).strip()
            head = f'{lbl} - {met}' if (met and met.lower() != lbl.lower()) else lbl
            if val:
                head = f'{head}: {val}'
            sub_bits = []
            for k in ('context', 'note', 'source'):
                if m.get(k) not in (None, ''):
                    sub_bits.append(_clean(text_fn(m[k])).strip())
            sub_str = '  |  '.join(x for x in sub_bits if x)
            inner_w = pdf.usable - 20.0
            h_rows = wrap_links_fn(head, pdf.fonts[0], 9.3 * sc, inner_w)
            s_rows = wrap_links_fn(sub_str, pdf.fonts[1], 8.3 * sc, inner_w) if sub_str else []
            card_h = (10.0 + len(h_rows) * 12.2 + len(s_rows) * 11.0) * sc
            if card_h <= 140.0:
                pdf.need(card_h + 6.0)
                bot_y = pdf.y - card_h
                pdf.rect(pdf.left, bot_y, pdf.usable, card_h, fill_rgb=pal['tint_bg'], stroke_rgb=pal['border_light'], line_w=0.55)
                pdf.rect(pdf.left, bot_y, 3.6, card_h, fill_rgb=pal['inner_banner'])
                ny = _draw_wrapped_block(pdf, head, pdf.left + 10.0, pdf.y - 11.5 * sc, inner_w,
                                         size=9.3 * sc, font=0, rgb=pal['dark_ink'], lead=1.30,
                                         wrap_links_fn=wrap_links_fn, width_fn=width_fn)
                if sub_str:
                    _draw_wrapped_block(pdf, sub_str, pdf.left + 10.0, ny - 1.0, inner_w,
                                        size=8.3 * sc, font=1, rgb=pal['sub_ink'], lead=1.32,
                                        wrap_links_fn=wrap_links_fn, width_fn=width_fn)
                pdf.y = bot_y - 5.5
                continue
        _draw_flowing_text(pdf, text_fn(m), size=9.2 * sc, indent=10.0, left_bar_rgb=pal['accent'],
                           wrap_links_fn=wrap_links_fn, width_fn=width_fn)


def _render_citations_register(
    pdf,
    citations_list: list,
    *,
    pal: dict,
    sc: float,
    canonical_yt_fn,
    extract_ts_fn,
    fmt_hms_fn,
    text_fn,
    wrap_links_fn,
    width_fn,
) -> None:
    _draw_sub_label(pdf, 'Practitioner & Statutory Source Register', pal=pal, sc=sc)
    if not citations_list:
        _draw_flowing_text(pdf, 'No source timestamps supplied; verify before publication.', size=8.6 * sc,
                           rgb=pal['sub_ink'], wrap_links_fn=wrap_links_fn, width_fn=width_fn)
        return
    for idx_c, cit in enumerate(citations_list, 1):
        if isinstance(cit, dict):
            vid = str(cit.get('video_id') or '').strip()
            chan = _clean(cit.get('channel') or cit.get('author') or '').strip()
            vtitle = _clean(cit.get('title') or cit.get('video_title') or '').strip()
            raw_ts, ts_sec = extract_ts_fn(cit)
            raw_url = str(cit.get('url') or '').strip()
            url = canonical_yt_fn(vid, raw_ts, raw_url, ts_sec, strict=False) or raw_url
            m_t = re.search(r'[?&]t=(\d+)s\b', url)
            disp_ts = fmt_hms_fn(int(m_t.group(1))) if m_t else raw_ts

            lead_parts = [f'[{idx_c:02d}]']
            if chan:
                lead_parts.append(chan)
            if vtitle and vtitle != chan:
                lead_parts.append(f'"{vtitle}"')
            if vid and disp_ts:
                lead_parts.append(f'[{vid} @ {disp_ts}]')
            elif vid:
                lead_parts.append(f'[{vid}]')
            elif disp_ts:
                lead_parts.append(f'[{disp_ts}]')
            for sk in ('statute', 'citation', 'authority', 'jurisdiction', 'summary'):
                if cit.get(sk) not in (None, ''):
                    lead_parts.append(_clean(cit[sk]))

            _draw_flowing_text(pdf, '  -  '.join(lead_parts), size=8.4 * sc, font=0, rgb=pal['dark_ink'],
                               lead=1.32, after_gap=1.5, wrap_links_fn=wrap_links_fn, width_fn=width_fn)
            seen_notes = set()
            for nk in ('text', 'tip', 'relevance'):
                nv = _clean(cit.get(nk) or '').strip()
                if nv and nv not in seen_notes:
                    seen_notes.add(nv)
                    _draw_flowing_text(pdf, nv, size=8.1 * sc, font=1, rgb=pal['sub_ink'], indent=14.0,
                                       lead=1.32, after_gap=1.5, wrap_links_fn=wrap_links_fn, width_fn=width_fn)
            if url and url.lower().startswith(('http://', 'https://')):
                pill_lbl = f'Watch Verified Clip @ {disp_ts} ->' if disp_ts else 'Open Verified Source ->'
                pill_sz = max(7.2, 7.6 * sc)
                pw = width_fn(pill_lbl, pdf.fonts[0], pill_sz) + 14.0 * sc
                ph = 13.5 * sc
                pdf.need(ph + 14.0 * sc)
                px = pdf.left + 14.0
                py = pdf.y + 5.5 * sc - ph
                pdf.rect(px, py, pw, ph, fill_rgb=pal['tint_bg'], stroke_rgb=pal['secondary'], line_w=0.6)
                pdf.rect(px, py, 2.8, ph, fill_rgb=pal['accent'])
                pdf.draw_color(pill_lbl, px + 6.5 * sc, py + 3.8 * sc, pill_sz, 0, pal['link_ink'])
                pdf.add_link(px, py, px + pw, py + ph, url)
                pdf.y = py - 12.5 * sc
            else:
                pdf.y -= 3.0
        else:
            _draw_flowing_text(pdf, text_fn(cit), size=8.3 * sc, rgb=pal['sub_ink'],
                               after_gap=3.5, wrap_links_fn=wrap_links_fn, width_fn=width_fn)


def _parse_numeric_hint(val: object) -> float | None:
    if isinstance(val, bool):
        return None
    if isinstance(val, (int, float)) and math.isfinite(val):
        return float(val)
    s = str(val or '').replace(',', '')
    m = re.search(r'(?<![A-Za-z0-9])[-+]?\d+(?:\.\d+)?', s)
    if not m:
        return None
    num = float(m.group(0))
    after = s[m.end():m.end() + 12].lower()
    if re.match(r'^\s*(?:bn|billion)\b', after):
        num *= 1_000_000_000.0
    elif re.match(r'^\s*(?:mm|mn|million|m(?![a-z]))', after):
        num *= 1_000_000.0
    elif re.match(r'^\s*(?:thousand|k(?![a-z]))', after):
        num *= 1_000.0
    return num if math.isfinite(num) else None


def _extract_diagram_steps(diagram: dict) -> list[tuple[str, str, float | None]]:
    if not isinstance(diagram, dict):
        return [('01. RESEARCH', 'Verify Corpus', None), ('02. VALIDATE', 'Screen Deal', None), ('03. EXECUTE', 'Deploy SOP', None)]
    for key in ('stages', 'bars', 'buckets', 'nodes', 'spokes', 'weeks'):
        items = diagram.get(key)
        if isinstance(items, list) and items:
            out = []
            for idx, it in enumerate(items, 1):
                if isinstance(it, dict):
                    lbl = _clean(it.get('label') or it.get('title') or it.get('name') or it.get('phase') or it.get('week') or f'Stage {idx}')
                    raw_v = it.get('value') if it.get('value') not in (None, '') else (
                        it.get('detail') or it.get('metric') or it.get('summary') or it.get('target') or ''
                    )
                    val_s = _clean(raw_v)
                    num_v = _parse_numeric_hint(it.get('numeric_value', it.get('amount', it.get('pct', it.get('value')))))
                    out.append((lbl, val_s, num_v))
                else:
                    out.append((f'Stage {idx}', _clean(it), None))
            if out:
                return out
    return [('01. RESEARCH', 'Source Intelligence', None), ('02. VERIFY', 'Run Gate Check', None), ('03. EXECUTE', 'Deploy SOP', None)]


def _render_diagram_exhibit(pdf, index: int, record: dict, diagrams: list[dict], *, pal: dict, sc: float, wrap_fn, width_fn) -> None:
    diagram_id = record.get('diagram_id')
    diagram = next((d for d in diagrams if isinstance(d, dict) and diagram_id is not None
                    and diagram_id in (d.get('diagram_id'), d.get('id'))), None)
    if diagram is None and diagrams:
        diagram = diagrams[(index - 1) % len(diagrams)] if isinstance(diagrams[(index - 1) % len(diagrams)], dict) else {}
    diagram = diagram or {}

    ctype = _clean(diagram.get('chart_type') or 'process_flow').lower().strip()
    ctype_tag = ctype.replace('_', ' ').upper()
    d_title = _clean(diagram.get('title') or record.get('diagram') or f'Chapter {index:02d} Operating Sequence')
    d_sub = _clean(diagram.get('subtitle') or diagram.get('caption') or diagram.get('note') or diagram.get('assumptions_note') or '')
    steps = _extract_diagram_steps(diagram)
    n_steps = max(1, len(steps))
    sub_lines = wrap_fn(d_sub, pdf.fonts[1], max(7.2, 7.6 * sc), pdf.usable - 20.0)[:2] if d_sub else []
    hdr_h = 21.0 * sc
    foot_h = (len(sub_lines) * 10.0 + 8.0) * sc if sub_lines else 6.0 * sc

    if ctype == 'funnel':
        row_h = 22.0 * sc
        gap_y = 3.5 * sc
        body_h = n_steps * row_h + max(0, n_steps - 1) * gap_y + 14.0 * sc
        total_h = hdr_h + body_h + foot_h
        pdf.need(total_h + 10.0)
        bot_y = pdf.y - total_h
        pdf.rect(pdf.left, bot_y, pdf.usable, total_h, fill_rgb=pal['tint_bg'], stroke_rgb=pal['secondary'], line_w=0.7)
        pdf.rect(pdf.left, pdf.y - hdr_h, pdf.usable, hdr_h, fill_rgb=pal['inner_banner'])
        pdf.rect(pdf.left, pdf.y - hdr_h, 4.0, hdr_h, fill_rgb=pal['accent'])
        pdf.draw_color(f'EXHIBIT {index:02d}  -  CHART: FUNNEL  -  {d_title.upper()}'[:78], pdf.left + 10.0, pdf.y - 14.2 * sc, max(7.4, 7.9 * sc), 0, pal['accent'])

        cx_mid = pdf.left + pdf.usable / 2.0
        max_w = pdf.usable - 26.0
        cur_top = pdf.y - hdr_h - 7.0 * sc
        acc, ib, bd = pal['accent'], pal['inner_banner'], pal['secondary']
        for s_i, (lbl, val, _) in enumerate(steps):
            t_frac = 1.0 - (0.38 * s_i / max(1, n_steps))
            b_frac = 1.0 - (0.38 * (s_i + 0.85) / max(1, n_steps))
            wt = max_w * t_frac
            wb = max_w * b_frac
            y_hi = cur_top
            y_lo = cur_top - row_h
            fill_c = ib if s_i == 0 else (1.0, 1.0, 1.0)
            txt_c = pal['accent'] if s_i == 0 else pal['dark_ink']
            pdf.emit(
                f'q {fill_c[0]:.3f} {fill_c[1]:.3f} {fill_c[2]:.3f} rg {bd[0]:.3f} {bd[1]:.3f} {bd[2]:.3f} RG 0.7 w '
                f'{cx_mid - wt / 2:.2f} {y_hi:.2f} m {cx_mid + wt / 2:.2f} {y_hi:.2f} l '
                f'{cx_mid + wb / 2:.2f} {y_lo:.2f} l {cx_mid - wb / 2:.2f} {y_lo:.2f} l h B Q'
            )
            comb = f'{s_i + 1}. {lbl.upper()}' + (f'  ({val})' if val else '')
            clines = wrap_fn(comb, pdf.fonts[0], max(7.2, 7.5 * sc), wb - 14.0)
            ct = clines[0] if clines else comb[:48]
            cw_t = width_fn(ct, pdf.fonts[0], max(7.2, 7.5 * sc))
            pdf.draw_color(ct, cx_mid - cw_t / 2.0, y_lo + 7.2 * sc, max(7.2, 7.5 * sc), 0, txt_c)
            cur_top = y_lo - gap_y
        sy = bot_y + foot_h - 9.0 * sc

    elif ctype in ('horizontal_bars', 'waterfall', 'stacked_comparison'):
        has_any_num = any(n is not None for _, _, n in steps)
        extra_bar_h = 22.0 * sc if (ctype == 'stacked_comparison' and any((n or 0.0) > 0 for _, _, n in steps)) else 0.0
        row_h = 20.0 * sc
        gap_y = 4.0 * sc
        body_h = extra_bar_h + n_steps * row_h + max(0, n_steps - 1) * gap_y + 14.0 * sc
        total_h = hdr_h + body_h + foot_h
        pdf.need(total_h + 10.0)
        bot_y = pdf.y - total_h
        pdf.rect(pdf.left, bot_y, pdf.usable, total_h, fill_rgb=pal['tint_bg'], stroke_rgb=pal['secondary'], line_w=0.7)
        pdf.rect(pdf.left, pdf.y - hdr_h, pdf.usable, hdr_h, fill_rgb=pal['inner_banner'])
        pdf.rect(pdf.left, pdf.y - hdr_h, 4.0, hdr_h, fill_rgb=pal['accent'])
        pdf.draw_color(f'EXHIBIT {index:02d}  -  CHART: {ctype_tag}  -  {d_title.upper()}'[:78], pdf.left + 10.0, pdf.y - 14.2 * sc, max(7.4, 7.9 * sc), 0, pal['accent'])

        lbl_col_w = pdf.usable * 0.36
        bar_area_w = pdf.usable - lbl_col_w - 28.0
        bx = pdf.left + 12.0 + lbl_col_w
        cur_top = pdf.y - hdr_h - 8.0 * sc

        if not has_any_num:
            # Explicit non-quantitative categorical comparison strip (zero fabricated ratios)
            for s_i, (lbl, val, _) in enumerate(steps):
                by = cur_top - row_h
                pdf.rect(pdf.left + 9.0, by + 2.0 * sc, pdf.usable - 18.0, row_h - 4.0 * sc,
                         fill_rgb=(1.0, 1.0, 1.0), stroke_rgb=pal['border_light'], line_w=0.5)
                pdf.rect(pdf.left + 9.0, by + 2.0 * sc, 3.2, row_h - 4.0 * sc, fill_rgb=pal['accent'])
                l_str = (wrap_fn(f'{s_i + 1:02d}. {lbl}', pdf.fonts[0], max(7.2, 7.4 * sc), lbl_col_w - 6.0) or [lbl])[0]
                pdf.draw_color(l_str, pdf.left + 16.0, by + 6.5 * sc, max(7.2, 7.4 * sc), 0, pal['dark_ink'])
                pdf.line_styled(bx - 4.0, by + 4.0 * sc, bx - 4.0, by + row_h - 4.0 * sc, rgb=pal['secondary'], line_w=0.6)
                if val:
                    v_str = (wrap_fn(val, pdf.fonts[1], max(7.0, 7.2 * sc), bar_area_w - 6.0) or [val])[0]
                    pdf.draw_color(v_str, bx + 2.0, by + 6.5 * sc, max(7.0, 7.2 * sc), 1, pal['body_ink'])
                cur_top = by - gap_y
        elif ctype == 'waterfall':
            # Cumulative running-delta waterfall geometry
            cum_pts = [0.0]
            running = 0.0
            deltas = []
            for _, _, n in steps:
                d = 0.0 if n is None else float(n)
                start_v = running
                running += d
                deltas.append((start_v, running, n))
                cum_pts.append(running)
            min_v, max_v = min(cum_pts), max(cum_pts)
            span_v = (max_v - min_v) if max_v > min_v else 1.0
            prev_end_x = None
            for s_i, (lbl, val, _) in enumerate(steps):
                start_v, end_v, raw_n = deltas[s_i]
                by = cur_top - row_h
                l_str = (wrap_fn(lbl, pdf.fonts[0], max(7.2, 7.4 * sc), lbl_col_w - 8.0) or [lbl])[0]
                pdf.draw_color(l_str, pdf.left + 10.0, by + 6.5 * sc, max(7.2, 7.4 * sc), 0, pal['dark_ink'])
                pdf.rect(bx, by + 3.5 * sc, bar_area_w, row_h - 7.0 * sc, fill_rgb=(1.0, 1.0, 1.0), stroke_rgb=pal['border_light'], line_w=0.45)
                if raw_n is not None:
                    x0 = bx + bar_area_w * ((min(start_v, end_v) - min_v) / span_v)
                    x1 = bx + bar_area_w * ((max(start_v, end_v) - min_v) / span_v)
                    seg_w = x1 - x0
                    if raw_n == 0 or seg_w <= 0.0:
                        pdf.line_styled(x0, by + 3.5 * sc, x0, by + row_h - 3.5 * sc, rgb=pal['secondary'], line_w=1.2)
                    else:
                        seg_fill = pal['secondary'] if raw_n < 0 else pal['inner_banner']
                        pdf.rect(x0, by + 3.5 * sc, seg_w, row_h - 7.0 * sc, fill_rgb=seg_fill)
                        if seg_w < 0.75:
                            pdf.line_styled(x0, by + 3.5 * sc, x0, by + row_h - 3.5 * sc, rgb=seg_fill, line_w=0.75)
                        elif raw_n > 0 and seg_w >= 4.0:
                            pdf.rect(x0 + seg_w - 3.5, by + 3.5 * sc, 3.5, row_h - 7.0 * sc, fill_rgb=pal['accent'])
                    curr_anchor_x = bx + bar_area_w * ((end_v - min_v) / span_v)
                    if prev_end_x is not None:
                        pdf.line_styled(prev_end_x, by + row_h + gap_y - 3.5 * sc, prev_end_x, by + row_h - 3.5 * sc, rgb=pal['secondary'], line_w=0.75)
                    prev_end_x = curr_anchor_x
                if val:
                    v_str = (wrap_fn(val, pdf.fonts[0], max(7.0, 7.1 * sc), bar_area_w - 10.0) or [val])[0]
                    pdf.draw_color(v_str, bx + 5.0, by + 6.5 * sc, max(7.0, 7.1 * sc), 0, pal['accent'] if (raw_n or 0) > 0 and span_v > 0 and (x1 - x0) > width_fn(v_str, pdf.fonts[0], max(7.0, 7.1 * sc)) + 14.0 else pal['dark_ink'])
                cur_top = by - gap_y
        else:
            # horizontal_bars & stacked_comparison (strictly proportional zero-preserving widths)
            if ctype == 'stacked_comparison' and extra_bar_h > 0:
                pos_vals = [max(0.0, float(n or 0.0)) for _, _, n in steps]
                tot_pos = sum(pos_vals) or 1.0
                sb_y = cur_top - 15.0 * sc
                sx_cur = pdf.left + 10.0
                full_sw = pdf.usable - 20.0
                seg_palette = [pal['inner_banner'], pal['accent'], pal['secondary'], pal['border_light']]
                for seg_i, pv in enumerate(pos_vals):
                    if pv <= 0:
                        continue
                    sw = full_sw * (pv / tot_pos)
                    pdf.rect(sx_cur, sb_y, sw, 12.5 * sc, fill_rgb=seg_palette[seg_i % len(seg_palette)], stroke_rgb=(1.0, 1.0, 1.0), line_w=0.6)
                    sx_cur += sw
                cur_top = sb_y - 7.0 * sc

            abs_nums = [abs(float(n)) for _, _, n in steps if n is not None]
            max_abs = max(abs_nums) if abs_nums and max(abs_nums) > 0 else 1.0
            for s_i, (lbl, val, num_v) in enumerate(steps):
                by = cur_top - row_h
                l_str = (wrap_fn(lbl, pdf.fonts[0], max(7.2, 7.4 * sc), lbl_col_w - 8.0) or [lbl])[0]
                pdf.draw_color(l_str, pdf.left + 10.0, by + 6.5 * sc, max(7.2, 7.4 * sc), 0, pal['dark_ink'])
                pdf.rect(bx, by + 3.5 * sc, bar_area_w, row_h - 7.0 * sc, fill_rgb=(1.0, 1.0, 1.0), stroke_rgb=pal['border_light'], line_w=0.45)
                bw = 0.0
                if num_v is not None:
                    if num_v == 0:
                        pdf.line_styled(bx + 1.0, by + 3.5 * sc, bx + 1.0, by + row_h - 3.5 * sc, rgb=pal['secondary'], line_w=1.4)
                    else:
                        bw = bar_area_w * min(1.0, abs(float(num_v)) / max_abs)
                        bar_c = pal['secondary'] if num_v < 0 else pal['inner_banner']
                        pdf.rect(bx, by + 3.5 * sc, bw, row_h - 7.0 * sc, fill_rgb=bar_c)
                        if bw < 0.75:
                            pdf.line_styled(bx + bw, by + 3.5 * sc, bx + bw, by + row_h - 3.5 * sc, rgb=bar_c, line_w=0.75)
                        elif num_v > 0 and bw >= 4.0:
                            pdf.rect(bx + bw - 3.5, by + 3.5 * sc, 3.5, row_h - 7.0 * sc, fill_rgb=pal['accent'])
                if val:
                    v_str = (wrap_fn(val, pdf.fonts[0], max(7.0, 7.1 * sc), bar_area_w - 10.0) or [val])[0]
                    txt_x = bx + 5.0 if (bw == 0.0 or bw > width_fn(v_str, pdf.fonts[0], max(7.0, 7.1 * sc)) + 12.0) else min(bx + bar_area_w - width_fn(v_str, pdf.fonts[0], max(7.0, 7.1 * sc)) - 4.0, bx + bw + 5.0)
                    txt_rgb = pal['white'] if bw > width_fn(v_str, pdf.fonts[0], max(7.0, 7.1 * sc)) + 12.0 else pal['dark_ink']
                    pdf.draw_color(v_str, txt_x, by + 6.5 * sc, max(7.0, 7.1 * sc), 0, txt_rgb)
                cur_top = by - gap_y
        sy = bot_y + foot_h - 9.0 * sc

    elif ctype in ('decision_tree', 'org_architecture'):
        root_lbl, root_val, _ = steps[0]
        children = steps[1:] if len(steps) > 1 else steps
        child_rows = [children[i:i + 4] for i in range(0, len(children), 4)] or [children]
        ch_h = 38.0 * sc
        row_step_h = ch_h + 14.0 * sc
        body_h = 44.0 * sc + len(child_rows) * row_step_h
        total_h = hdr_h + body_h + foot_h
        pdf.need(total_h + 10.0)
        bot_y = pdf.y - total_h
        pdf.rect(pdf.left, bot_y, pdf.usable, total_h, fill_rgb=pal['tint_bg'], stroke_rgb=pal['secondary'], line_w=0.7)
        pdf.rect(pdf.left, pdf.y - hdr_h, pdf.usable, hdr_h, fill_rgb=pal['inner_banner'])
        pdf.rect(pdf.left, pdf.y - hdr_h, 4.0, hdr_h, fill_rgb=pal['accent'])
        pdf.draw_color(f'EXHIBIT {index:02d}  -  CHART: {ctype_tag}  -  {d_title.upper()}'[:78], pdf.left + 10.0, pdf.y - 14.2 * sc, max(7.4, 7.9 * sc), 0, pal['accent'])

        rw = min(pdf.usable * 0.56, 260.0 * sc)
        rh = 22.0 * sc
        rx = pdf.left + (pdf.usable - rw) / 2.0
        ry = pdf.y - hdr_h - 6.0 * sc - rh
        pdf.rect(rx, ry, rw, rh, fill_rgb=pal['inner_banner'], stroke_rgb=pal['accent'], line_w=0.85)
        rt = (wrap_fn(f'{root_lbl.upper()}' + (f': {root_val}' if root_val else ''), pdf.fonts[0], max(7.2, 7.5 * sc), rw - 12.0) or [root_lbl])[0]
        rt_w = width_fn(rt, pdf.fonts[0], max(7.2, 7.5 * sc))
        pdf.draw_color(rt, rx + max(4.0, (rw - rt_w) / 2.0), ry + 7.2 * sc, max(7.2, 7.5 * sc), 0, pal['accent'])

        root_cx = rx + rw / 2.0
        cur_anchor_y = ry
        gap = 7.0 * sc
        for row_children in child_rows:
            n_ch = max(1, len(row_children))
            bus_y = cur_anchor_y - 7.0 * sc
            pdf.line_styled(root_cx, cur_anchor_y, root_cx, bus_y, rgb=pal['secondary'], line_w=1.0)
            cw = (pdf.usable - 18.0 - gap * (n_ch - 1)) / n_ch
            ch_bot = bus_y - 7.0 * sc - ch_h
            first_cx = pdf.left + 9.0 + cw / 2.0
            last_cx = pdf.left + 9.0 + (n_ch - 1) * (cw + gap) + cw / 2.0
            span_lo = min(first_cx, root_cx)
            span_hi = max(last_cx, root_cx)
            if span_hi > span_lo:
                pdf.line_styled(span_lo, bus_y, span_hi, bus_y, rgb=pal['secondary'], line_w=1.0)
            for c_i, (clbl, cval, _) in enumerate(row_children):
                cx = pdf.left + 9.0 + c_i * (cw + gap)
                ccx = cx + cw / 2.0
                pdf.line_styled(ccx, bus_y, ccx, ch_bot + ch_h, rgb=pal['secondary'], line_w=1.0)
                pdf.rect(cx, ch_bot, cw, ch_h, fill_rgb=(1.0, 1.0, 1.0), stroke_rgb=pal['border_light'], line_w=0.6)
                pdf.rect(cx, ch_bot + ch_h - 2.4, cw, 2.4, fill_rgb=pal['accent'])
                for l_idx, ln in enumerate(wrap_fn(clbl.upper(), pdf.fonts[0], max(7.0, 7.2 * sc), max(20.0, cw - 8.0))[:2]):
                    pdf.draw_color(ln, cx + 4.5, ch_bot + ch_h - (11.0 + l_idx * 8.8) * sc, max(7.0, 7.2 * sc), 0, pal['dark_ink'])
                if cval:
                    vln = (wrap_fn(cval, pdf.fonts[1], max(6.8, 7.0 * sc), max(20.0, cw - 8.0)) or [''])[0]
                    pdf.draw_color(vln, cx + 4.5, ch_bot + 5.5 * sc, max(6.8, 7.0 * sc), 1, pal['sub_ink'])
            cur_anchor_y = ch_bot
        sy = bot_y + foot_h - 9.0 * sc

    else:
        # process_flow / timeline_roadmap (connected milestone cards with filled vector arrowheads)
        gap = 8.5 * sc
        cw = (pdf.usable - 18.0 - gap * (n_steps - 1)) / n_steps
        wrapped_steps = []
        max_lines = 1
        for lbl, val, _ in steps:
            lw = wrap_fn(lbl.upper(), pdf.fonts[0], max(7.1, 7.4 * sc), max(24.0, cw - 10.0))[:3]
            vw = wrap_fn(val, pdf.fonts[1], max(7.0, 7.2 * sc), max(24.0, cw - 10.0))[:3] if val else []
            wrapped_steps.append((lw, vw))
            max_lines = max(max_lines, len(lw) + len(vw))

        cards_h = max(42.0 * sc, (max_lines * 9.8 + 16.0) * sc)
        total_h = hdr_h + cards_h + 14.0 * sc + foot_h
        pdf.need(total_h + 10.0)
        bot_y = pdf.y - total_h
        pdf.rect(pdf.left, bot_y, pdf.usable, total_h, fill_rgb=pal['tint_bg'], stroke_rgb=pal['secondary'], line_w=0.7)
        pdf.rect(pdf.left, pdf.y - hdr_h, pdf.usable, hdr_h, fill_rgb=pal['inner_banner'])
        pdf.rect(pdf.left, pdf.y - hdr_h, 4.0, hdr_h, fill_rgb=pal['accent'])
        pdf.draw_color(f'EXHIBIT {index:02d}  -  CHART: TIMELINE / FLOW  -  {d_title.upper()}'[:78], pdf.left + 10.0, pdf.y - 14.2 * sc, max(7.4, 7.9 * sc), 0, pal['accent'])

        cards_top = pdf.y - hdr_h - 7.0 * sc
        cards_bot = cards_top - cards_h
        sec = pal['secondary']
        for s_i, (lw, vw) in enumerate(wrapped_steps):
            sx = pdf.left + 9.0 + s_i * (cw + gap)
            pdf.rect(sx, cards_bot, cw, cards_h, fill_rgb=(1.0, 1.0, 1.0), stroke_rgb=pal['border_light'], line_w=0.6)
            pdf.rect(sx, cards_top - 2.4, cw, 2.4, fill_rgb=pal['accent'])
            ly = cards_top - 11.5 * sc
            for ln in lw:
                pdf.draw_color(ln, sx + 5.0, ly, max(7.1, 7.4 * sc), 0, pal['dark_ink'])
                ly -= 9.5 * sc
            ly -= 1.5 * sc
            for vn in vw:
                pdf.draw_color(vn, sx + 5.0, ly, max(7.0, 7.2 * sc), 1, pal['sub_ink'])
                ly -= 9.2 * sc
            if s_i < n_steps - 1:
                mid_y = cards_bot + cards_h / 2.0
                ax1 = sx + cw + 0.8
                ax2 = sx + cw + gap - 1.0
                pdf.line_styled(ax1, mid_y, ax2, mid_y, rgb=sec, line_w=1.1)
                pdf.emit(
                    f'q {sec[0]:.3f} {sec[1]:.3f} {sec[2]:.3f} rg '
                    f'{ax2:.2f} {mid_y:.2f} m {ax2 - 3.6:.2f} {mid_y + 2.4:.2f} l '
                    f'{ax2 - 3.6:.2f} {mid_y - 2.4:.2f} l h f Q'
                )
        sy = cards_bot - 10.0 * sc

    for sl in sub_lines:
        pdf.draw_color(sl, pdf.left + 10.0, sy, max(7.2, 7.6 * sc), 1, pal['sub_ink'])
        sy -= 9.6 * sc

    pdf.y = bot_y - 9.0


def _render_generic_projected_value(pdf, val: object, *, pal: dict, sc: float, aligned_cells_fn, text_fn, width_fn, wrap_links_fn) -> None:
    if isinstance(val, dict) and 'rows' in val:
        render_styled_table(pdf, val, pal=pal, aligned_cells_fn=aligned_cells_fn,
                            text_fn=text_fn, width_fn=width_fn, wrap_links_fn=wrap_links_fn)
    elif isinstance(val, (list, tuple)):
        for item in val:
            if isinstance(item, dict) and 'rows' in item:
                render_styled_table(pdf, item, pal=pal, aligned_cells_fn=aligned_cells_fn,
                                    text_fn=text_fn, width_fn=width_fn, wrap_links_fn=wrap_links_fn)
            elif isinstance(item, dict):
                parts = []
                for k, v in item.items():
                    if v not in (None, ''):
                        parts.append(f"{str(k).replace('_', ' ').title()}: {_clean(text_fn(v))}")
                if parts:
                    _draw_flowing_text(pdf, '  |  '.join(parts), size=9.3 * sc, indent=12.0,
                                       left_bar_rgb=pal['secondary'], wrap_links_fn=wrap_links_fn, width_fn=width_fn)
            elif item not in (None, ''):
                _draw_flowing_text(pdf, f'* {_clean(text_fn(item))}', size=9.5 * sc, indent=10.0,
                                   after_gap=3.5, wrap_links_fn=wrap_links_fn, width_fn=width_fn)
    elif isinstance(val, dict):
        for k, v in val.items():
            if v not in (None, ''):
                _draw_flowing_text(pdf, f"{str(k).replace('_', ' ').title()}: {_clean(text_fn(v))}",
                                   size=9.4 * sc, indent=10.0, left_bar_rgb=pal['border_light'],
                                   after_gap=3.5, wrap_links_fn=wrap_links_fn, width_fn=width_fn)
    elif val not in (None, ''):
        _draw_flowing_text(pdf, text_fn(val), size=9.8 * sc, wrap_links_fn=wrap_links_fn, width_fn=width_fn)


def render_chapter_pages(
    pdf,
    index: int,
    raw_record: dict,
    projected: dict,
    diagrams: list[dict],
    *,
    concept_id: str,
    aligned_cells_fn,
    canonical_yt_fn,
    extract_ts_fn,
    fmt_hms_fn,
    text_fn,
    width_fn,
    wrap_fn,
    wrap_links_fn,
) -> None:
    pal = get_palette(concept_id)
    sc = 0.85 if pdf.print_mode else 1.0
    title = _clean(raw_record.get('title') or raw_record.get('name') or f'Chapter {index}')
    subtitle = _clean(projected.get('subtitle') or '')

    pdf.new(f'Ch. {index:02d} - {title[:42]}')
    ch_page = len(pdf.pages)
    pdf.toc.append((title, ch_page))
    pdf.toc_items.append({
        'badge': f'{index:02d}',
        'title': title,
        'subtitle': subtitle or _clean(projected.get('question_prompt') or ''),
        'page': ch_page,
    })

    # 1. Dramatic Dark Chapter Opener Banner
    t_lines = wrap_fn(title, pdf.fonts[0], 15.0 * sc, pdf.usable - 26.0)[:3]
    s_lines = wrap_fn(subtitle, pdf.fonts[1], 8.8 * sc, pdf.usable - 26.0)[:2] if subtitle else []
    ban_h = (32.0 + len(t_lines) * 18.0 + (len(s_lines) * 11.8 + 5.0 if s_lines else 0.0)) * sc
    ban_bot = pdf.y - ban_h + 10.0
    pdf.rect(pdf.left, ban_bot, pdf.usable, ban_h, fill_rgb=pal['inner_banner'])
    pdf.rect(pdf.left, ban_bot, 4.8, ban_h, fill_rgb=pal['accent'])
    pdf.draw_color(f'CHAPTER {index:02d} OF 12  -  OPERATOR PLAYBOOK', pdf.left + 14.0, pdf.y - 6.0 * sc, 7.6 * sc, 0, pal['accent'])
    ty = pdf.y - 24.0 * sc
    for tl in t_lines:
        pdf.draw_color(tl, pdf.left + 14.0, ty, 15.0 * sc, 0, pal['white'])
        ty -= 17.8 * sc
    if s_lines:
        ty -= 2.0 * sc
        for sl in s_lines:
            pdf.draw_color(sl, pdf.left + 14.0, ty, 8.8 * sc, 1, pal['muted'])
            ty -= 11.4 * sc
    pdf.y = ban_bot - 11.0

    handled = {'subtitle'}

    # 2. Core Operator Question Callout Ribbon
    qprompt = projected.get('question_prompt')
    if qprompt not in (None, ''):
        handled.add('question_prompt')
        _render_callout_cards(pdf, [{'title': 'CORE OPERATOR QUESTION', 'body': qprompt}],
                              pal=pal, sc=sc, text_fn=text_fn, wrap_links_fn=wrap_links_fn, width_fn=width_fn)

    # 3. Executive Briefing / Opening Hook (never prints "Executive summary not supplied.")
    for ek, elbl in (
        ('executive_summary', 'EXECUTIVE BRIEFING'),
        ('summary', 'CHAPTER SUMMARY'),
        ('opening_hook', 'PRACTITIONER OPENING'),
        ('introduction', 'INTRODUCTION'),
        ('body', ''),
        ('content', ''),
    ):
        if projected.get(ek) not in (None, ''):
            handled.add(ek)
            if elbl:
                _draw_sub_label(pdf, elbl, pal=pal, sc=sc)
            _draw_flowing_text(pdf, text_fn(projected[ek]), size=9.9 * sc,
                               left_bar_rgb=pal['secondary'] if elbl else None,
                               indent=10.0 if elbl else 0.0,
                               wrap_links_fn=wrap_links_fn, width_fn=width_fn)

    # 4. Key Practitioner Benchmarks
    if projected.get('key_metrics'):
        handled.add('key_metrics')
        _render_metric_cards(pdf, projected['key_metrics'], pal=pal, sc=sc,
                             text_fn=text_fn, wrap_links_fn=wrap_links_fn, width_fn=width_fn)

    # 5. Pull Quote
    pq = projected.get('pull_quote')
    if pq not in (None, ''):
        handled.add('pull_quote')
        if isinstance(pq, dict):
            qtxt = _clean(pq.get('text') or pq.get('quote') or '')
            attr = '  -  '.join(_clean(x) for x in (pq.get('author') or pq.get('channel'), pq.get('source'), pq.get('video_id'), pq.get('timestamp_label')) if x)
            q_full = f'"{qtxt}"' + (f'\n-- {attr}' if attr else '')
        else:
            q_full = _clean(text_fn(pq))
        q_rows = wrap_links_fn(q_full, pdf.fonts[0], 9.4 * sc, pdf.usable - 26.0)
        if q_rows and len(q_rows) <= 10:
            qh = (16.0 + len(q_rows) * 13.0) * sc
            pdf.need(qh + 8.0)
            qbot = pdf.y - qh
            pdf.rect(pdf.left, qbot, pdf.usable, qh, fill_rgb=pal['inner_banner'])
            pdf.rect(pdf.left, qbot, 4.5, qh, fill_rgb=pal['accent'])
            _draw_wrapped_block(pdf, q_full, pdf.left + 13.0, pdf.y - 13.0 * sc, pdf.usable - 26.0,
                                size=9.4 * sc, font=0, rgb=pal['white'], lead=1.36,
                                wrap_links_fn=wrap_links_fn, width_fn=width_fn)
            pdf.y = qbot - 9.0
        else:
            _draw_flowing_text(pdf, q_full, size=9.4 * sc, font=0, indent=10.0, left_bar_rgb=pal['accent'],
                               wrap_links_fn=wrap_links_fn, width_fn=width_fn)

    # 6. Chapter Sections (no raw "Sections" umbrella heading!)
    sections = projected.get('sections')
    if isinstance(sections, list) and sections:
        handled.add('sections')
        for s_idx, sec in enumerate(sections, 1):
            if not isinstance(sec, dict):
                _draw_flowing_text(pdf, text_fn(sec), size=9.8 * sc, wrap_links_fn=wrap_links_fn, width_fn=width_fn)
                continue
            s_head = sec.get('heading') or sec.get('title') or sec.get('name') or f'Section {index}.{s_idx}'
            _draw_section_header(pdf, str(s_head), pal=pal, sc=sc)
            sec_done = {'heading', 'title', 'name'}
            for pk in ('paragraphs', 'body', 'text', 'content'):
                if sec.get(pk) not in (None, ''):
                    sec_done.add(pk)
                    pval = sec[pk]
                    for para in (pval if isinstance(pval, (list, tuple)) else [pval]):
                        if para not in (None, ''):
                            _draw_flowing_text(pdf, text_fn(para), size=9.9 * sc, after_gap=6.5,
                                               wrap_links_fn=wrap_links_fn, width_fn=width_fn)
            for bk in ('bullets', 'points', 'takeaways'):
                if sec.get(bk):
                    sec_done.add(bk)
                    b_items = sec[bk] if isinstance(sec[bk], (list, tuple)) else [sec[bk]]
                    for bit in b_items:
                        if bit not in (None, ''):
                            _draw_flowing_text(pdf, f'* {_clean(text_fn(bit))}', size=9.5 * sc, indent=12.0,
                                               left_bar_rgb=pal['accent'], after_gap=4.0,
                                               wrap_links_fn=wrap_links_fn, width_fn=width_fn)
            for tk in ('tables', 'table'):
                if sec.get(tk):
                    sec_done.add(tk)
                    t_items = sec[tk] if isinstance(sec[tk], (list, tuple)) else [sec[tk]]
                    for tbl in t_items:
                        render_styled_table(pdf, tbl, pal=pal, aligned_cells_fn=aligned_cells_fn,
                                            text_fn=text_fn, width_fn=width_fn, wrap_links_fn=wrap_links_fn)
            for sk in ('sop_steps', 'sops', 'sop', 'procedures'):
                if sec.get(sk):
                    sec_done.add(sk)
                    _render_sop_cards(pdf, sec[sk], pal=pal, sc=sc, text_fn=text_fn,
                                      wrap_links_fn=wrap_links_fn, width_fn=width_fn)
            for ck in ('callouts', 'callout'):
                if sec.get(ck):
                    sec_done.add(ck)
                    _render_callout_cards(pdf, sec[ck], pal=pal, sc=sc, text_fn=text_fn,
                                          wrap_links_fn=wrap_links_fn, width_fn=width_fn)
            for extra_k, extra_v in sec.items():
                if extra_k not in sec_done and extra_v not in (None, '', [], {}):
                    _render_generic_projected_value(pdf, extra_v, pal=pal, sc=sc, aligned_cells_fn=aligned_cells_fn,
                                                    text_fn=text_fn, width_fn=width_fn, wrap_links_fn=wrap_links_fn)

    # 7. Remaining Allowlisted Chapter Keys (tables, comparison, callouts, SOPs, resources, etc.)
    cit_keys = {'statutory_citations', 'source_citations', 'citations', 'sources'}
    chk_keys = {'action_checklist', 'checklist', 'action_items', 'action_steps'}
    for key, val in projected.items():
        if key in handled or key in cit_keys or key in chk_keys or val in (None, '', [], {}):
            continue
        if key in ('tables', 'table', 'comparison'):
            for tbl in (val if isinstance(val, (list, tuple)) else [val]):
                render_styled_table(pdf, tbl, pal=pal, aligned_cells_fn=aligned_cells_fn,
                                    text_fn=text_fn, width_fn=width_fn, wrap_links_fn=wrap_links_fn)
        elif key in ('callouts', 'callout'):
            _render_callout_cards(pdf, val, pal=pal, sc=sc, text_fn=text_fn,
                                  wrap_links_fn=wrap_links_fn, width_fn=width_fn)
        elif key in ('steps', 'sop_steps', 'sops', 'sop', 'procedures'):
            _draw_section_header(pdf, 'Standard Operating Procedure', pal=pal, sc=sc)
            _render_sop_cards(pdf, val, pal=pal, sc=sc, text_fn=text_fn,
                              wrap_links_fn=wrap_links_fn, width_fn=width_fn)
        else:
            _draw_section_header(pdf, key.replace('_', ' ').title(), pal=pal, sc=sc)
            _render_generic_projected_value(pdf, val, pal=pal, sc=sc, aligned_cells_fn=aligned_cells_fn,
                                            text_fn=text_fn, width_fn=width_fn, wrap_links_fn=wrap_links_fn)

    # 8. Vector Checkbox Operator Action Checklist
    chk_items = []
    for ck in chk_keys:
        if projected.get(ck):
            cv = projected[ck]
            chk_items.extend(cv if isinstance(cv, (list, tuple)) else [cv])
    if not chk_items and (raw_record.get('action_checklist') or raw_record.get('checklist')):
        rv = raw_record.get('action_checklist') or raw_record.get('checklist')
        chk_items.extend(rv if isinstance(rv, (list, tuple)) else [rv])
    if chk_items:
        _draw_sub_label(pdf, 'Operator Action Checklist', pal=pal, sc=sc)
        for item in chk_items:
            txt_c = _clean(text_fn(item)).strip()
            if not txt_c:
                continue
            c_rows = wrap_links_fn(txt_c, pdf.fonts[1], 9.3 * sc, pdf.usable - 20.0)
            lh = 9.3 * sc * 1.40
            pdf.need(lh + 4.0)
            cb_s = 7.6 * sc
            pdf.rect(pdf.left + 2.0, pdf.y + 0.5, cb_s, cb_s, fill_rgb=(1.0, 1.0, 1.0), stroke_rgb=pal['dark_ink'], line_w=0.8)
            for r_i, (ln, links) in enumerate(c_rows):
                if r_i > 0:
                    pdf.need(lh + 2.0)
                tx = pdf.left + 15.0
                pdf.draw_color(ln, tx, pdf.y, 9.3 * sc, 1, pal['body_ink'])
                for s_i, e_i, uri in links:
                    x1 = tx + width_fn(ln[:s_i], pdf.fonts[1], 9.3 * sc)
                    x2 = max(x1 + 4.0, tx + width_fn(ln[:e_i], pdf.fonts[1], 9.3 * sc))
                    pdf.add_link(x1, pdf.y - 2.0, x2, pdf.y + 9.3 * sc, uri)
                pdf.y -= lh
            pdf.y -= 2.5
        pdf.y -= 4.0

    # 9. Operating Sequence Diagram Exhibit
    _render_diagram_exhibit(pdf, index, raw_record, diagrams, pal=pal, sc=sc, wrap_fn=wrap_fn, width_fn=width_fn)

    # 10. Bibliographic & Statutory Citation Register
    combined_cits = []
    for ckey in ('statutory_citations', 'source_citations', 'citations', 'sources'):
        cval = projected.get(ckey) if ckey in projected else raw_record.get(ckey)
        if cval:
            combined_cits.extend(cval if isinstance(cval, (list, tuple)) else [cval])
    _render_citations_register(
        pdf, combined_cits, pal=pal, sc=sc, canonical_yt_fn=canonical_yt_fn,
        extract_ts_fn=extract_ts_fn, fmt_hms_fn=fmt_hms_fn, text_fn=text_fn,
        wrap_links_fn=wrap_links_fn, width_fn=width_fn,
    )


def render_worksheet_pages(
    pdf,
    index: int,
    record: dict,
    *,
    concept_id: str,
    aligned_cells_fn,
    canonical_yt_fn,
    extract_ts_fn,
    fmt_hms_fn,
    text_fn,
    width_fn,
    wrap_fn,
    wrap_links_fn,
) -> None:
    pal = get_palette(concept_id)
    sc = 0.85 if pdf.print_mode else 1.0
    title = _clean(record.get('title') or record.get('name') or f'Worksheet {index}')
    ch_ref = _clean(record.get('chapter_ref') or f'Chapters {(index - 1) * 2 + 1}-{index * 2}')
    purpose = _clean(record.get('purpose') or record.get('executive_summary') or record.get('summary') or '')

    pdf.new(f'WS {index:02d} - {title[:40]}')
    ws_page = len(pdf.pages)
    pdf.toc.append((title, ws_page))
    pdf.toc_items.append({
        'badge': f'W{index}',
        'title': title,
        'subtitle': f'[{ch_ref}] {purpose}' if purpose else f'Companion execution worksheet ({ch_ref})',
        'page': ws_page,
    })

    # 1. Dark Worksheet Opener Banner
    t_lines = wrap_fn(title, pdf.fonts[0], 14.5 * sc, pdf.usable - 26.0)[:3]
    ban_h = (32.0 + len(t_lines) * 17.5) * sc
    ban_bot = pdf.y - ban_h + 10.0
    pdf.rect(pdf.left, ban_bot, pdf.usable, ban_h, fill_rgb=pal['inner_banner'])
    pdf.rect(pdf.left, ban_bot, 4.8, ban_h, fill_rgb=pal['accent'])
    pdf.draw_color(f'WORKSHEET {index:02d} OF 06  -  COMPANION TO {ch_ref.upper()}', pdf.left + 14.0, pdf.y - 6.0 * sc, 7.6 * sc, 0, pal['accent'])
    ty = pdf.y - 24.0 * sc
    for tl in t_lines:
        pdf.draw_color(tl, pdf.left + 14.0, ty, 14.5 * sc, 0, pal['white'])
        ty -= 17.2 * sc
    pdf.y = ban_bot - 10.0

    # 2. Worksheet Purpose Callout
    if purpose:
        _render_callout_cards(pdf, [{'title': 'WORKSHEET OBJECTIVE', 'body': purpose}],
                              pal=pal, sc=sc, text_fn=text_fn, wrap_links_fn=wrap_links_fn, width_fn=width_fn)

    # 3. Step-by-Step Instructions
    instr = record.get('instructions')
    if instr:
        _draw_sub_label(pdf, 'Operator Instructions', pal=pal, sc=sc)
        items = instr if isinstance(instr, (list, tuple)) else [instr]
        for i_num, step_txt in enumerate(items, 1):
            if step_txt not in (None, ''):
                _draw_flowing_text(pdf, f'{i_num}. {_clean(text_fn(step_txt))}', size=9.3 * sc, indent=10.0,
                                   left_bar_rgb=pal['secondary'], after_gap=4.0,
                                   wrap_links_fn=wrap_links_fn, width_fn=width_fn)

    # 4. Structured Fillable Worksheet Fields (eliminating raw dict dumps)
    fields = record.get('fields')
    if isinstance(fields, list) and fields:
        _draw_sub_label(pdf, 'Execution Inputs & Calculations', pal=pal, sc=sc)
        for f_idx, fld in enumerate(fields, 1):
            if isinstance(fld, dict):
                raw_fname = _clean(fld.get('label') or fld.get('name') or f'Field {f_idx}').strip()
                fname = raw_fname.replace('_', ' ').title() if ('_' in raw_fname and raw_fname == raw_fname.lower()) else raw_fname
                ftype = _clean(fld.get('type') or 'input').upper()
                fprompt = '' if fld.get('prompt') is None and fld.get('description') is None else _clean(fld.get('prompt') if fld.get('prompt') is not None else fld.get('description'))
                fex = '' if fld.get('example') is None else _clean(fld.get('example'))
                inner_w = pdf.usable - 20.0
                p_rows = wrap_links_fn(fprompt, pdf.fonts[1], 8.9 * sc, inner_w) if fprompt else []
                e_rows = wrap_links_fn(f'Benchmark / Example: {fex}', pdf.fonts[1], 8.0 * sc, inner_w) if fex else []
                write_lines = 2 if ftype in ('NUMBER', 'CURRENCY', 'PERCENT', 'DATE', 'DECISION', 'BOOLEAN') else 3
                write_h = write_lines * 18.0 * sc
                box_h = (22.0 + len(p_rows) * 12.0 + len(e_rows) * 10.6) * sc + write_h + 8.0 * sc
                if box_h <= 260.0:
                    pdf.need(box_h + 7.0)
                    bot_y = pdf.y - box_h
                    pdf.rect(pdf.left, bot_y, pdf.usable, box_h, fill_rgb=(1.0, 1.0, 1.0), stroke_rgb=pal['border_light'], line_w=0.65)
                    hdr_h = 18.0 * sc
                    pdf.rect(pdf.left, pdf.y - hdr_h, pdf.usable, hdr_h, fill_rgb=pal['tint_bg'])
                    pdf.rect(pdf.left, pdf.y - hdr_h, 3.6, hdr_h, fill_rgb=pal['accent'])
                    pdf.draw_color(f'{f_idx:02d}. {fname}'[:68], pdf.left + 9.0, pdf.y - 12.5 * sc, 8.8 * sc, 0, pal['dark_ink'])
                    tw = width_fn(ftype[:16], pdf.fonts[0], 6.8 * sc)
                    pdf.draw_color(ftype[:16], pdf.left + pdf.usable - tw - 9.0, pdf.y - 12.2 * sc, 6.8 * sc, 0, pal['sub_ink'])

                    cy = pdf.y - hdr_h - 11.0 * sc
                    if fprompt:
                        cy = _draw_wrapped_block(pdf, fprompt, pdf.left + 10.0, cy, inner_w,
                                                 size=8.9 * sc, font=1, rgb=pal['body_ink'], lead=1.34,
                                                 wrap_links_fn=wrap_links_fn, width_fn=width_fn)
                    if fex:
                        cy = _draw_wrapped_block(pdf, f'Benchmark / Example: {fex}', pdf.left + 10.0, cy - 1.0, inner_w,
                                                 size=8.0 * sc, font=1, rgb=pal['sub_ink'], lead=1.30,
                                                 wrap_links_fn=wrap_links_fn, width_fn=width_fn)
                    # Ruled write-in lines inside the field box
                    line_y = bot_y + write_h - 10.0 * sc
                    for _ in range(write_lines):
                        pdf.line_styled(pdf.left + 10.0, line_y, pdf.left + pdf.usable - 10.0, line_y,
                                        rgb=pal['border_light'], line_w=0.65)
                        line_y -= 17.5 * sc
                    pdf.y = bot_y - 7.0
                    continue
            _draw_flowing_text(pdf, text_fn(fld), size=9.0 * sc, indent=10.0, wrap_links_fn=wrap_links_fn, width_fn=width_fn)

    # Render any synthetic/extra keys (e.g. body, tables, notes in unit tests) while skipping internal IDs
    skip_ws = {
        'worksheet_id', 'id', 'number', 'title', 'name', 'chapter_ref', 'purpose',
        'executive_summary', 'summary', 'instructions', 'fields', 'completion_gate',
        'action_checklist', 'checklist', 'statutory_citations', 'source_citations', 'citations', 'sources',
    }
    for k, v in record.items():
        if k not in skip_ws and v not in (None, '', [], {}):
            _draw_section_header(pdf, k.replace('_', ' ').title(), pal=pal, sc=sc)
            _render_generic_projected_value(pdf, v, pal=pal, sc=sc, aligned_cells_fn=aligned_cells_fn,
                                            text_fn=text_fn, width_fn=width_fn, wrap_links_fn=wrap_links_fn)

    # 5. Completion Gate OR Checklist + Dedicated Notes Box
    gate = _clean(record.get('completion_gate') or '').strip()
    if gate:
        _render_callout_cards(pdf, [{'title': 'WORKSHEET COMPLETION GATE (PASS BEFORE ADVANCING)', 'body': gate}],
                              pal=pal, sc=sc, text_fn=text_fn, wrap_links_fn=wrap_links_fn, width_fn=width_fn)

    chk = record.get('action_checklist') or record.get('checklist')
    if chk:
        _draw_sub_label(pdf, 'Operator Sign-Off Checklist', pal=pal, sc=sc)
        for item in (chk if isinstance(chk, (list, tuple)) else [chk]):
            _draw_flowing_text(pdf, f'[ ] {_clean(text_fn(item))}', size=9.0 * sc, indent=8.0,
                               after_gap=3.0, wrap_links_fn=wrap_links_fn, width_fn=width_fn)

    # Field notes box if worksheet did not have structured fields
    if not fields:
        notes_h = 110.0 * sc
        pdf.need(notes_h + 16.0)
        nbot = pdf.y - notes_h
        pdf.rect(pdf.left, nbot, pdf.usable, notes_h, fill_rgb=(1.0, 1.0, 1.0), stroke_rgb=pal['border_light'], line_w=0.65)
        pdf.draw_color('OPERATOR NOTES & CALCULATIONS', pdf.left + 10.0, pdf.y - 13.0 * sc, 7.6 * sc, 0, pal['sub_ink'])
        for off in range(28, int(notes_h) - 8, 18):
            pdf.line_styled(pdf.left + 10.0, pdf.y - off, pdf.left + pdf.usable - 10.0, pdf.y - off, rgb=pal['border_light'], line_w=0.55)
        pdf.y = nbot - 8.0

    ws_cits = []
    for ckey in ('statutory_citations', 'source_citations', 'citations', 'sources'):
        if record.get(ckey):
            cv = record[ckey]
            ws_cits.extend(cv if isinstance(cv, (list, tuple)) else [cv])
    if ws_cits:
        _render_citations_register(
            pdf, ws_cits, pal=pal, sc=sc, canonical_yt_fn=canonical_yt_fn,
            extract_ts_fn=extract_ts_fn, fmt_hms_fn=fmt_hms_fn, text_fn=text_fn,
            wrap_links_fn=wrap_links_fn, width_fn=width_fn,
        )


def render_workbook_ref_index(
    pdf,
    chapters: list,
    *,
    concept_id: str,
    canonical_yt_fn,
    extract_ts_fn,
    fmt_hms_fn,
    text_fn,
    width_fn,
    wrap_links_fn,
) -> None:
    pal = get_palette(concept_id)
    sc = 0.85 if pdf.print_mode else 1.0
    pdf.new('Expert YouTube Reference Index')
    ix_page = len(pdf.pages)
    pdf.toc.append(('Expert YouTube Reference Index', ix_page))
    pdf.toc_items.append({
        'badge': 'IX',
        'title': 'Expert YouTube Deep-Link Reference Index',
        'subtitle': 'Complete clickable chapter-by-chapter video timestamp directory.',
        'page': ix_page,
    })

    ban_h = 44.0 * sc
    ban_bot = pdf.y - ban_h + 10.0
    pdf.rect(pdf.left, ban_bot, pdf.usable, ban_h, fill_rgb=pal['inner_banner'])
    pdf.rect(pdf.left, ban_bot, 4.8, ban_h, fill_rgb=pal['accent'])
    pdf.draw_color('WORKBOOK REFERENCE DIRECTORY', pdf.left + 14.0, pdf.y - 6.0 * sc, 7.6 * sc, 0, pal['accent'])
    pdf.draw_color('Expert YouTube Deep-Link Reference Index', pdf.left + 14.0, pdf.y - 23.0 * sc, 13.8 * sc, 0, pal['white'])
    pdf.y = ban_bot - 12.0

    for ch_idx, ch in enumerate(chapters, 1):
        if isinstance(ch, dict) and ch.get('source_citations'):
            _draw_section_header(pdf, f"Chapter {ch_idx:02d}: {_clean(ch.get('title', ''))}", pal=pal, sc=sc)
            cits = ch['source_citations'] if isinstance(ch['source_citations'], (list, tuple)) else [ch['source_citations']]
            _render_citations_register(
                pdf, list(cits), pal=pal, sc=sc, canonical_yt_fn=canonical_yt_fn,
                extract_ts_fn=extract_ts_fn, fmt_hms_fn=fmt_hms_fn, text_fn=text_fn,
                wrap_links_fn=wrap_links_fn, width_fn=width_fn,
            )


def render_appendix_pages(
    pdf,
    appendix_data: dict,
    *,
    concept_id: str,
    aligned_cells_fn,
    text_fn,
    width_fn,
    wrap_links_fn,
) -> None:
    pal = get_palette(concept_id)
    sc = 0.85 if pdf.print_mode else 1.0
    pdf.new('Appendix - Source Directory')
    ap_page = len(pdf.pages)
    pdf.toc.append(('Appendix / Practitioner Source Directory', ap_page))
    pdf.toc_items.append({
        'badge': 'AP',
        'title': 'Appendix: Practitioner Source Directory',
        'subtitle': 'Corpus summary, cited operator channels, and full timestamp reference register.',
        'page': ap_page,
    })

    ban_h = 46.0 * sc
    ban_bot = pdf.y - ban_h + 10.0
    pdf.rect(pdf.left, ban_bot, pdf.usable, ban_h, fill_rgb=pal['inner_banner'])
    pdf.rect(pdf.left, ban_bot, 4.8, ban_h, fill_rgb=pal['accent'])
    pdf.draw_color('APPENDIX  -  VERIFIED PRACTITIONER CORPUS', pdf.left + 14.0, pdf.y - 6.0 * sc, 7.6 * sc, 0, pal['accent'])
    pdf.draw_color('Practitioner Source Directory', pdf.left + 14.0, pdf.y - 24.0 * sc, 14.5 * sc, 0, pal['white'])
    pdf.y = ban_bot - 12.0

    summary = appendix_data.get('practitioner_corpus_summary')
    comp_url = str(appendix_data.get('interactive_companion_url') or '').strip()
    if summary:
        _render_callout_cards(
            pdf,
            [{'title': 'CORPUS PROVENANCE SUMMARY', 'body': summary}],
            pal=pal, sc=sc, text_fn=text_fn, wrap_links_fn=wrap_links_fn, width_fn=width_fn,
        )
        if comp_url.lower().startswith(('http://', 'https://')):
            pill_lbl = 'Open Interactive Companion Edition ->'
            pw = width_fn(pill_lbl, pdf.fonts[0], max(7.4, 8.0 * sc)) + 16.0 * sc
            ph = 15.0 * sc
            pdf.need(ph + 15.0 * sc)
            py = pdf.y + 4.5 * sc - ph
            pdf.rect(pdf.left, py, pw, ph, fill_rgb=pal['tint_bg'], stroke_rgb=pal['secondary'], line_w=0.65)
            pdf.rect(pdf.left, py, 3.0, ph, fill_rgb=pal['accent'])
            pdf.draw_color(pill_lbl, pdf.left + 7.5 * sc, py + 4.4 * sc, max(7.4, 8.0 * sc), 0, pal['link_ink'])
            pdf.add_link(pdf.left, py, pdf.left + pw, py + ph, comp_url)
            pdf.y = py - 14.0 * sc

    channels = appendix_data.get('cited_practitioner_channels')
    if channels:
        _draw_sub_label(pdf, 'Cited Practitioner Channels', pal=pal, sc=sc)
        _draw_flowing_text(pdf, str(channels), size=max(7.6, 9.0 * sc), indent=8.0, left_bar_rgb=pal['secondary'],
                           wrap_links_fn=wrap_links_fn, width_fn=width_fn)

    reg = appendix_data.get('complete_chapter_reference_register')
    if isinstance(reg, list) and reg:
        _draw_sub_label(pdf, 'Complete Chapter Reference Register', pal=pal, sc=sc)
        for entry in reg:
            entry_s = _clean(str(entry))
            if ']: ' in entry_s:
                head_p, rest_p = entry_s.split(']: ', 1)
                _draw_flowing_text(pdf, head_p + ']', size=max(7.6, 8.8 * sc), font=0, rgb=pal['dark_ink'],
                                   after_gap=2.5, wrap_links_fn=wrap_links_fn, width_fn=width_fn)
                for ref_item in rest_p.split(' | '):
                    ri = ref_item.strip()
                    m_u = re.search(r'\s+(https?://\S+)\s*$', ri)
                    if m_u:
                        cite_lbl = ri[:m_u.start()].strip()
                        cite_url = m_u.group(1).strip()
                        disp_line = f'* {cite_lbl}   [Watch Clip ->]'
                        rows_r = wrap_links_fn(disp_line, pdf.fonts[1], max(7.3, 8.0 * sc), pdf.usable - 12.0)
                        lh = max(7.3, 8.0 * sc) * 1.32
                        for r_i, (ln, _) in enumerate(rows_r):
                            pdf.need(lh + 2.0)
                            tx = pdf.left + 10.0
                            pdf.draw_color(ln, tx, pdf.y, max(7.3, 8.0 * sc), 1, pal['body_ink'])
                            if r_i == len(rows_r) - 1:
                                lw_ln = width_fn(ln, pdf.fonts[1], max(7.3, 8.0 * sc))
                                pdf.add_link(tx, pdf.y - 2.0, tx + max(24.0, lw_ln), pdf.y + max(7.3, 8.0 * sc), cite_url)
                            pdf.y -= lh
                        pdf.y -= 1.5
                    else:
                        _draw_flowing_text(pdf, f'* {ri}', size=max(7.3, 8.0 * sc), font=1, rgb=pal['body_ink'],
                                           indent=10.0, lead=1.30, after_gap=2.0,
                                           wrap_links_fn=wrap_links_fn, width_fn=width_fn)
                pdf.y -= 3.0
            else:
                _draw_flowing_text(pdf, entry_s, size=max(7.4, 8.4 * sc), wrap_links_fn=wrap_links_fn, width_fn=width_fn)

    for extra_k in ('supplementary_appendix', 'supplementary_sources'):
        if appendix_data.get(extra_k) not in (None, '', [], {}):
            _draw_section_header(pdf, extra_k.replace('_', ' ').title(), pal=pal, sc=sc)
            _render_generic_projected_value(pdf, appendix_data[extra_k], pal=pal, sc=sc,
                                            aligned_cells_fn=aligned_cells_fn, text_fn=text_fn,
                                            width_fn=width_fn, wrap_links_fn=wrap_links_fn)


def render_colophon_page(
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
) -> None:
    """Append a restrained interior Edition Colophon & Verification Summary Page using strictly verified metadata."""
    pal = get_palette(concept_id)
    sc = 0.85 if pdf.print_mode else 1.0
    is_wb = fmt == 'workbook_pdf'
    raw_num = metadata.get('volume_number', '001')
    vol_num = f'{int(str(raw_num)):03d}' if str(raw_num).strip().isdigit() else str(raw_num or '001')
    vol_title = _clean(metadata.get('title') or 'Operator Playbook')

    pdf.new('Edition Colophon')
    col_page = len(pdf.pages)
    pdf.toc.append(('Edition Colophon & Provenance', col_page))
    pdf.toc_items.append({
        'badge': 'CL',
        'title': 'Edition Colophon & Provenance',
        'subtitle': 'Verified corpus statistics, edition format specifications, and publisher imprint.',
        'page': col_page,
    })

    ban_h = 52.0 * sc
    ban_bot = pdf.y - ban_h + 10.0
    pdf.rect(pdf.left, ban_bot, pdf.usable, ban_h, fill_rgb=pal['inner_banner'])
    pdf.rect(pdf.left, ban_bot, 4.8, ban_h, fill_rgb=pal['accent'])
    pdf.draw_color(f'EDITION PROVENANCE & IMPRINT  -  VOLUME {vol_num}', pdf.left + 14.0, pdf.y - 6.0 * sc, max(7.4, 7.8 * sc), 0, pal['accent'])
    pdf.draw_color('COLOPHON & CORPUS VERIFICATION', pdf.left + 14.0, pdf.y - 25.0 * sc, 14.2 * sc, 0, pal['white'])
    pdf.draw_color('FYMC Press  -  The Big Money Playbooks', pdf.left + 14.0, ban_bot + 9.0 * sc, max(7.4, 8.2 * sc), 1, pal['muted'])
    pdf.y = ban_bot - 16.0

    chapters = manuscript.get('chapters') if isinstance(manuscript, dict) and isinstance(manuscript.get('chapters'), list) else []
    worksheets = workbook_data.get('worksheets') if isinstance(workbook_data, dict) and isinstance(workbook_data.get('worksheets'), list) else []
    vids, chans, refs = set(), set(), 0
    for ch in chapters:
        if isinstance(ch, dict):
            for cit in (ch.get('source_citations') or []):
                if isinstance(cit, dict):
                    if cit.get('video_id'):
                        vids.add(str(cit['video_id']))
                    if cit.get('channel') or cit.get('author'):
                        chans.add(_clean(cit.get('channel') or cit.get('author')))
                    refs += 1
    words = int(metadata.get('total_word_count') or manuscript.get('total_word_count') or 0)
    sc_total = (scorecard or {}).get('total_score', (scorecard or {}).get('composite_score'))
    score_lbl = f'{float(sc_total):g} / 100' if (not isinstance(sc_total, bool) and isinstance(sc_total, (int, float)) and math.isfinite(sc_total)) else 'See Scorecard'
    fmt_lbl = {
        'digital_pdf': '8.5 x 11 in Executive Digital Edition (Interactive Outlines & TOC)',
        'print_6x9_pdf': '6.0 x 9.0 in Trade Paperback Interior (Mirrored Verso/Recto Folios)',
        'workbook_pdf': '8.5 x 11 in Companion Operator Workbook',
    }.get(fmt, fmt)
    ed_state = f"Owner-Approved Master ({concept_id.upper().replace('_', ' ')})" if is_approved_master else 'Concept Preview Edition'

    struct_lbl = (
        f'{len(worksheets)} Operator Worksheets' if (is_wb and len(worksheets) > 0)
        else ('Workbook Edition' if is_wb else (f'{len(chapters)} Q1-Q12 Chapters' if len(chapters) > 0 else 'Manuscript Edition'))
    )
    spec_rows = [
        ('Volume Title', f'Vol. {vol_num}: {vol_title}'),
        ('Series & Imprint', 'The Big Money Playbooks  -  FYMC Press'),
        ('Edition Format', fmt_lbl),
        ('Edition Status', ed_state),
        ('Structure', struct_lbl),
        ('Manuscript Length', f'{words:,} Words' if words > 0 else 'Practitioner Corpus Edition'),
        ('Practitioner Provenance', f'{refs:,} Timestamped Receipts across {len(vids)} Videos & {len(chans)} Channels'),
        ('Human-Expert Purity', '100% Vetted Human Experts - Zero AI Slop - Zero AI Knowledge'),
        ('Money-to-Manpower Score', score_lbl),
    ]

    key_w = pdf.usable * 0.34
    val_sz = max(7.6, 8.5 * sc)
    val_lh = val_sz * 1.28
    wrapped_specs = []
    total_rows_h = 0.0
    for rk, rv in spec_rows:
        rv_lines = wrap_fn(rv, pdf.fonts[0], val_sz, pdf.usable - key_w - 18.0) or [rv]
        rh = max(22.0 * sc, len(rv_lines) * val_lh + 11.0 * sc)
        wrapped_specs.append((rk, rv_lines, rh))
        total_rows_h += rh

    card_h = total_rows_h + 14.0 * sc
    pdf.need(card_h + 16.0)
    bot_c = pdf.y - card_h
    pdf.rect(pdf.left, bot_c, pdf.usable, card_h, fill_rgb=pal['tint_bg'], stroke_rgb=pal['border_light'], line_w=0.7)
    pdf.rect(pdf.left, bot_c, 4.0, card_h, fill_rgb=pal['accent'])
    ry_top = pdf.y - 7.0 * sc
    for idx_r, (rk, rv_lines, rh) in enumerate(wrapped_specs):
        base_y = ry_top - 10.5 * sc
        pdf.draw_color(rk.upper(), pdf.left + 12.0, base_y, max(7.2, 7.6 * sc), 0, pal['sub_ink'])
        vy = base_y
        for rln in rv_lines:
            pdf.draw_color(rln, pdf.left + key_w, vy, val_sz, 0, pal['dark_ink'])
            vy -= val_lh
        ry_top -= rh
        if idx_r < len(wrapped_specs) - 1:
            pdf.line_styled(pdf.left + 12.0, ry_top + 3.0 * sc, pdf.left + pdf.usable - 12.0, ry_top + 3.0 * sc, rgb=pal['border_light'], line_w=0.45)
    pdf.y = bot_c - 18.0 * sc
