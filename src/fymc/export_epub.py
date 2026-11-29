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
        f".ch-banner{{background:{t['dark']};color:#ffffff;padding:1.25em 1.35em;border-left:6px solid {t['accent']};border-radius:4px;margin:0 0 1.35em 0}}"
        f".ch-kicker{{font-family:sans-serif;font-size:0.74em;font-weight:800;letter-spacing:0.14em;text-transform:uppercase;color:{t['accent']};margin:0 0 0.4em 0}}"
        f".ch-banner h1{{color:#ffffff;font-size:1.55em;margin:0}}"
        f".chapter-deck{{font-size:0.96em;line-height:1.48;color:#E4E4E7;margin:0.65em 0 0 0}}"
        f".operator-briefing{{background:#FFFBEB;border-left:4px solid {t['border']};padding:0.85em 1.1em;margin:1em 0;border-radius:0 4px 4px 0}}"
        f".operator-briefing h2,.exec-brief h2{{font-size:0.82em;letter-spacing:0.1em;text-transform:uppercase;margin:0 0 0.4em 0;color:#18181B}}"
        f".exec-brief{{background:#F6F7FA;border:1px solid #E2E4EC;padding:0.95em 1.15em;margin:1em 0;border-radius:4px}}"
        f".metrics-grid{{display:block;margin:1em 0}}"
        f".metric-card{{border:1px solid #DCDCE4;border-left:4px solid {t['dark']};background:#FAFAFC;padding:0.75em 1em;margin:0.65em 0;border-radius:3px}}"
        f".metric-head{{font-family:sans-serif;font-weight:700;font-size:0.94em;color:#111114;margin:0 0 0.25em 0}}"
        f".metric-val{{display:inline-block;background:{t['accent']};color:{t['accent_ink']};font-family:sans-serif;font-weight:800;font-size:0.84em;padding:0.15em 0.55em;border-radius:3px;margin-left:0.4em}}"
        f".metric-meta{{font-size:0.88em;color:#3F3F46;margin:0.25em 0 0 0}}"
        f".sec-block{{margin:1.5em 0}}"
        f".sec-block h2{{font-size:1.18em;border-bottom:2px solid {t['accent']};padding-bottom:0.28em;margin:1.3em 0 0.65em 0}}"
        f".pro-callout{{background:#FFFDF2;border:1px solid {t['border']};border-left:5px solid {t['accent']};padding:0.85em 1.1em;margin:1em 0;border-radius:3px}}"
        f".pro-callout h3{{font-size:0.86em;text-transform:uppercase;letter-spacing:0.08em;margin:0 0 0.4em 0}}"
        f".sop-list{{list-style:none;padding-left:0;margin:0.9em 0}}"
        f".sop-card{{border:1px solid #DADCE5;background:#F9FAFC;padding:0.75em 1em;margin:0.6em 0;border-radius:4px}}"
        f".pull-quote{{border-left:5px solid {t['accent']};background:{t['dark']};color:#ffffff;padding:1em 1.25em;margin:1.2em 0;border-radius:4px;font-style:italic}}"
        f".pull-quote cite{{display:block;font-style:normal;font-family:sans-serif;font-size:0.82em;color:{t['accent']};margin-top:0.45em}}"
        f"table{{border-collapse:collapse;width:100%;margin:1em 0;font-size:0.88em}}"
        f"caption{{font-family:sans-serif;font-weight:700;text-align:left;padding:0.35em 0;color:#18181B}}"
        f"thead th{{background:{t['dark']};color:{t['accent']};font-family:sans-serif;font-weight:700;text-align:left;padding:0.55em 0.6em;border:1px solid #27272A}}"
        f"tbody td{{border:1px solid #D4D4DC;padding:0.5em 0.6em;vertical-align:top;overflow-wrap:anywhere}}"
        f"tbody tr:nth-child(even) td{{background:#F6F7FA}}"
        f"dt{{font-family:sans-serif;font-weight:700;margin-top:0.5em}}dd{{margin:0.15em 0 0.5em 1em}}"
        f".checklist ul{{list-style:none;padding-left:0}}.checklist li{{padding:0.35em 0;border-bottom:1px solid #ECECF2}}"
        f".toc-list{{list-style:none;padding-left:0}}.toc-list li{{padding:0.55em 0;border-bottom:1px solid #E4E4EC}}"
        f".toc-badge{{display:inline-block;min-width:2.1em;text-align:center;font-family:sans-serif;font-weight:800;font-size:0.8em;background:{t['dark']};color:{t['accent']};padding:0.18em 0.45em;border-radius:3px;margin-right:0.6em}}"
        f"figure{{margin:1.4em 0;padding:0.8em;border:1px solid #E2E4EC;background:#FAFAFC;border-radius:4px}}"
        f"figcaption{{font-family:sans-serif;font-size:0.8em;font-weight:700;color:#52525B;text-align:center;margin-top:0.45em}}"
        f".citations-register{{margin-top:1.6em;padding-top:0.8em;border-top:2px solid #E4E4EC;font-size:0.86em}}"
        f"a{{color:{t['link']};text-decoration:underline;overflow-wrap:anywhere}}"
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
        sub_html = f'<div style="font-size:0.85em;color:#52525B;margin-top:0.18em">{sub}</div>' if sub else ''
        badge_html = f'<span class="toc-badge">{badge}</span>' if badge else ''
        items_html.append(f'<li>{badge_html}<a href="{href}"><strong>{label}</strong></a>{sub_html}</li>')
    return (
        f'<header class="ch-banner"><p class="ch-kicker">VOLUME {vol_num} &#183; TABLE OF CONTENTS</p>'
        f'<h1>{vol_title}</h1></header>'
        f'<nav epub:type="toc" id="toc"><h1>Contents</h1><ol class="toc-list">{"".join(items_html)}</ol></nav>'
    )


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
            url_html = f' <a href="{escape_fn(url)}">{escape_fn(url)}</a>' if url.lower().startswith(('http://', 'https://')) else ''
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
