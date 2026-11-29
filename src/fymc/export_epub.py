"""Editorial EPUB 3.0 stylesheet and semantic XHTML builders (stdlib only)."""
from __future__ import annotations

import re

EPUB_THEMES: dict[str, dict[str, str]] = {
    'concept_b': {'dark': '#0E0E11', 'accent': '#FFD400', 'accent_ink': '#111114', 'border': '#D4AF37', 'link': '#0F3D7A'},
    'concept_a': {'dark': '#0B0D11', 'accent': '#C9A45C', 'accent_ink': '#0B0D11', 'border': '#B38E46', 'link': '#18385C'},
    'concept_c': {'dark': '#0E3125', 'accent': '#D8AD52', 'accent_ink': '#0E3125', 'border': '#B68D40', 'link': '#0E4432'},
}


def build_epub_styles(concept_id: str) -> str:
    t = EPUB_THEMES.get(concept_id, EPUB_THEMES['concept_b'])
    return (
        f"body{{font-family:Georgia,'Palatino Linotype',serif;line-height:1.62;margin:4% 5%;color:#141417;background:#ffffff}}"
        f"h1,h2,h3,h4{{font-family:-apple-system,'Helvetica Neue',Arial,sans-serif;line-height:1.22;color:#0E0E11}}"
        f"img{{max-width:100%;height:auto;display:block;margin:0.8em auto}}"
        f".cover-wrap{{text-align:center;padding:0.5em 0}}"
        f".imprint-badge{{display:inline-block;font-family:sans-serif;font-size:0.76em;font-weight:700;letter-spacing:0.1em;text-transform:uppercase;background:{t['dark']};color:{t['accent']};padding:0.45em 0.9em;border-radius:3px;margin-top:0.75em}}"
        f".ch-banner{{background:{t['dark']};color:#ffffff;padding:1.25em 1.35em;border-left:6px solid {t['accent']};border-radius:4px;margin:0 0 1.35em 0;break-inside:avoid;page-break-inside:avoid}}"
        f".ch-kicker{{font-family:sans-serif;font-size:0.74em;font-weight:800;letter-spacing:0.14em;text-transform:uppercase;color:{t['accent']};margin:0 0 0.4em 0}}"
        f".ch-banner h1{{color:#ffffff;font-size:1.55em;margin:0}}"
        f".chapter-deck{{font-size:0.96em;line-height:1.48;color:#E4E4E7;margin:0.65em 0 0 0}}"
        f".operator-briefing{{background:#FFFBEB;border-left:4px solid {t['border']};padding:0.85em 1.1em;margin:1em 0;border-radius:0 4px 4px 0;break-inside:avoid;page-break-inside:avoid}}"
        f".operator-briefing h2,.exec-brief h2{{font-size:0.82em;letter-spacing:0.1em;text-transform:uppercase;margin:0 0 0.4em 0;color:#18181B}}"
        f".exec-brief{{background:#F6F7FA;border:1px solid #E2E4EC;padding:0.95em 1.15em;margin:1em 0;border-radius:4px}}"
        f".metrics-grid,.sc-grid,.scenario-grid{{display:block;margin:1em 0}}"
        f".metric-card,.sc-card,.sc-bar,.scenario-card{{border:1px solid #DCDCE4;border-left:4px solid {t['dark']};background:#FAFAFC;padding:0.75em 1em;margin:0.65em 0;border-radius:3px;break-inside:avoid;page-break-inside:avoid}}"
        f".scenario-card.featured{{border-left-color:{t['accent']};border-color:{t['border']}}}"
        f".metric-head{{font-family:sans-serif;font-weight:700;font-size:0.94em;color:#111114;margin:0 0 0.25em 0}}"
        f".metric-val{{display:inline-block;background:{t['accent']};color:{t['accent_ink']};font-family:sans-serif;font-weight:800;font-size:0.84em;padding:0.15em 0.55em;border-radius:3px;margin-left:0.4em}}"
        f".metric-meta{{font-size:0.88em;color:#3F3F46;margin:0.25em 0 0 0}}"
        f".sc-track{{height:0.55em;background:#E4E4EC;border-radius:999px;overflow:hidden;margin:0.4em 0}}"
        f".sc-fill{{display:block;height:100%;background:{t['accent']}}}"
        f".sec-block{{margin:1.5em 0}}"
        f".sec-block h2{{font-size:1.18em;border-bottom:2px solid {t['accent']};padding-bottom:0.28em;margin:1.3em 0 0.65em 0;break-after:avoid;page-break-after:avoid}}"
        f".pro-callout{{background:#FFFDF2;border:1px solid {t['border']};border-left:5px solid {t['accent']};padding:0.85em 1.1em;margin:1em 0;border-radius:3px;break-inside:avoid;page-break-inside:avoid}}"
        f".pro-callout h3{{font-size:0.86em;text-transform:uppercase;letter-spacing:0.08em;margin:0 0 0.4em 0}}"
        f".sop-list{{list-style:none;padding-left:0;margin:0.9em 0}}"
        f".sop-card{{border:1px solid #DADCE5;background:#F9FAFC;padding:0.75em 1em;margin:0.6em 0;border-radius:4px;break-inside:avoid;page-break-inside:avoid}}"
        f".pull-quote{{border-left:5px solid {t['accent']};background:{t['dark']};color:#ffffff;padding:1em 1.25em;margin:1.2em 0;border-radius:4px;font-style:italic;break-inside:avoid;page-break-inside:avoid}}"
        f".pull-quote cite{{display:block;font-style:normal;font-family:sans-serif;font-size:0.82em;color:{t['accent']};margin-top:0.45em}}"
        f"table{{border-collapse:collapse;width:100%;margin:1em 0;font-size:0.88em}}"
        f"tr{{break-inside:avoid;page-break-inside:avoid}}"
        f"caption{{font-family:sans-serif;font-weight:700;text-align:left;padding:0.35em 0;color:#18181B}}"
        f"thead th{{background:{t['dark']};color:{t['accent']};font-family:sans-serif;font-weight:700;text-align:left;padding:0.55em 0.6em;border:1px solid #27272A}}"
        f"tbody td{{border:1px solid #D4D4DC;padding:0.5em 0.6em;vertical-align:top;overflow-wrap:anywhere}}"
        f"tbody tr:nth-child(even) td{{background:#F6F7FA}}"
        f"dt{{font-family:sans-serif;font-weight:700;margin-top:0.5em}}dd{{margin:0.15em 0 0.5em 1em}}"
        f".checklist ul{{list-style:none;padding-left:0}}.checklist li{{padding:0.35em 0;border-bottom:1px solid #ECECF2}}"
        f".toc-list{{list-style:none;padding-left:0}}.toc-list li{{padding:0.55em 0;border-bottom:1px solid #E4E4EC}}"
        f".toc-sub{{font-size:0.85em;color:#52525B;margin-top:0.18em}}"
        f".toc-badge{{display:inline-block;min-width:2.1em;text-align:center;font-family:sans-serif;font-weight:800;font-size:0.8em;background:{t['dark']};color:{t['accent']};padding:0.18em 0.45em;border-radius:3px;margin-right:0.6em}}"
        f"figure{{margin:1.4em 0;padding:0.8em;border:1px solid #E2E4EC;background:#FAFAFC;border-radius:4px;break-inside:avoid;page-break-inside:avoid}}"
        f"figcaption{{font-family:sans-serif;font-size:0.8em;font-weight:700;color:#52525B;text-align:center;margin-top:0.45em}}"
        f".citations-register{{margin-top:1.6em;padding-top:0.8em;border-top:2px solid #E4E4EC;font-size:0.86em}}"
        f".yt-pill{{display:inline-block;font-family:sans-serif;font-weight:700;font-size:0.8em;padding:0.16em 0.58em;border-radius:999px;background:#EEF2FF;border:1px solid #C7D2FE;color:{t['link']};text-decoration:none;margin-left:0.3em}}"
        f"a{{color:{t['link']};text-decoration:underline;overflow-wrap:anywhere}}"
        f"@media (prefers-color-scheme: dark){{"
        f"body{{background:#111216;color:#F1F1F5}}"
        f"h1,h2,h3,h4,caption{{color:#F8F8FB}}"
        f".ch-banner h1{{color:#FFFFFF}}"
        f".operator-briefing{{background:#1D1A12;border-left-color:{t['accent']};color:#F4F4F7}}"
        f".operator-briefing h2,.exec-brief h2{{color:{t['accent']}}}"
        f".exec-brief,.sop-card,figure{{background:#181A22;border-color:#2D3142;color:#E8E8EE}}"
        f".metric-card,.sc-card,.sc-bar,.scenario-card{{background:#181A22;border-color:#2D3142;border-left-color:{t['accent']};color:#F1F1F5}}"
        f".metric-head{{color:#F8F8FB}}"
        f".metric-meta,.toc-sub,figcaption{{color:#B4B7C5}}"
        f".sc-track{{background:#2A2D3D}}"
        f".pro-callout{{background:#1E1B12;border-color:#5C4B1B;border-left-color:{t['accent']};color:#F4F4F7}}"
        f".pro-callout h3{{color:{t['accent']}}}"
        f"tbody td{{border-color:#2D3142;color:#E8E8EE}}"
        f"tbody tr:nth-child(even) td{{background:#171921}}"
        f".checklist li,.toc-list li,.citations-register{{border-color:#2A2D3D}}"
        f".yt-pill{{background:#1E2436;border-color:#3B4970;color:#93C5FD}}"
        f"a{{color:#93C5FD}}"
        f"}}"
    )


def render_epub_nav_body(toc_entries: list[dict], metadata: dict, escape_fn) -> str:
    vol_num = escape_fn(str(metadata.get('volume_number') or '001'))
    vol_title = escape_fn(str(metadata.get('title') or 'Playbook'))
    items_html = []
    for entry in toc_entries:
        href = escape_fn(entry['href'])
        badge = escape_fn(entry.get('badge', ''))
        label = escape_fn(entry['label'])
        sub = escape_fn(entry.get('subtitle', ''))
        sub_html = f'<div class="toc-sub">{sub}</div>' if sub else ''
        badge_html = f'<span class="toc-badge">{badge}</span>' if badge else ''
        items_html.append(f'<li>{badge_html}<a href="{href}"><strong>{label}</strong></a>{sub_html}</li>')
    return (
        f'<header class="ch-banner"><p class="ch-kicker">VOLUME {vol_num} &#183; TABLE OF CONTENTS</p>'
        f'<h1>{vol_title}</h1></header>'
        '<section class="operator-briefing" data-provenance="summary"><h2>100% Vetted Human Experts &#183; Zero AI Slop &#183; Zero AI Knowledge</h2>'
        '<p>Every account, number, and operating procedure in this volume is drawn strictly from vetted real-world human practitioners with clickable timestamped video receipts&#8212;zero AI slop and zero synthetic AI knowledge.</p></section>'
        f'<nav epub:type="toc" id="toc"><h1>Contents</h1><ol class="toc-list">{"".join(items_html)}</ol></nav>'
    )


def render_epub_scorecard_body(scorecard: object, rating_system_name: str, formatted_dict: dict, escape_fn, markup_fn) -> str:
    parts = [
        f'<header class="ch-banner"><p class="ch-kicker">EXECUTIVE UNDERWRITING SCORECARD</p>'
        f'<h1>{escape_fn(rating_system_name)}</h1></header>'
        '<section class="operator-briefing" data-provenance="summary"><h2>100% Vetted Human Experts &#183; Zero AI Slop &#183; Zero AI Knowledge</h2>'
        '<p>All benchmarks and scenarios below reflect cited real-world human operator accounts&#8212;never synthetic AI knowledge or AI filler.</p></section>',
        '<figure><img src="images/scorecard.svg" alt="Five-factor Money-to-Manpower Scorecard and operating scenarios"/>'
        '<figcaption>Visual Underwriting Plate &#183; Five-Factor Weighted Index</figcaption></figure>',
    ]
    if not isinstance(formatted_dict, dict):
        parts.append(markup_fn(formatted_dict))
        return ''.join(parts)

    comp = str(formatted_dict.get('composite_score') or 'Not assessed')
    tier = str(formatted_dict.get('tier') or '')
    band = str(formatted_dict.get('range_band') or '')
    op_inputs = formatted_dict.get('operating_inputs') if isinstance(formatted_dict.get('operating_inputs'), dict) else {}

    kpi_cards = [
        f'<div class="sc-card"><p class="metric-head">Composite Index <span class="metric-val">{escape_fn(comp)}</span></p>'
        + (f'<p class="metric-meta">{escape_fn(" · ".join(x for x in (tier, band) if x))}</p>' if (tier or band) else '')
        + '</div>'
    ]
    label_map = (
        ('startup_capital_range', 'Startup Capital'),
        ('time_to_first_deal', 'Time to First Deal'),
        ('retained_profit_margin_range', 'Retained Margin'),
        ('typical_team_size', 'Typical Pod Size'),
    )
    for k, label in label_map:
        if op_inputs.get(k) not in (None, ''):
            kpi_cards.append(
                f'<div class="sc-card"><p class="metric-head">{escape_fn(label)} '
                f'<span class="metric-val">{escape_fn(str(op_inputs[k]))}</span></p></div>'
            )
    parts.append(f'<section class="sec-block"><h2>Headline Operating Benchmarks</h2><div class="sc-grid">{"".join(kpi_cards)}</div></section>')

    fb = formatted_dict.get('factor_breakdown') if isinstance(formatted_dict.get('factor_breakdown'), dict) else {}
    dim_in = formatted_dict.get('dimension_inputs') if isinstance(formatted_dict.get('dimension_inputs'), dict) else {}
    if fb:
        bar_cards = []
        for label, val_str in fb.items():
            s_val = str(val_str)
            pct = 0
            m_num = re.match(r'^\s*([\d.]+)\s*/\s*([\d.]+)', s_val)
            if m_num and float(m_num.group(2)) > 0:
                pct = max(0, min(100, int(round(100.0 * float(m_num.group(1)) / float(m_num.group(2))))))
            norm_key = label.lower().replace(' ', '_')
            rat = dim_in.get(norm_key) or dim_in.get(label) or ''
            rat_html = f'<p class="metric-meta">{escape_fn(str(rat))}</p>' if rat else ''
            bar_cards.append(
                f'<div class="sc-bar"><p class="metric-head">{escape_fn(label)} <span class="metric-val">{escape_fn(s_val)}</span></p>'
                f'<div class="sc-track"><span class="sc-fill" style="width:{pct}%"></span></div>{rat_html}</div>'
            )
        parts.append(f'<section class="sec-block"><h2>Five-Factor Breakdown</h2>{"".join(bar_cards)}</section>')

    scenarios = formatted_dict.get('operating_scenarios')
    if isinstance(scenarios, list) and scenarios:
        sc_cards = []
        for idx, sc_item in enumerate(scenarios):
            if not isinstance(sc_item, dict):
                sc_cards.append(f'<div class="scenario-card">{markup_fn(sc_item)}</div>')
                continue
            sc_name = str(sc_item.get('name') or sc_item.get('scenario') or sc_item.get('tier') or f'Scenario {idx + 1}')
            feat_cls = ' featured' if idx == 1 or 'base' in sc_name.lower() else ''
            rows = []
            for sk, sv in sc_item.items():
                if sk in ('name', 'scenario', 'tier') or sv in (None, ''):
                    continue
                rows.append(f'<p class="metric-meta"><strong>{escape_fn(str(sk).replace("_", " ").title())}:</strong> {escape_fn(str(sv))}</p>')
            sc_cards.append(
                f'<div class="scenario-card{feat_cls}"><p class="metric-head">{escape_fn(sc_name)}</p>{"".join(rows)}</div>'
            )
        parts.append(f'<section class="sec-block"><h2>Operating Economics Scenarios</h2><div class="scenario-grid">{"".join(sc_cards)}</div></section>')
    elif isinstance(scenarios, dict) and scenarios:
        sc_cards = []
        for sc_name, sc_item in scenarios.items():
            feat_cls = ' featured' if 'base' in str(sc_name).lower() else ''
            if isinstance(sc_item, dict):
                rows = [
                    f'<p class="metric-meta"><strong>{escape_fn(str(sk).replace("_", " ").title())}:</strong> {escape_fn(str(sv))}</p>'
                    for sk, sv in sc_item.items() if sv not in (None, '')
                ]
                sc_cards.append(f'<div class="scenario-card{feat_cls}"><p class="metric-head">{escape_fn(str(sc_name).replace("_", " ").title())}</p>{"".join(rows)}</div>')
            else:
                sc_cards.append(f'<div class="scenario-card{feat_cls}"><p class="metric-head">{escape_fn(str(sc_name))}</p>{markup_fn(sc_item)}</div>')
        parts.append(f'<section class="sec-block"><h2>Operating Economics Scenarios</h2><div class="scenario-grid">{"".join(sc_cards)}</div></section>')

    prov = formatted_dict.get('corpus_provenance')
    if prov not in (None, ''):
        parts.append(f'<section class="exec-brief"><h2>Corpus Provenance</h2><p>{escape_fn(str(prov))}</p></section>')

    return ''.join(parts)


def _render_callouts_xhtml(callouts_val, escape_fn, linkify_fn, markup_fn) -> str:
    items = callouts_val if isinstance(callouts_val, (list, tuple)) else [callouts_val]
    blocks = []
    for co in items:
        if isinstance(co, dict):
            head = co.get('title') or co.get('heading') or co.get('label') or co.get('kind') or 'Practitioner Callout'
            parts = [f'<aside class="pro-callout"><h3>{escape_fn(head)}</h3>']
            for k in ('body', 'text', 'content'):
                if co.get(k) not in (None, ''):
                    parts.append(markup_fn(co[k]))
            if co.get('items'):
                parts.append(markup_fn(co['items']))
            parts.append('</aside>')
            blocks.append(''.join(parts))
        elif co not in (None, ''):
            blocks.append(f'<aside class="pro-callout">{markup_fn(co)}</aside>')
    return ''.join(blocks)


def _render_sops_xhtml(sop_val, escape_fn, markup_fn) -> str:
    raw_list = sop_val if isinstance(sop_val, (list, tuple)) else [sop_val]
    expanded = []
    for item in raw_list:
        if isinstance(item, dict) and isinstance(item.get('steps'), (list, tuple)):
            expanded.extend(item['steps'])
        else:
            expanded.append(item)
    cards = []
    for idx, st in enumerate(expanded, 1):
        if isinstance(st, dict):
            st_num = st.get('step') or idx
            st_title = st.get('title') or st.get('name') or f'Step {st_num}'
            inner = [f'<div class="metric-head">Step {escape_fn(st_num)}: {escape_fn(st_title)}</div>']
            for k in ('action', 'detail', 'acceptance_criteria'):
                if st.get(k) not in (None, ''):
                    inner.append(markup_fn(st[k]))
            cards.append(f'<li class="sop-card">{"".join(inner)}</li>')
        elif st not in (None, ''):
            cards.append(f'<li class="sop-card">{markup_fn(st)}</li>')
    return f'<ol class="sop-list">{"".join(cards)}</ol>' if cards else ''


def _render_metrics_xhtml(metrics_val, escape_fn, linkify_fn, markup_fn) -> str:
    items = metrics_val if isinstance(metrics_val, (list, tuple)) else [metrics_val]
    cards = []
    for m in items:
        if isinstance(m, dict):
            lbl = str(m.get('label') or m.get('metric') or 'Benchmark').strip()
            met = str(m.get('metric') or '').strip()
            raw_v = m.get('value')
            val = '' if raw_v is None else str(raw_v).strip()
            head_txt = escape_fn(lbl)
            if met and met.lower() != lbl.lower():
                head_txt += f' &#8212; {escape_fn(met)}'
            val_badge = f' <span class="metric-val">{escape_fn(val)}</span>' if val else ''
            meta_parts = []
            for k in ('context', 'note', 'source'):
                if m.get(k) not in (None, ''):
                    meta_parts.append(f'<p class="metric-meta">{linkify_fn(str(m[k]))}</p>')
            cards.append(f'<div class="metric-card"><p class="metric-head">{head_txt}{val_badge}</p>{"".join(meta_parts)}</div>')
        elif m not in (None, ''):
            cards.append(f'<div class="metric-card">{markup_fn(m)}</div>')
    return f'<div class="metrics-grid">{"".join(cards)}</div>' if cards else ''


def _render_citations_xhtml(cits_val, escape_fn, linkify_fn, markup_fn, canonical_yt_fn, extract_ts_fn, fmt_hms_fn) -> str:
    items = cits_val if isinstance(cits_val, (list, tuple)) else [cits_val]
    lis = []
    for c in items:
        if isinstance(c, dict):
            vid = str(c.get('video_id') or '').strip()
            chan = str(c.get('channel') or c.get('author') or '').strip()
            vtitle = str(c.get('title') or c.get('video_title') or '').strip()
            raw_ts, ts_sec = extract_ts_fn(c)
            raw_url = str(c.get('url') or '').strip()
            url = canonical_yt_fn(vid, raw_ts, raw_url, ts_sec, strict=False) or raw_url
            m_t = re.search(r'[?&]t=(\d+)s\b', url)
            disp_ts = fmt_hms_fn(int(m_t.group(1))) if m_t else raw_ts
            head_bits = []
            if chan:
                head_bits.append(f'<strong>{escape_fn(chan)}</strong>')
            if vtitle and vtitle != chan:
                head_bits.append(f'<em>{escape_fn(vtitle)}</em>')
            if vid and disp_ts:
                head_bits.append(f'<code>[{escape_fn(vid)} @ {escape_fn(disp_ts)}]</code>')
            elif vid:
                head_bits.append(f'<code>[{escape_fn(vid)}]</code>')
            elif disp_ts:
                head_bits.append(f'<code>[{escape_fn(disp_ts)}]</code>')
            # Statutory citation fields if present
            for sk in ('statute', 'citation', 'authority', 'jurisdiction', 'summary'):
                if c.get(sk) not in (None, ''):
                    head_bits.append(escape_fn(str(c[sk])))
            if url.lower().startswith(('http://', 'https://')):
                pill_lbl = f'Watch Verified Clip @ {escape_fn(disp_ts)} &#8599;' if disp_ts else 'Open Verified Source &#8599;'
                url_html = f' <a class="yt-pill" href="{escape_fn(url)}">{pill_lbl}</a>'
            else:
                url_html = ''
            extra_bits = []
            seen_txt = set()
            for tk in ('text', 'tip', 'relevance'):
                tv = str(c.get(tk) or '').strip()
                if tv and tv not in seen_txt:
                    seen_txt.add(tv)
                    extra_bits.append(f'<div class="metric-meta">{linkify_fn(tv)}</div>')
            lead = ' &#8212; '.join(head_bits) if head_bits else escape_fn(vid or url or 'Source')
            lis.append(f'<li>{lead}{url_html}{"".join(extra_bits)}</li>')
        elif c not in (None, ''):
            lis.append(f'<li>{markup_fn(c)}</li>')
    return f'<ul>{"".join(lis)}</ul>' if lis else ''


def render_epub_chapter_body(
    index: int,
    raw_chapter: dict,
    projected: dict,
    diagram_num: int,
    escape_fn,
    linkify_fn,
    markup_fn,
    canonical_yt_fn,
    extract_ts_fn,
    fmt_hms_fn,
) -> str:
    heading = str(raw_chapter.get('title', f'Chapter {index}'))
    subtitle = str(projected.get('subtitle') or '').strip()
    deck_html = f'<p class="chapter-deck">{escape_fn(subtitle)}</p>' if subtitle else ''
    parts = [
        f'<header class="ch-banner"><p class="ch-kicker">CHAPTER {index:02d} OF 12</p>'
        f'<h1>{escape_fn(heading)}</h1>{deck_html}</header>'
    ]

    handled = {'subtitle'}
    qprompt = projected.get('question_prompt')
    if qprompt not in (None, ''):
        handled.add('question_prompt')
        parts.append(f'<section class="operator-briefing"><h2>Core Operator Question</h2>{markup_fn(qprompt)}</section>')

    exec_parts = []
    for ek in ('opening_hook', 'introduction', 'executive_summary', 'summary', 'body', 'content'):
        if projected.get(ek) not in (None, ''):
            handled.add(ek)
            exec_parts.append(markup_fn(projected[ek]))
    if exec_parts:
        parts.append(f'<section class="exec-brief"><h2>Executive Briefing</h2>{"".join(exec_parts)}</section>')

    if projected.get('key_metrics'):
        handled.add('key_metrics')
        parts.append('<section class="sec-block"><h2>Key Practitioner Benchmarks</h2>'
                     + _render_metrics_xhtml(projected['key_metrics'], escape_fn, linkify_fn, markup_fn)
                     + '</section>')

    pq = projected.get('pull_quote')
    if pq not in (None, ''):
        handled.add('pull_quote')
        if isinstance(pq, dict):
            qtxt = pq.get('text') or pq.get('quote') or ''
            attr = ' &#183; '.join(
                escape_fn(str(x)) for x in (pq.get('author') or pq.get('channel'), pq.get('source'), pq.get('video_id'), pq.get('timestamp_label')) if x
            )
            cite_html = f'<cite>{attr}</cite>' if attr else ''
            parts.append(f'<blockquote class="pull-quote"><p>{linkify_fn(str(qtxt))}</p>{cite_html}</blockquote>')
        else:
            parts.append(f'<blockquote class="pull-quote">{markup_fn(pq)}</blockquote>')

    sections = projected.get('sections')
    if isinstance(sections, list) and sections:
        handled.add('sections')
        for sec_i, sec in enumerate(sections, 1):
            if not isinstance(sec, dict):
                parts.append(f'<section class="sec-block">{markup_fn(sec)}</section>')
                continue
            sec_title = sec.get('heading') or sec.get('title') or sec.get('name') or f'Section {sec_i}'
            sec_out = [f'<section class="sec-block"><h2>{escape_fn(sec_title)}</h2>']
            sec_done = {'heading', 'title', 'name'}
            for pk in ('paragraphs', 'body', 'text', 'content'):
                if sec.get(pk) not in (None, ''):
                    sec_done.add(pk)
                    pv = sec[pk]
                    if isinstance(pv, (list, tuple)):
                        sec_out.extend(f'<p>{linkify_fn(str(p))}</p>' for p in pv if p not in (None, ''))
                    else:
                        sec_out.append(markup_fn(pv))
            for bk in ('bullets', 'points', 'takeaways'):
                if sec.get(bk):
                    sec_done.add(bk)
                    sec_out.append(markup_fn(sec[bk]))
            for tk in ('tables', 'table'):
                if sec.get(tk):
                    sec_done.add(tk)
                    tlist = sec[tk] if isinstance(sec[tk], (list, tuple)) else [sec[tk]]
                    for tbl in tlist:
                        sec_out.append(markup_fn(tbl))
            for sk in ('sop_steps', 'sops', 'sop', 'procedures'):
                if sec.get(sk):
                    sec_done.add(sk)
                    sec_out.append(_render_sops_xhtml(sec[sk], escape_fn, markup_fn))
            for ck in ('callouts', 'callout'):
                if sec.get(ck):
                    sec_done.add(ck)
                    sec_out.append(_render_callouts_xhtml(sec[ck], escape_fn, linkify_fn, markup_fn))
            if sec.get('notes') not in (None, '', [], {}):
                sec_done.add('notes')
                sec_out.append(markup_fn(sec['notes']))
            for extra_k, extra_v in sec.items():
                if extra_k not in sec_done and extra_v not in (None, '', [], {}):
                    sec_out.append(markup_fn(extra_v))
            sec_out.append('</section>')
            parts.append(''.join(sec_out))

    # Remaining structured chapter keys
    citation_keys = ('statutory_citations', 'source_citations', 'citations', 'sources')
    checklist_keys = ('action_checklist', 'checklist', 'action_items', 'action_steps')
    for key, val in projected.items():
        if key in handled or key in citation_keys or key in checklist_keys or val in (None, '', [], {}):
            continue
        pretty = key.replace('_', ' ').title()
        if key in ('callouts', 'callout'):
            parts.append(f'<section class="sec-block"><h2>Insider Pro-Tips &amp; Callouts</h2>{_render_callouts_xhtml(val, escape_fn, linkify_fn, markup_fn)}</section>')
        elif key in ('steps', 'sop_steps', 'sops', 'sop', 'procedures'):
            parts.append(f'<section class="sec-block"><h2>Operating Procedure</h2>{_render_sops_xhtml(val, escape_fn, markup_fn)}</section>')
        else:
            parts.append(f'<section class="sec-block"><h2>{escape_fn(pretty)}</h2>{markup_fn(val)}</section>')

    checklist_items = []
    for ck in checklist_keys:
        if projected.get(ck):
            cv = projected[ck]
            checklist_items.extend(cv if isinstance(cv, (list, tuple)) else [cv])
    if checklist_items:
        lis = ''.join(f'<li>&#9744; {linkify_fn(str(it)) if not isinstance(it, (dict, list)) else markup_fn(it)}</li>' for it in checklist_items)
        parts.append(f'<section class="sec-block checklist"><h2>Operator Action Checklist</h2><ul>{lis}</ul></section>')

    parts.append(
        f'<figure><img src="images/diag_{diagram_num:02d}.svg" alt="Chapter {index} operating diagram"/>'
        f'<figcaption>Exhibit {index:02d}: Operating Sequence Diagram</figcaption></figure>'
    )

    combined_cits = []
    for ckey in citation_keys:
        if projected.get(ckey):
            cv = projected[ckey]
            combined_cits.extend(cv if isinstance(cv, (list, tuple)) else [cv])
    if combined_cits:
        parts.append(
            '<section class="citations-register"><h2>Practitioner &amp; Statutory Citations</h2>'
            + _render_citations_xhtml(combined_cits, escape_fn, linkify_fn, markup_fn, canonical_yt_fn, extract_ts_fn, fmt_hms_fn)
            + '</section>'
        )

    return ''.join(parts)
