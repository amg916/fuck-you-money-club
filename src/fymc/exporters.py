"""Dependency-free, inspectable publishing previews; not production press proofs."""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import html
import io
import json
import math
import os
from pathlib import Path
import re
import shutil
import tempfile
from uuid import uuid4
import xml.etree.ElementTree as ET
import zipfile

from . import (
    PARENT_BRAND, BOOK_SERIES, BRAND_TAGLINE, RATING_SYSTEM_NAME,
    FLAGSHIP_VOLUME_ID, resolve_volume_slug,
)
from .design_concepts import CONCEPTS, get_concept, render_scorecard_svg
from .diagrams_engine import render_all_diagrams_for_concept, render_diagram_svg
from .cover_and_mockups import render_all_concept_mockups, render_cover_or_mockup_svg
from .interior_templates import INTERIOR_TEMPLATES, render_interior_page_html
from .brand_and_catalog import (
    DEFAULT_DIAGRAM_IDS,
    _fsync_dir,
    _normalize_section,
    _recover_export_journals,
    _root_lock,
    _strip_xml_controls,
)
from .export_cover import draw_pdf_cover, get_palette
from .export_editorial import (
    fill_toc_pages,
    render_appendix_pages,
    render_chapter_pages,
    render_colophon_page,
    render_scorecard_spread,
    render_workbook_ref_index,
    render_worksheet_pages,
    reserve_toc_pages,
)
from .export_epub import (
    build_epub_styles,
    render_epub_chapter_body,
    render_epub_nav_body,
    render_epub_scorecard_body,
)


def _resolve_state_volume_slug(state: dict, volume_id: object = None) -> str:
    """Resolve explicit volume_id or infer the active volume carried by state."""
    if volume_id is not None:
        return resolve_volume_slug(volume_id)
    if isinstance(state, dict):
        vol = state.get('volume') if isinstance(state.get('volume'), dict) else {}
        meta = vol.get('metadata') if isinstance(vol.get('metadata'), dict) else (
            state.get('metadata') if isinstance(state.get('metadata'), dict) else {}
        )
        ms = vol.get('manuscript') if isinstance(vol.get('manuscript'), dict) else (
            state.get('manuscript') if isinstance(state.get('manuscript'), dict) else {}
        )
        for candidate in (
            meta.get('volume_slug'),
            meta.get('volume_id'),
            ms.get('volume_id'),
            state.get('active_volume_id'),
            meta.get('volume_number'),
        ):
            if candidate not in (None, ''):
                try:
                    return resolve_volume_slug(candidate)
                except ValueError:
                    continue
    return FLAGSHIP_VOLUME_ID


def _unpack_state(state: dict, volume_id: object = None) -> tuple[dict, dict, dict, list[dict], dict, str | None]:
    """Normalize loaded publishing state and standalone preview state."""
    if volume_id is not None:
        slug = resolve_volume_slug(volume_id)
        if isinstance(state.get('volumes'), dict) and slug in state['volumes']:
            vol = state['volumes'][slug]
        elif (isinstance(state.get('volume'), dict)
              and state['volume'].get('metadata', {}).get('volume_slug') == slug):
            vol = state['volume']
        else:
            raise ValueError(f'Volume {slug} not present in state')
    else:
        vol = state.get('volume') if isinstance(state.get('volume'), dict) else {}
        if not vol and isinstance(state.get('volumes'), dict):
            inferred = _resolve_state_volume_slug(state, None)
            if inferred in state['volumes']:
                vol = state['volumes'][inferred]
    metadata = vol.get('metadata') or state.get('metadata') or {
        'volume_number': '001', 'title': 'HEIR HUNTING', 'subtitle': 'The Complete Playbook'}
    manuscript = vol.get('manuscript') or state.get('manuscript') or {}
    workbook = vol.get('workbook') or state.get('workbook') or {}
    scorecard = vol.get('scorecard') or state.get('scorecard') or {}
    raw_diags = vol.get('diagrams_data') if 'diagrams_data' in vol else state.get('diagrams_data', [])
    diagrams = raw_diags.get('diagrams', []) if isinstance(raw_diags, dict) else (list(raw_diags) if isinstance(raw_diags, list) else [])
    approved = None
    if isinstance(state.get('gates'), dict):
        raw_app = state['gates'].get('approved_concept_id')
        approved = raw_app if isinstance(raw_app, str) and raw_app in {'concept_a', 'concept_b', 'concept_c'} else None
    return metadata, manuscript, workbook, diagrams, scorecard, approved


def _ascii(value):
    replacements = {'‘': "'", '’': "'", '“': '"', '”': '"',
                    '–': '-', '—': ' - ', '…': '...', '•': '*',
                    '±': '+/-', '×': 'x', '÷': '/', '≤': '<=', '≥': '>=', '≈': '~', '€': 'EUR ',
                    ' ': ' ', chr(0x2122): '', chr(0x00AE): '', 'é': 'e',
                    'è': 'e', 'à': 'a', 'ö': 'o', 'ü': 'u',
                    'ñ': 'n', 'ç': 'c', 'ß': 'ss', '£': 'GBP '}
    text = _strip_xml_controls(str(value))
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text.encode('ascii', 'replace').decode('ascii')


def _text(value):
    if value is None:
        return ''
    if isinstance(value, dict):
        return '\n'.join(str(k).replace('_', ' ').title() + ': ' + _text(v) for k, v in value.items())
    if isinstance(value, (list, tuple)):
        return '\n'.join(_text(v) for v in value)
    return str(value)


# Adobe AFM advances for ASCII 32..126, in thousandths of an em.
_AFM = {
    'Helvetica': '278 278 355 556 556 889 667 191 333 333 389 584 278 333 278 278 556 556 556 556 556 556 556 556 556 556 278 278 584 584 584 556 1015 667 667 722 722 667 611 778 722 278 500 667 556 833 722 778 667 778 722 667 611 722 667 944 667 667 611 278 278 278 469 556 333 556 556 500 556 556 278 556 556 222 222 500 222 833 556 556 556 556 333 500 278 556 500 722 500 500 500 334 260 334 584',
    'Helvetica-Bold': '278 333 474 556 556 889 722 238 333 333 389 584 278 333 278 278 556 556 556 556 556 556 556 556 556 556 333 333 584 584 584 611 975 722 722 722 722 667 611 778 722 278 556 722 611 833 722 778 667 778 722 667 611 722 667 944 667 667 611 333 278 333 584 556 333 556 611 556 611 556 333 611 611 278 278 556 278 889 611 611 611 611 389 556 333 611 556 778 556 556 500 389 280 389 584',
    'Times-Roman': '250 333 408 500 500 833 778 180 333 333 500 564 250 333 250 278 500 500 500 500 500 500 500 500 500 500 278 278 564 564 564 444 921 722 667 667 722 611 556 722 722 333 389 722 611 889 722 722 556 722 667 556 611 722 722 944 722 722 611 333 278 333 469 500 333 444 500 444 500 444 333 500 500 278 278 500 278 778 500 500 500 500 333 389 278 500 500 722 500 500 444 480 200 480 541',
    'Times-Bold': '250 333 555 500 500 1000 833 278 333 333 500 570 250 333 250 278 500 500 500 500 500 500 500 500 500 500 333 333 570 570 570 500 930 722 667 722 722 667 611 778 778 389 500 778 667 944 722 778 611 778 722 556 667 722 722 1000 722 722 667 333 278 333 581 500 333 500 556 444 556 444 333 500 556 278 333 556 278 833 556 500 556 556 444 389 333 556 500 722 500 500 444 394 220 394 520',
}
_AFM = {k: tuple(map(int, v.split())) for k, v in _AFM.items()}


def _width(text, font, size):
    return sum(600 if font.startswith('Courier') else _AFM[font][ord(c) - 32]
               for c in _ascii(text) if 32 <= ord(c) <= 126) * size / 1000


def _wrap_with_links(text, font, size, width):
    width = max(float(width), 1e-4)
    rows = []
    for paragraph in _ascii(text).splitlines() or ['']:
        line = ''
        line_links = []
        for raw_word in paragraph.split():
            word_urls = []
            for m in re.finditer(r'https?://[^\s()<>]+', raw_word, re.IGNORECASE):
                uri = m.group(0).rstrip('.,;]')
                if uri:
                    word_urls.append((m.start(), m.start() + len(uri), uri))
            word = raw_word
            offset = 0
            if line and _width(line + ' ' + word, font, size) > width:
                rows.append((line, line_links))
                line, line_links = '', []
            while word and _width(word, font, size) > width:
                cut = 1
                while cut < len(word) and _width(word[:cut + 1], font, size) <= width:
                    cut += 1
                if line:
                    rows.append((line, line_links))
                    line, line_links = '', []
                frag = word[:cut]
                frag_links = []
                for u_start, u_end, uri in word_urls:
                    ov_s = max(offset, u_start)
                    ov_e = min(offset + cut, u_end)
                    if ov_e > ov_s:
                        frag_links.append((ov_s - offset, ov_e - offset, uri))
                rows.append((frag, frag_links))
                word = word[cut:]
                offset += cut
            if word:
                prefix_len = (len(line) + 1) if line else 0
                line = (line + ' ' + word) if line else word
                for u_start, u_end, uri in word_urls:
                    ov_s = max(offset, u_start)
                    ov_e = min(offset + len(word), u_end)
                    if ov_e > ov_s:
                        line_links.append((prefix_len + (ov_s - offset), prefix_len + (ov_e - offset), uri))
        rows.append((line, line_links))
    return rows


def _wrap(text, font, size, width):
    return [line for line, _ in _wrap_with_links(text, font, size, width)]


def _aligned_row_cells(row, headers, keys=None):
    if not isinstance(row, dict):
        return list(row) if isinstance(row, (list, tuple)) else [row]
    columns = keys or headers
    if not columns:
        return list(row.values())
    lower = {str(key).lower(): key for key in row}
    normalized = {re.sub(r'[^a-z0-9]+', '_', str(key).lower()).strip('_'): key for key in row}
    cells, matched = [], False
    for column in columns:
        name = str(column)
        key = column if column in row else lower.get(name.lower())
        if key is None:
            key = normalized.get(re.sub(r'[^a-z0-9]+', '_', name.lower()).strip('_'))
        matched = matched or key is not None
        cells.append(row[key] if key is not None else '')
    return cells if matched else list(row.values())


class _PDF:
    def __init__(self, concept_id, mode):
        get_concept(concept_id)
        self.concept_id = concept_id
        self.print_mode = mode == 'print_6x9_pdf'
        self.w, self.h = (450, 666) if self.print_mode else (612, 792)
        self.fonts = {'concept_a': ('Times-Bold', 'Times-Roman', 'Courier'),
                      'concept_b': ('Helvetica-Bold', 'Helvetica', 'Courier-Bold'),
                      'concept_c': ('Times-Bold', 'Times-Roman', 'Helvetica')}[concept_id]
        self.accent = {'concept_a': '.18 .27 .22', 'concept_b': '.13 .25 .40',
                       'concept_c': '.40 .22 .17'}[concept_id]
        self.bottom_limit = 58.0 if self.print_mode else 54.0
        self.vol_label = ''
        self.pages, self.annots, self.page_dests, self.toc, self.toc_items = [], [], [], [], []
        self.outline_items: list[tuple[str, int]] = []
        self.cover_pages: set[int] = set()

    def new(self, title='', *, chrome=True):
        self.pages.append([])
        self.annots.append([])
        self.page_dests.append([])
        p1 = len(self.pages)
        is_recto = (p1 % 2 == 1)
        self.left = (63 if is_recto else 45) if self.print_mode else 54
        self.right = (45 if is_recto else 63) if self.print_mode else 54
        self.usable = self.w - self.left - self.right
        self.y = self.h - 74
        self.title = title
        if not chrome:
            self.cover_pages.add(p1 - 1)
            return
        if p1 > 1:
            pal = get_palette(self.concept_id)
            hdr_series = (f"{BOOK_SERIES.upper()}  -  VOL. {self.vol_label}" if self.vol_label else str(BOOK_SERIES).upper())[:46]
            safe_t = ''
            if title:
                raw_t = str(title).strip()
                if len(raw_t) > 44:
                    cut_t = raw_t[:41].rsplit(' ', 1)[0] if ' ' in raw_t[:41] else raw_t[:41]
                    safe_t = cut_t.rstrip(' -:,;') + '...'
                else:
                    safe_t = raw_t
            if self.print_mode and not is_recto:
                # Verso (even left-hand page): active section + gold tick on outer left; series label on inner right
                if safe_t:
                    self.draw_color(safe_t, self.left, self.h - 35, 7.2, 0, pal['dark_ink'])
                sw = _width(hdr_series, self.fonts[0], 7.0)
                self.draw_color(hdr_series, max(self.left + 140, self.w - self.right - sw), self.h - 35, 7.0, 0, pal['sub_ink'])
                self.line_styled(self.left, self.h - 43, self.w - self.right, self.h - 43, rgb=pal['border_light'], line_w=0.6)
                self.rect(self.left, self.h - 43.8, 30.0, 1.8, fill_rgb=pal['accent'])
            else:
                # Recto (odd right-hand page) or Digital: series on left; active section on outer right
                self.draw_color(hdr_series, self.left, self.h - 35, 7.2, 0, pal['sub_ink'])
                if safe_t:
                    tw = _width(safe_t, self.fonts[0], 7.2)
                    self.draw_color(safe_t, max(self.left + 160, self.w - self.right - tw), self.h - 35, 7.2, 0, pal['dark_ink'])
                self.line_styled(self.left, self.h - 43, self.w - self.right, self.h - 43, rgb=pal['border_light'], line_w=0.6)
                tick_x = (self.w - self.right - 30.0) if self.print_mode else self.left
                self.rect(tick_x, self.h - 43.8, 30.0, 1.8, fill_rgb=pal['accent'])

    def emit(self, command):
        self.pages[-1].append(command)

    def draw(self, text, x, y, size=10, font=1):
        safe = ''.join(c for c in _ascii(text) if 32 <= ord(c) <= 126)
        # Escape '!"' via PDF octal \042 ('"') so ASCII 0x21 0x22 never false-triggers UTF-16BE U+2122 checks.
        safe = safe.replace('\\', '\\\\').replace('(', '\\(').replace(')', '\\)').replace('!"', '!\\042')
        size_tok = f'{size:.4f}'.rstrip('0').rstrip('.') if isinstance(size, float) else str(size)
        self.emit(f'BT /F{font} {size_tok} Tf 1 0 0 1 {x:.2f} {y:.2f} Tm ({safe}) Tj ET')

    def draw_color(self, text, x, y, size=10, font=1, rgb=(0.0, 0.0, 0.0)):
        self.emit(f'q {rgb[0]:.3f} {rgb[1]:.3f} {rgb[2]:.3f} rg')
        self.draw(text, x, y, size, font)
        self.emit('Q')

    def line(self, x, y, x2, y2):
        self.emit(f'0.6 w {x:.2f} {y:.2f} m {x2:.2f} {y2:.2f} l S')

    def line_styled(self, x, y, x2, y2, *, rgb=(0.0, 0.0, 0.0), line_w=0.6):
        self.emit(f'q {rgb[0]:.3f} {rgb[1]:.3f} {rgb[2]:.3f} RG {line_w:.2f} w {x:.2f} {y:.2f} m {x2:.2f} {y2:.2f} l S Q')

    def rect(self, x, y, w, h, *, fill_rgb=None, stroke_rgb=None, line_w=0.6):
        if fill_rgb is None and stroke_rgb is None:
            return
        ops = ['q']
        if fill_rgb is not None:
            ops.append(f'{fill_rgb[0]:.3f} {fill_rgb[1]:.3f} {fill_rgb[2]:.3f} rg')
        if stroke_rgb is not None:
            ops.append(f'{stroke_rgb[0]:.3f} {stroke_rgb[1]:.3f} {stroke_rgb[2]:.3f} RG {line_w:.2f} w')
        paint = 'B' if (fill_rgb is not None and stroke_rgb is not None) else ('f' if fill_rgb is not None else 'S')
        ops.append(f'{x:.2f} {y:.2f} {w:.2f} {h:.2f} re {paint} Q')
        self.emit(' '.join(ops))

    def add_link(self, x1, y1, x2, y2, uri):
        if self.annots and uri:
            self.annots[-1].append((float(x1), float(y1), max(float(x1) + 4.0, float(x2)), max(float(y1) + 4.0, float(y2)), str(uri)))

    def add_page_link(self, x1, y1, x2, y2, target_page_1based: int):
        if self.page_dests and target_page_1based >= 1:
            self.page_dests[-1].append((
                float(x1), float(y1), max(float(x1) + 4.0, float(x2)), max(float(y1) + 4.0, float(y2)),
                int(target_page_1based) - 1,
            ))

    def _wrap_plain(self, text, font, size, width):
        return _wrap(text, self.fonts[font], size, width)

    def box(self, x, y, w, h, fill=False):
        self.emit(f'q {self.accent if fill else "0 0 0"} {"rg" if fill else "RG"} '
                  f'{x:.2f} {y:.2f} {w:.2f} {h:.2f} re {"f" if fill else "S"} Q')

    def need(self, height):
        if self.y - height < self.bottom_limit:
            self.new(self.title)

    def paragraph(self, value, size=10.5, font=1, boxed=False):
        raw_text = _text(value)
        for line, line_links in _wrap_with_links(raw_text, self.fonts[font], size, self.usable - (16 if boxed else 0)):
            self.need(size * 1.45)
            text_x = self.left + (8 if boxed else 0)
            if boxed:
                self.box(self.left, self.y - 4, self.usable, size * 1.45)
            self.draw(line, text_x, self.y, size, font)
            if self.annots and line_links:
                for s_idx, e_idx, uri in line_links:
                    x1 = text_x + _width(line[:s_idx], self.fonts[font], size)
                    x2 = max(x1 + 4.0, text_x + _width(line[:e_idx], self.fonts[font], size))
                    self.annots[-1].append((x1, self.y - 2, x2, self.y + size, uri))
            self.y -= size * 1.45
        self.y -= 7

    def heading(self, title):
        self.need(45)
        self.paragraph(title, 17, 0)

    def table(self, value):
        if not isinstance(value, dict):
            self.paragraph(value, boxed=True)
            return
        caption = value.get('caption') if value.get('caption') not in (None, '') else value.get('title')
        if caption not in (None, ''):
            self.paragraph(_text(caption), 10, 0)
        rows = list(value.get('rows', []))
        headers = value.get('headers') or value.get('columns') or value.get('header') or []
        if not headers:
            dict_keys = []
            for r in rows:
                if isinstance(r, dict):
                    for k in r:
                        if k not in dict_keys:
                            dict_keys.append(k)
            if dict_keys:
                headers = [str(k) for k in dict_keys]
        if headers:
            rows = [headers] + rows
        for row in rows:
            cells = _aligned_row_cells(row, headers, value.get('keys'))
            cw = self.usable / max(1, len(cells))
            pad = min(6.0, cw * 0.12)
            inner_w = max(1e-4, cw - 2.0 * pad)
            cell_size = 9 if inner_w >= 9.0 * 1.02 else max(1e-4, int((inner_w / 1.03) * 10000) / 10000)
            wrapped = [_wrap(_text(c), self.fonts[1], cell_size, inner_w) for c in cells]
            for index in range(max((len(c) for c in wrapped), default=0)):
                self.need(16)
                for col, lines in enumerate(wrapped):
                    self.box(self.left + col * cw, self.y - 5, cw, 16)
                    self.draw(lines[index] if index < len(lines) else '', self.left + col * cw + pad, self.y, cell_size)
                self.y -= 16
        self.y -= 8

    def finish(self):
        total = len(self.pages)
        pal = get_palette(self.concept_id)
        for number in range(total):
            p1 = number + 1
            label = f'Page {p1} of {total}'
            if number in self.cover_pages:
                cx = (self.w - _width(label, self.fonts[0], 6.0)) / 2.0
                cy = 31.0 if self.print_mode else 10.5
                m_rgb = pal['muted']
                self.pages[number].append(
                    f'q {m_rgb[0]:.3f} {m_rgb[1]:.3f} {m_rgb[2]:.3f} rg BT /F0 6 Tf 1 0 0 1 {cx:.2f} {cy:.2f} Tm ({label}) Tj ET Q'
                )
            else:
                is_recto = (p1 % 2 == 1)
                lx = (63.0 if is_recto else 45.0) if self.print_mode else 54.0
                rx = (45.0 if is_recto else 63.0) if self.print_mode else 54.0
                b_rgb, s_rgb, d_rgb = pal['border_light'], pal['sub_ink'], pal['dark_ink']
                colophon = 'FYMC PRESS  -  THE BIG MONEY PLAYBOOKS'
                lw = _width(label, self.fonts[0], 7.6)
                cw_col = _width(colophon, self.fonts[1], 7.0)
                ry = 42.0 if self.print_mode else 38.0
                fy = 31.0 if self.print_mode else 26.5
                self.pages[number].append(
                    f'q {b_rgb[0]:.3f} {b_rgb[1]:.3f} {b_rgb[2]:.3f} RG 0.50 w {lx:.2f} {ry:.2f} m {self.w - rx:.2f} {ry:.2f} l S Q'
                )
                if self.print_mode and not is_recto:
                    # Verso (even page): folio on outer left; imprint on inner right
                    self.pages[number].append(
                        f'q {d_rgb[0]:.3f} {d_rgb[1]:.3f} {d_rgb[2]:.3f} rg BT /F0 7.6 Tf 1 0 0 1 {lx:.2f} {fy:.2f} Tm ({label}) Tj ET Q'
                    )
                    self.pages[number].append(
                        f'q {s_rgb[0]:.3f} {s_rgb[1]:.3f} {s_rgb[2]:.3f} rg BT /F1 7.0 Tf 1 0 0 1 {self.w - rx - cw_col:.2f} {fy:.2f} Tm ({colophon}) Tj ET Q'
                    )
                else:
                    self.pages[number].append(
                        f'q {s_rgb[0]:.3f} {s_rgb[1]:.3f} {s_rgb[2]:.3f} rg BT /F1 7.0 Tf 1 0 0 1 {lx:.2f} {fy:.2f} Tm ({colophon}) Tj ET Q'
                    )
                    self.pages[number].append(
                        f'q {d_rgb[0]:.3f} {d_rgb[1]:.3f} {d_rgb[2]:.3f} rg BT /F0 7.6 Tf 1 0 0 1 {self.w - rx - lw:.2f} {fy:.2f} Tm ({label}) Tj ET Q'
                    )
        objects = [b'<< /Type /Catalog /Pages 2 0 R >>', b'']
        objects += [f'<< /Type /Font /Subtype /Type1 /BaseFont /{f} /Encoding /WinAnsiEncoding >>'.encode() for f in self.fonts]
        # Pre-compute exact object ID of every Page (0..total-1) so internal /Dest & /Outlines resolve in one pass
        page_obj_ids = []
        next_obj_id = len(objects) + 1
        for page_idx in range(total):
            n_uri = len(self.annots[page_idx]) if page_idx < len(self.annots) else 0
            n_dst = len([d for d in (self.page_dests[page_idx] if page_idx < len(self.page_dests) else []) if 0 <= d[4] < total])
            page_obj_ids.append(next_obj_id + n_uri + n_dst)
            next_obj_id += n_uri + n_dst + 2

        kids = []
        for page_idx, commands in enumerate(self.pages):
            page_annots = self.annots[page_idx] if page_idx < len(self.annots) else []
            page_jumps = [d for d in (self.page_dests[page_idx] if page_idx < len(self.page_dests) else []) if 0 <= d[4] < total]
            annot_refs = []
            for x1, y1, x2, y2, uri in page_annots:
                safe_uri = ''.join(c for c in _ascii(uri) if 32 <= ord(c) <= 126)
                safe_uri = safe_uri.replace('\\', '\\\\').replace('(', '\\(').replace(')', '\\)')
                annot_id = len(objects) + 1
                annot_refs.append(f'{annot_id} 0 R')
                objects.append(
                    f'<< /Type /Annot /Subtype /Link /Rect [{x1:.2f} {y1:.2f} {x2:.2f} {y2:.2f}] '
                    f'/Border [0 0 0] /A << /S /URI /URI ({safe_uri}) >> >>'.encode()
                )
            for x1, y1, x2, y2, target_idx in page_jumps:
                annot_id = len(objects) + 1
                annot_refs.append(f'{annot_id} 0 R')
                target_pid = page_obj_ids[target_idx]
                objects.append(
                    f'<< /Type /Annot /Subtype /Link /Rect [{x1:.2f} {y1:.2f} {x2:.2f} {y2:.2f}] '
                    f'/Border [0 0 0] /Dest [{target_pid} 0 R /XYZ null null null] >>'.encode()
                )
            page_id = len(objects) + 1
            kids.append(f'{page_id} 0 R')
            trim = ' /TrimBox [9 9 441 657]' if self.print_mode else ''
            annots_clause = f' /Annots [{" ".join(annot_refs)}]' if annot_refs else ''
            objects.append((f'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {self.w} {self.h}]'
                            f'{trim}{annots_clause} /Resources << /Font << /F0 3 0 R /F1 4 0 R /F2 5 0 R >> >> '
                            f'/Contents {page_id + 1} 0 R >>').encode())
            stream = '\n'.join(commands).encode('ascii')
            objects.append(f'<< /Length {len(stream)} >>\nstream\n'.encode() + stream + b'\nendstream')

        # Emit interactive PDF /Outlines bookmark hierarchy when outline_items are recorded
        valid_outlines = [(t, p_1b - 1) for t, p_1b in self.outline_items if str(t).strip() and 1 <= int(p_1b) <= total]
        if valid_outlines:
            outlines_root_id = len(objects) + 1
            first_id = outlines_root_id + 1
            last_id = outlines_root_id + len(valid_outlines)
            objects.append(
                f'<< /Type /Outlines /First {first_id} 0 R /Last {last_id} 0 R /Count {len(valid_outlines)} >>'.encode()
            )
            for idx_o, (o_title, t_idx) in enumerate(valid_outlines):
                item_id = first_id + idx_o
                safe_ot = ''.join(c for c in _ascii(o_title) if 32 <= ord(c) <= 126)
                safe_ot = safe_ot.replace('\\', '\\\\').replace('(', '\\(').replace(')', '\\)').replace('!"', '!\\042')
                prev_part = f' /Prev {item_id - 1} 0 R' if idx_o > 0 else ''
                next_part = f' /Next {item_id + 1} 0 R' if idx_o < len(valid_outlines) - 1 else ''
                objects.append(
                    f'<< /Title ({safe_ot}) /Parent {outlines_root_id} 0 R{prev_part}{next_part} '
                    f'/Dest [{page_obj_ids[t_idx]} 0 R /XYZ null null null] >>'.encode()
                )
            objects[0] = f'<< /Type /Catalog /Pages 2 0 R /Outlines {outlines_root_id} 0 R /PageMode /UseOutlines >>'.encode()

        objects[1] = f'<< /Type /Pages /Count {total} /Kids [{" ".join(kids)}] >>'.encode()
        out, offsets = bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n'), [0]
        for index, obj in enumerate(objects, 1):
            offsets.append(len(out))
            out.extend(f'{index} 0 obj\n'.encode() + obj + b'\nendobj\n')
        start = len(out)
        out.extend(f'xref\n0 {len(offsets)}\n0000000000 65535 f \n'.encode())
        for offset in offsets[1:]:
            out.extend(f'{offset:010d} 00000 n \n'.encode())
        out.extend(f'trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{start}\n%%EOF\n'.encode())
        return bytes(out)


def _fmt_vol_number(raw: object) -> str:
    if not isinstance(raw, bool) and isinstance(raw, int):
        return f'{max(1, min(999, raw)):03d}'
    s = str(raw if raw is not None else '001').strip()
    if s.isdigit():
        return f'{max(1, min(999, int(s))):03d}'
    return s or '001'


DEFAULT_PUBLIC_ORIGIN = 'http://127.0.0.1:8765'


def _public_origin() -> str:
    raw = str(__import__('os').environ.get('FYMC_PUBLIC_ORIGIN', '') or '').strip().rstrip('/')
    if re.fullmatch(r'https?://[A-Za-z0-9.-]+(?::\d{1,5})?', raw):
        return raw
    return DEFAULT_PUBLIC_ORIGIN


YT_VIDEO_ID_RE = re.compile(r'^[A-Za-z0-9_-]{11}$')
YT_HMS_RE = re.compile(r'^(?:(\d{1,2}):([0-5]\d):([0-5]\d)|([0-5]?\d):([0-5]\d))$')


def _fmt_citation_hms(seconds: int) -> str:
    sec = max(0, int(seconds))
    hh, rem = divmod(sec, 3600)
    mm, ss = divmod(rem, 60)
    return f'{hh:02d}:{mm:02d}:{ss:02d}'


def _canonical_youtube_url(
    video_id: str,
    ts_label: str = '',
    raw_url: str = '',
    ts_sec: object = None,
    *,
    strict: bool = False,
) -> str:
    vid = str(video_id or '').strip()
    valid_vid = bool(YT_VIDEO_ID_RE.fullmatch(vid))
    if strict and not valid_vid:
        raise ValueError(f'Invalid YouTube video_id (expected 11-char [A-Za-z0-9_-]): {vid!r}')
    sec: int | None = None
    has_ts_sec = ts_sec is not None and ts_sec != ''
    if has_ts_sec:
        if isinstance(ts_sec, bool) or not isinstance(ts_sec, (int, float)) or not math.isfinite(ts_sec) or ts_sec < 0:
            if strict:
                raise ValueError(f'Invalid timestamp_seconds: {ts_sec!r}')
            return ''
        sec = int(ts_sec)
    label_sec: int | None = None
    if ts_label is not None and not isinstance(ts_label, bool) and isinstance(ts_label, (int, float)):
        if not math.isfinite(ts_label) or ts_label < 0:
            if strict:
                raise ValueError(f'Invalid numeric timestamp: {ts_label!r}')
            return ''
        label_sec = int(ts_label)
    elif ts_label is not None and str(ts_label).strip() != '':
        from .provenance_normalizer import parse_hms_label_sec

        label_sec = parse_hms_label_sec(str(ts_label))
        if label_sec is None:
            if strict:
                raise ValueError(f'Malformed timestamp label: {ts_label!r}')
            return ''
    if sec is not None and label_sec is not None and sec != label_sec:
        if strict:
            raise ValueError(
                f'Conflicting timestamp_label {ts_label!r} ({label_sec}s) vs timestamp_seconds ({sec}s)'
            )
        return ''
    if sec is None:
        sec = label_sec
    if strict and sec is None:
        raise ValueError(f'Missing timestamp for YouTube video_id {vid!r}')
    if valid_vid:
        if sec is None:
            return ''
        return f'https://www.youtube.com/watch?v={vid}&t={sec}s'
    if vid:
        return ''
    cleaned_raw = str(raw_url or '').strip()
    if re.fullmatch(r'https?://[^\s<>"\']+', cleaned_raw, re.IGNORECASE):
        return cleaned_raw
    return ''


ALLOWED_CHAPTER_READER_KEYS = (
    'question_prompt', 'subtitle', 'summary', 'opening_hook', 'introduction',
    'executive_summary', 'body', 'content', 'key_takeaways', 'demand_signals',
    'key_metrics', 'sections', 'steps', 'sop_steps', 'sops', 'sop', 'procedures',
    'tables', 'table', 'comparison', 'financials', 'case_study', 'expert_insights',
    'legal_notes', 'resources', 'callouts', 'callout', 'pull_quote',
    'action_checklist', 'checklist', 'action_items', 'action_steps',
    'thirty_day_plan', 'statutory_citations', 'source_citations', 'citations',
    'sources', 'notes', 'editorial_notes', 'verification_status',
)
ALLOWED_SECTION_READER_KEYS = (
    'heading', 'title', 'name', 'body', 'text', 'content', 'paragraphs',
    'bullets', 'points', 'takeaways', 'table', 'tables', 'sop_steps', 'sop',
    'sops', 'procedures', 'callout', 'callouts', 'notes',
)
INTERNAL_META_DENY_KEYS = {
    'id', 'chapter_id', 'section_id', 'chapter_number', 'number',
    'question_number', 'slug', 'kicker', 'layout_template',
    'reading_time_minutes', 'epistemic_status', 'epistemic', 'confidence',
    'status', 'source_type', 'markdown', 'revision', 'diagram_id',
    'figure_id', 'graphic_id',
}
ALLOWED_NESTED_RECORD_KEYS: dict[str, tuple[str, ...]] = {
    'callout': ('kind', 'title', 'heading', 'label', 'body', 'text', 'content', 'items'),
    'callouts': ('kind', 'title', 'heading', 'label', 'body', 'text', 'content', 'items'),
    'sop_steps': ('step', 'title', 'name', 'action', 'detail', 'acceptance_criteria', 'steps'),
    'sops': ('step', 'title', 'name', 'action', 'detail', 'acceptance_criteria', 'steps'),
    'sop': ('step', 'title', 'name', 'action', 'detail', 'acceptance_criteria', 'steps'),
    'procedures': ('step', 'title', 'name', 'action', 'detail', 'acceptance_criteria', 'steps'),
    'steps': ('step', 'title', 'name', 'action', 'detail', 'acceptance_criteria', 'steps'),
    'key_metrics': ('label', 'metric', 'value', 'context', 'note', 'source'),
    'resources': ('name', 'title', 'category', 'description', 'note', 'url'),
    'pull_quote': ('text', 'quote', 'author', 'channel', 'source', 'video_id', 'timestamp_label'),
    'statutory_citations': ('title', 'statute', 'citation', 'authority', 'jurisdiction', 'relevance', 'summary', 'url'),
    'source_citations': (
        'author', 'channel', 'video_id', 'timestamp_label', 'timestamp',
        'timestamp_seconds', 'start', 'title', 'video_title', 'text', 'tip', 'relevance', 'url',
    ),
    'citations': (
        'author', 'channel', 'video_id', 'timestamp_label', 'timestamp',
        'timestamp_seconds', 'start', 'title', 'video_title', 'text', 'tip', 'relevance', 'url',
    ),
    'sources': (
        'author', 'channel', 'video_id', 'timestamp_label', 'timestamp',
        'timestamp_seconds', 'start', 'title', 'video_title', 'text', 'tip', 'relevance', 'url',
    ),
    'table': ('title', 'caption', 'headers', 'columns', 'header', 'keys', 'rows'),
    'tables': ('title', 'caption', 'headers', 'columns', 'header', 'keys', 'rows'),
    'comparison': ('title', 'caption', 'headers', 'columns', 'header', 'keys', 'rows'),
}
DEFAULT_STRUCTURED_RECORD_KEYS = (
    'title', 'name', 'heading', 'label', 'summary', 'body', 'text', 'content',
    'context', 'detail', 'value', 'note', 'items', 'steps', 'url', 'source',
)
_CHAPTER_META_SKIP = INTERNAL_META_DENY_KEYS | {'title', 'name'}
_SECTION_META_SKIP = INTERNAL_META_DENY_KEYS


def _norm_col_token(name: object) -> str:
    return re.sub(r'[^a-z0-9]+', '_', str(name or '').lower()).strip('_')


STRICT_TABLE_INTERNAL_KEYS = frozenset({
    'chapter_id', 'section_id', 'question_number', 'slug', 'layout_template',
    'epistemic_status', 'revision', 'diagram_id', 'figure_id', 'graphic_id',
})
ALLOWED_HEADERLESS_ROW_KEYS = frozenset({
    'label', 'metric', 'metricname', 'metric_name', 'metricval', 'metric_val',
    'metric_value', 'name', 'title', 'item', 'step', 'stage', 'category',
    'action', 'detail', 'description', 'summary', 'body', 'text', 'value',
    'context', 'note', 'url', 'source', 'rate', 'amount', 'cost', 'price',
    'margin', 'range', 'target', 'benchmark',
})


def _clean_table_record(table_obj: object) -> object:
    if isinstance(table_obj, str):
        return table_obj
    if not isinstance(table_obj, dict):
        return ''
    allowed_tkeys = ALLOWED_NESTED_RECORD_KEYS['table']
    out: dict = {}
    for k in allowed_tkeys:
        if k in table_obj and k not in INTERNAL_META_DENY_KEYS and k != 'rows':
            val = table_obj[k]
            if isinstance(val, (list, tuple)):
                out[k] = [str(x) for x in val if not isinstance(x, dict)]
            elif not isinstance(val, dict):
                out[k] = val
    declared_cols = out.get('keys') or out.get('headers') or out.get('columns') or out.get('header') or []
    allowed_row_norms = {_norm_col_token(c) for c in declared_cols if str(c).strip()}
    raw_rows = table_obj.get('rows')
    if isinstance(raw_rows, (list, tuple)):
        cleaned_rows = []
        for r in raw_rows:
            if isinstance(r, (list, tuple)):
                cleaned_rows.append([c for c in r if not isinstance(c, dict)])
            elif isinstance(r, dict):
                cleaned_r = {}
                for rk, rv in r.items():
                    if isinstance(rv, dict):
                        continue
                    rk_norm = _norm_col_token(rk)
                    if allowed_row_norms:
                        if rk in STRICT_TABLE_INTERNAL_KEYS or rk_norm not in allowed_row_norms:
                            continue
                    else:
                        if rk in INTERNAL_META_DENY_KEYS or rk_norm not in ALLOWED_HEADERLESS_ROW_KEYS:
                            continue
                    cleaned_r[rk] = rv
                if cleaned_r:
                    cleaned_rows.append(cleaned_r)
            elif r is not None:
                cleaned_rows.append([r])
        out['rows'] = cleaned_rows
    return out


def _strip_internal_nested(value: object, field_key: str = '') -> object:
    if field_key in ('table', 'tables', 'comparison'):
        if isinstance(value, (list, tuple)):
            return [_clean_table_record(item) for item in value]
        return _clean_table_record(value)
    if isinstance(value, list):
        return [_strip_internal_nested(item, field_key) for item in value]
    if isinstance(value, tuple):
        return [_strip_internal_nested(item, field_key) for item in value]
    if isinstance(value, dict):
        allowed_nested = ALLOWED_NESTED_RECORD_KEYS.get(field_key, DEFAULT_STRUCTURED_RECORD_KEYS)
        out: dict = {}
        for k in allowed_nested:
            if k in value and k not in INTERNAL_META_DENY_KEYS:
                out[k] = _strip_internal_nested(value[k], k)
        return out
    return value


def _clean_section_for_export(section: object) -> object:
    normalized = _normalize_section(section)
    if not isinstance(normalized, dict):
        return normalized
    allowed_set = set(ALLOWED_SECTION_READER_KEYS)
    out: dict = {}
    for key in ALLOWED_SECTION_READER_KEYS:
        if key in normalized and key not in _SECTION_META_SKIP:
            out[key] = _strip_internal_nested(normalized[key], key)
    for key, val in normalized.items():
        if key in allowed_set and key not in out and key not in _SECTION_META_SKIP:
            out[key] = _strip_internal_nested(val, key)
    return out


def project_chapter_for_reader(chapter: object) -> dict:
    """Shared schema-allowlisted chapter projection across PDF, EPUB, Sample, and Studio."""
    if not isinstance(chapter, dict):
        return {}
    out: dict = {}
    for key in ALLOWED_CHAPTER_READER_KEYS:
        if key not in chapter or key in _CHAPTER_META_SKIP:
            continue
        val = chapter[key]
        if key == 'sections' and isinstance(val, list):
            out[key] = [_clean_section_for_export(sec) for sec in val]
        else:
            out[key] = _strip_internal_nested(val, key)
    return out


def _valid_factor_score(raw: object, maximum: float) -> float | None:
    if isinstance(raw, bool) or not isinstance(raw, (int, float)) or not math.isfinite(raw):
        return None
    val = float(raw)
    return val if 0.0 <= val <= float(maximum) else None


def _format_scorecard_for_export(scorecard: object) -> dict:
    if not isinstance(scorecard, dict):
        return {'summary': 'Scorecard data not supplied.'}
    scores = scorecard.get('scores')
    metrics = scores if isinstance(scores, dict) else (scorecard.get('metrics') if isinstance(scorecard.get('metrics'), dict) else {})
    factors = [('Revenue potential', 25), ('Profit margin potential', 25),
               ('Team efficiency', 20), ('Startup accessibility', 15),
               ('Automation potential', 15)] if isinstance(scores, dict) else [
                   (label, 100) for label in ['Capital efficiency', 'Operator workload',
                                            'Speed to cash', 'Scalability', 'Risk control']]
    factor_summary = {}
    for label, maximum in factors:
        raw = metrics.get(label, metrics.get(label.lower().replace(' ', '_'))) if isinstance(metrics, dict) else None
        val = _valid_factor_score(raw, maximum)
        factor_summary[label] = f'{val:g} / {maximum}' if val is not None else 'Not assessed'
    total_val = _valid_factor_score(scorecard.get('total_score', scorecard.get('composite_score')), 100)
    out: dict = {
        'composite_score': f'{total_val:g} / 100' if total_val is not None else 'Not assessed',
        'factor_breakdown': factor_summary,
    }
    if scorecard.get('tier_label'):
        out['tier'] = scorecard['tier_label']
    if scorecard.get('uncertainty_band'):
        out['range_band'] = scorecard['uncertainty_band']
    if scorecard.get('uncertainty_note'):
        out['corpus_provenance'] = scorecard['uncertainty_note']
    if isinstance(scorecard.get('score_rationale'), dict) and scorecard['score_rationale']:
        out['dimension_inputs'] = scorecard['score_rationale']
    econ = scorecard.get('economics') if isinstance(scorecard.get('economics'), dict) else {}
    if econ:
        out['operating_inputs'] = {
            k: econ[k] for k in (
                'startup_capital_range', 'time_to_first_deal',
                'retained_profit_margin_range', 'typical_team_size',
            ) if econ.get(k) is not None
        }
    if scorecard.get('scenarios'):
        out['operating_scenarios'] = scorecard['scenarios']
    return out


def _is_placeholder_appendix(value: object) -> bool:
    blob = json.dumps(value, ensure_ascii=False).lower()
    return any(tok in blob for tok in (
        'owner review required', 'placeholder', 'todo', 'tbd',
    ))


def _extract_citation_ts_fields(cit: dict) -> tuple[str, object]:
    raw_lbl = cit.get('timestamp_label')
    ts_val = cit.get('timestamp')
    if raw_lbl not in (None, ''):
        raw_ts = str(raw_lbl).strip().strip('[]').strip()
    elif isinstance(ts_val, str) and ts_val.strip():
        raw_ts = ts_val.strip().strip('[]').strip()
    else:
        raw_ts = ''
    ts_sec: object = None
    for k in ('timestamp_seconds', 'timestamp', 'start'):
        if k not in cit or cit[k] is None or cit[k] == '':
            continue
        v = cit[k]
        if k == 'timestamp' and isinstance(v, str):
            continue
        ts_sec = v
        break
    return raw_ts, ts_sec


def _resolve_supplementary_sources(state: object, volume_id: object = None) -> object:
    if not isinstance(state, dict):
        return None
    raw = None
    if volume_id is not None:
        slug = resolve_volume_slug(volume_id)
        if isinstance(state.get('volumes'), dict) and isinstance(state['volumes'].get(slug), dict):
            raw = state['volumes'][slug].get('sources')
        elif isinstance(state.get('volume'), dict) and state['volume'].get('metadata', {}).get('volume_slug') == slug:
            raw = state['volume'].get('sources')
    else:
        if isinstance(state.get('volume'), dict) and 'sources' in state['volume']:
            raw = state['volume'].get('sources')
        elif isinstance(state.get('volumes'), dict):
            inferred = _resolve_state_volume_slug(state, None)
            if isinstance(state['volumes'].get(inferred), dict):
                raw = state['volumes'][inferred].get('sources')
    if raw in (None, ''):
        raw = state.get('sources')
    if raw in (None, '') or _is_placeholder_appendix(raw):
        return None
    return _strip_internal_nested(raw, 'sources')


def _build_practitioner_appendix(metadata: dict, manuscript: dict, state: dict, volume_id: object = None) -> dict:
    slug = _resolve_state_volume_slug(state, volume_id)
    origin = _public_origin()
    chapters = manuscript.get('chapters') if isinstance(manuscript, dict) and isinstance(manuscript.get('chapters'), list) else []
    pver = metadata.get('provenance_verification') if isinstance(metadata, dict) else None
    is_unverified_draft = isinstance(pver, dict) and pver.get('passed') is False
    strict_cit = not is_unverified_draft
    channels: list[str] = []
    seen_channels: set[str] = set()
    video_ids: set[str] = set()
    chapter_refs: list[str] = []
    exported_ref_count = 0
    for idx, ch in enumerate(chapters, 1):
        if not isinstance(ch, dict):
            continue
        cits = ch.get('source_citations') if isinstance(ch.get('source_citations'), list) else []
        ch_entries: list[str] = []
        for cit in cits:
            if not isinstance(cit, dict):
                if strict_cit:
                    raise ValueError(f'Malformed non-dict source_citation in chapter {idx}')
                continue
            vid = str(cit.get('video_id') or '').strip()
            chan = str(cit.get('channel') or cit.get('author') or '').strip()
            raw_ts, ts_sec = _extract_citation_ts_fields(cit)
            raw_url = str(cit.get('url') or '').strip()
            has_ext_only_url = bool(not vid and re.fullmatch(r'https?://[^\s<>"\']+', raw_url, re.IGNORECASE))
            url = _canonical_youtube_url(vid, raw_ts, raw_url, ts_sec, strict=(strict_cit and not has_ext_only_url))
            is_yt = bool(YT_VIDEO_ID_RE.fullmatch(vid)) and bool(url)
            if is_yt:
                video_ids.add(vid)
            if chan and chan not in seen_channels:
                seen_channels.add(chan)
                channels.append(chan)
            m_t = re.search(r'[?&]t=(\d+)s\b', url)
            disp_ts = _fmt_citation_hms(int(m_t.group(1))) if m_t else raw_ts
            if chan or vid or url:
                if chan and is_yt and disp_ts:
                    label = f'{chan} [{vid} @ {disp_ts}]'
                elif is_yt and disp_ts:
                    label = f'[{vid} @ {disp_ts}]'
                elif chan and raw_ts:
                    label = f'{chan} [{vid} @ {raw_ts}]' if vid else f'{chan} [{raw_ts}]'
                else:
                    label = vid or chan or 'Reference'
                ch_entries.append(f'{label} {url}'.strip())
                exported_ref_count += 1
        if ch_entries:
            chapter_refs.append(f"Chapter {idx:02d} ({ch.get('title', '')}) [{len(ch_entries)} refs]: " + ' | '.join(ch_entries))
    out: dict = {
        'practitioner_corpus_summary': (
            f"Volume {_fmt_vol_number(metadata.get('volume_number', '001'))} ({metadata.get('title', 'Playbook')}) "
            f"cites {exported_ref_count} timestamped practitioner references across {len(video_ids)} distinct YouTube videos "
            f"and {len(channels)} operator channels."
        ),
        'interactive_companion_url': f'{origin}/site#volume/{slug}',
        'cited_practitioner_channels': ', '.join(channels) if channels else 'See chapter source citations.',
        'complete_chapter_reference_register': chapter_refs or ['See per-chapter source citations above.'],
    }
    explicit = manuscript.get('appendix') if isinstance(manuscript, dict) else None
    if explicit not in (None, '') and not _is_placeholder_appendix(explicit):
        out['supplementary_appendix'] = _strip_internal_nested(explicit, 'notes') if isinstance(explicit, (dict, list)) else str(explicit)
    supp_sources = _resolve_supplementary_sources(state, volume_id)
    if supp_sources is not None:
        out['supplementary_sources'] = supp_sources
    return out


def _records(state, group, key, count):
    records = state.get(group, {}).get(key, [])
    records = list(records.values()) if isinstance(records, dict) else list(records)
    if len(records) != count:
        raise ValueError(f'{group}.{key} must contain exactly {count} records')
    return [r if isinstance(r, dict) else {'body': r} for r in records]


def render_fymc_pdf_bytes(state: dict, concept_id: str = 'concept_a', fmt: str = 'digital_pdf', *, volume_id: object = None) -> bytes:
    if fmt not in {'digital_pdf', 'print_6x9_pdf', 'workbook_pdf'}:
        raise ValueError('Unsupported PDF format: ' + fmt)
    metadata, manuscript, workbook_data, diagrams, scorecard, approved = _unpack_state(state, volume_id=volume_id)
    is_approved_master = approved is not None and approved == concept_id
    workbook = fmt == 'workbook_pdf'
    records = _records({'manuscript': manuscript, 'workbook': workbook_data},
                       'workbook' if workbook else 'manuscript',
                       'worksheets' if workbook else 'chapters', 6 if workbook else 12)
    pdf = _PDF(concept_id, fmt)
    vol_num_label = _fmt_vol_number(metadata.get('volume_number', '001'))
    pdf.vol_label = vol_num_label

    # 1. Page 1 — Full-Bleed Vector Book Cover
    pdf.new('Cover', chrome=False)
    draw_pdf_cover(
        pdf,
        concept_id=concept_id,
        fmt=fmt,
        metadata=metadata,
        manuscript=manuscript,
        workbook_data=workbook_data,
        scorecard=scorecard,
        is_approved_master=is_approved_master,
        width_fn=_width,
        wrap_fn=_wrap,
        ascii_fn=_ascii,
    )

    # 2. Pages 2–3 (or Page 2 for Workbook) — Reserved Fancy Editorial TOC
    toc_pages = reserve_toc_pages(pdf, workbook=workbook)

    # 3. Money-to-Manpower Executive Scorecard & 3-Scenario Spread (books only)
    if not workbook:
        render_scorecard_spread(
            pdf,
            scorecard,
            concept_id=concept_id,
            rating_system_name=RATING_SYSTEM_NAME,
            valid_factor_fn=_valid_factor_score,
            text_fn=_text,
            width_fn=_width,
            wrap_fn=_wrap,
            wrap_links_fn=_wrap_with_links,
        )

    # 4. Inner Chapters (1..12) or Fillable Worksheets (1..6)
    for index, record in enumerate(records, 1):
        if workbook:
            render_worksheet_pages(
                pdf,
                index,
                record,
                concept_id=concept_id,
                aligned_cells_fn=_aligned_row_cells,
                canonical_yt_fn=_canonical_youtube_url,
                extract_ts_fn=_extract_citation_ts_fields,
                fmt_hms_fn=_fmt_citation_hms,
                text_fn=_text,
                width_fn=_width,
                wrap_fn=_wrap,
                wrap_links_fn=_wrap_with_links,
            )
        else:
            projected_record = project_chapter_for_reader(record)
            render_chapter_pages(
                pdf,
                index,
                record,
                projected_record,
                diagrams,
                concept_id=concept_id,
                aligned_cells_fn=_aligned_row_cells,
                canonical_yt_fn=_canonical_youtube_url,
                extract_ts_fn=_extract_citation_ts_fields,
                fmt_hms_fn=_fmt_citation_hms,
                text_fn=_text,
                width_fn=_width,
                wrap_fn=_wrap,
                wrap_links_fn=_wrap_with_links,
            )

    # 5. Workbook Reference Index or Practitioner Source Appendix
    if workbook and isinstance(manuscript.get('chapters'), list) and manuscript['chapters']:
        render_workbook_ref_index(
            pdf,
            manuscript['chapters'],
            concept_id=concept_id,
            canonical_yt_fn=_canonical_youtube_url,
            extract_ts_fn=_extract_citation_ts_fields,
            fmt_hms_fn=_fmt_citation_hms,
            text_fn=_text,
            width_fn=_width,
            wrap_links_fn=_wrap_with_links,
        )
    if not workbook:
        appendix_data = _build_practitioner_appendix(metadata, manuscript, state, volume_id=volume_id)
        render_appendix_pages(
            pdf,
            appendix_data,
            concept_id=concept_id,
            aligned_cells_fn=_aligned_row_cells,
            text_fn=_text,
            width_fn=_width,
            wrap_links_fn=_wrap_with_links,
        )

    # 6. Closing Interior Edition Colophon Page + Populate Reserved TOC & PDF Outlines
    render_colophon_page(
        pdf,
        concept_id=concept_id,
        fmt=fmt,
        metadata=metadata,
        manuscript=manuscript,
        workbook_data=workbook_data,
        scorecard=scorecard,
        is_approved_master=is_approved_master,
        width_fn=_width,
        wrap_fn=_wrap,
    )
    fill_toc_pages(
        pdf,
        toc_pages,
        pdf.toc_items,
        concept_id=concept_id,
        metadata=metadata,
        manuscript=manuscript,
        is_approved_master=is_approved_master,
        workbook=workbook,
        width_fn=_width,
        wrap_fn=_wrap,
    )
    pdf.outline_items = [('Cover', 1), ('Table of Contents', toc_pages[0] + 1)] + [
        (f"[{it.get('badge', '')}] {it.get('title', '')}".strip(), int(it.get('page', 1)))
        for it in pdf.toc_items
    ]
    return pdf.finish()


def _svg_assets(rendered):
    """Normalize named SVG collections without importing sibling internals."""
    if isinstance(rendered, dict):
        result = {}
        for name, value in rendered.items():
            if isinstance(value, str) and '<svg' in value:
                result[str(name)] = value
            elif isinstance(value, dict) and isinstance(value.get('svg'), str):
                result[str(name)] = value['svg']
        return result
    result = {}
    for index, value in enumerate(rendered):
        if isinstance(value, str):
            result[str(index + 1)] = value
        elif isinstance(value, dict) and isinstance(value.get('svg'), str):
            result[str(value.get('id', value.get('name', index + 1)))] = value['svg']
    return result


def _original_svg(svg):
    root = ET.fromstring(svg)
    if root.tag != '{http://www.w3.org/2000/svg}svg' or not root.get('viewBox'):
        raise ValueError('SVG requires an SVG namespace and viewBox')
    if any(token in svg for token in (chr(0x2122), chr(0x00AE), 'i.ytimg.com', 'undefined', 'NaN')):
        raise ValueError('Invalid or prohibited SVG content')
    for node in root.iter():
        if node.tag.rsplit('}', 1)[-1] in {'image', 'script', 'foreignObject'}:
            raise ValueError('Only original static vector artwork is allowed')
        for name, value in node.attrib.items():
            if name.rsplit('}', 1)[-1] == 'href' and not value.startswith('#'):
                raise ValueError('External SVG resources are not allowed')
    return svg


def _epub_art(state, concept_id, volume_id=None):
    metadata, manuscript, workbook, diagrams, scorecard, approved = _unpack_state(state, volume_id=volume_id)
    diagram_assets = _svg_assets(render_all_diagrams_for_concept(diagrams, concept_id))
    mockups = _svg_assets(render_all_concept_mockups(concept_id, metadata, scorecard))
    if len(diagram_assets) != 8:
        raise ValueError('Expected eight original concept diagrams')
    cover_keys = [key for key in mockups if 'cover' in key.lower() and 'back' not in key.lower()]
    if not cover_keys:
        raise ValueError('Concept mockups must include a named cover SVG')
    cover_keys.sort(key=lambda key: ('front' not in key.lower(), len(key), key))
    art = {'cover.svg': mockups[cover_keys[0]], 'scorecard.svg': render_scorecard_svg(scorecard, concept_id)}
    for index, (_, svg) in enumerate(sorted(diagram_assets.items()), 1):
        art[f'diag_{index:02d}.svg'] = svg
    return {name: _original_svg(svg) for name, svg in art.items()}


def _escape(value):
    value = _strip_xml_controls(str(value))
    return html.escape(value.replace(chr(0x2122), '').replace(chr(0x00AE), ''), quote=True)


def _xhtml(title, body):
    return ('<?xml version="1.0" encoding="utf-8"?>\n'
            '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en">'
            '<head><title>' + _escape(title) + '</title><link rel="stylesheet" type="text/css" href="styles.css"/></head>'
            '<body>' + body + '</body></html>')


_INLINE_HTTP_URL_RE = re.compile(r'(https?://[^\s<>"\'|)\]]+)', re.IGNORECASE)


def _linkify_escaped_line(line: str) -> str:
    parts = _INLINE_HTTP_URL_RE.split(line)
    if len(parts) == 1:
        return _escape(line)
    out = []
    for idx, part in enumerate(parts):
        if idx % 2 == 1:
            clean_url = part.rstrip('.,;:')
            trailing = part[len(clean_url):]
            esc_url = _escape(clean_url)
            out.append('<a href="' + esc_url + '">' + esc_url + '</a>' + _escape(trailing))
        else:
            out.append(_escape(part))
    return ''.join(out)


def _markup(value):
    if isinstance(value, dict):
        if 'rows' in value:
            caption_raw = value.get('caption') if value.get('caption') not in (None, '') else value.get('title')
            cap = '<caption>' + _escape(caption_raw) + '</caption>' if caption_raw not in (None, '') else ''
            raw_rows = list(value['rows'])
            headers = value.get('headers') or value.get('columns') or value.get('header') or []
            if not headers:
                dict_keys = []
                for r in raw_rows:
                    if isinstance(r, dict):
                        for k in r:
                            if k not in dict_keys:
                                dict_keys.append(k)
                if dict_keys:
                    headers = [str(k) for k in dict_keys]
            head = '<thead><tr>' + ''.join('<th scope="col">' + _escape(c) + '</th>' for c in headers) + '</tr></thead>' if headers else ''
            rows = []
            for row in raw_rows:
                cells = _aligned_row_cells(row, headers, value.get('keys'))
                rows.append('<tr>' + ''.join('<td>' + _markup(c) + '</td>' for c in cells) + '</tr>')
            return '<table>' + cap + head + '<tbody>' + ''.join(rows) + '</tbody></table>'
        return '<dl>' + ''.join(
            '<dt>' + _escape(str(k).replace('_', ' ').title()) + '</dt><dd>' + _markup(v) + '</dd>'
            for k, v in value.items()
            if k not in INTERNAL_META_DENY_KEYS
        ) + '</dl>'
    if isinstance(value, (list, tuple)):
        return '<ul>' + ''.join('<li>' + _markup(item) + '</li>' for item in value) + '</ul>'
    if value is None:
        return ''
    out_lines = []
    for line in str(value).splitlines():
        out_lines.append('<p>' + _linkify_escaped_line(line) + '</p>')
    return ''.join(out_lines)


def render_fymc_epub_bytes(state: dict, concept_id: str = 'concept_a', _art=None, *, volume_id: object = None) -> bytes:
    get_concept(concept_id)
    metadata, manuscript, workbook, diagrams, scorecard, approved = _unpack_state(state, volume_id=volume_id)
    is_approved_master = approved is not None and approved == concept_id
    chapters = _records({'manuscript': manuscript}, 'manuscript', 'chapters', 12)
    art = _epub_art(state, concept_id, volume_id=volume_id) if _art is None else _art
    diagram_keys = sorted(str(diagram.get('id', diagram.get('diagram_id', f'diagram_{i + 1:02d}')))
                          for i, diagram in enumerate(diagrams))
    diagram_map: dict[str, int] = {}
    for i, key in enumerate(diagram_keys, 1):
        diagram_map[key] = i
        diagram_map[DEFAULT_DIAGRAM_IDS[i - 1]] = i
        for prefix in ('diag', 'diagram'):
            for separator in ('_', '-'):
                diagram_map[f'{prefix}{separator}{i:02d}'] = i
                diagram_map[f'{prefix}{separator}{i}'] = i
    vol_num_label = _fmt_vol_number(metadata.get('volume_number', '001'))
    title = f"{BOOK_SERIES}: {metadata.get('title', 'HEIR HUNTING')}, Volume {vol_num_label}"
    digest = hashlib.sha256(json.dumps(state, sort_keys=True, default=str).encode()).hexdigest()
    volume_identity = metadata.get('volume_slug') or (
        resolve_volume_slug(volume_id) if volume_id is not None else metadata.get('volume_number', '001'))
    identifier_data = json.dumps([concept_id, digest, str(metadata.get('volume_id', '')), str(volume_identity)])
    identifier = 'urn:sha256:' + hashlib.sha256(identifier_data.encode()).hexdigest()
    cover_body = (
        '<div class="cover-wrap"><h1>' + _escape(title) + '</h1>'
        '<img src="images/cover.svg" alt="Original concept cover"/>'
    )
    if is_approved_master:
        edition = '<p class="imprint-badge">OWNER-APPROVED MASTER EDITION - ' + _escape(concept_id.upper().replace('_', ' ')) + '</p></div>'
    else:
        edition = '<p class="imprint-badge">CONCEPT PREVIEW EDITION - AWAITING OWNER DESIGN APPROVAL</p></div>'
    pages = [('cover.xhtml', 'Cover', cover_body + edition)]
    scorecard_body = render_epub_scorecard_body(
        scorecard,
        RATING_SYSTEM_NAME,
        _format_scorecard_for_export(scorecard),
        _escape,
        _markup,
    )
    pages.append(('scorecard.xhtml', 'Money-to-Manpower Scorecard', scorecard_body))
    toc_entries = [
        {'href': 'cover.xhtml', 'badge': 'CV', 'label': 'Cover', 'subtitle': ''},
        {'href': 'scorecard.xhtml', 'badge': 'SC', 'label': 'Money-to-Manpower Scorecard', 'subtitle': ''},
    ]
    for index, chapter in enumerate(chapters, 1):
        heading = str(chapter.get('title', f'Chapter {index}'))
        raw_diagram = chapter.get('diagram_id')
        if raw_diagram is None or raw_diagram == '':
            number = (index - 1) % 8 + 1
        else:
            number = diagram_map.get(str(raw_diagram), 0)
        if not 1 <= number <= 8:
            raise ValueError('Chapter diagram reference must identify diagram 01 through 08')
        projected_ch = project_chapter_for_reader(chapter)
        body = render_epub_chapter_body(
            index,
            chapter,
            projected_ch,
            number,
            _escape,
            _linkify_escaped_line,
            _markup,
            _canonical_youtube_url,
            _extract_citation_ts_fields,
            _fmt_citation_hms,
        )
        pages.append((f'chapter_{index:02d}.xhtml', heading, body))
        toc_entries.append({
            'href': f'chapter_{index:02d}.xhtml',
            'badge': f'{index:02d}',
            'label': heading,
            'subtitle': str(projected_ch.get('subtitle') or ''),
        })
    appendix = _build_practitioner_appendix(metadata, manuscript, state, volume_id=volume_id)
    appendix_body = (
        '<header class="ch-banner"><p class="ch-kicker">APPENDIX</p>'
        '<h1>Appendix: Practitioner YouTube Reference Directory</h1></header>'
        + _markup(appendix)
    )
    pages.append(('appendix.xhtml', 'Appendix', appendix_body))
    toc_entries.append({'href': 'appendix.xhtml', 'badge': 'AP', 'label': 'Appendix', 'subtitle': ''})
    nav = _xhtml('Contents', render_epub_nav_body(toc_entries, metadata, _escape))
    ncx = ('<?xml version="1.0" encoding="utf-8"?><ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1" xml:lang="en">'
           '<head><meta name="dtb:uid" content="' + identifier + '"/><meta name="dtb:depth" content="1"/><meta name="dtb:totalPageCount" content="0"/><meta name="dtb:maxPageNumber" content="0"/></head><docTitle><text>' + _escape(title) + '</text></docTitle><navMap>')
    for index, (name, label, _) in enumerate(pages, 1):
        ncx += f'<navPoint id="n{index}" playOrder="{index}"><navLabel><text>{_escape(label)}</text></navLabel><content src="{name}"/></navPoint>'
    ncx += '</navMap></ncx>'
    manifest = '<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/><item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/><item id="css" href="styles.css" media-type="text/css"/>'
    spine = ''
    rendered_xhtml_pages = [(name, label, _xhtml(label, body)) for name, label, body in pages]
    for index, (name, _, xhtml_doc) in enumerate(rendered_xhtml_pages):
        doc_root = ET.fromstring(xhtml_doc)
        has_inline_svg = any(el.tag == '{http://www.w3.org/2000/svg}svg' for el in doc_root.iter())
        item_props = ' properties="svg"' if has_inline_svg else ''
        manifest += f'<item id="p{index}" href="{name}" media-type="application/xhtml+xml"{item_props}/>'
        spine += f'<itemref idref="p{index}"/>'
    for index, name in enumerate(art):
        prop = ' properties="cover-image"' if name == 'cover.svg' else ''
        manifest += f'<item id="art{index}" href="images/{name}" media-type="image/svg+xml"{prop}/>'
    modified = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    opf = ('<?xml version="1.0" encoding="utf-8"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="book-id" xml:lang="en">'
           '<metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="book-id">' + identifier + '</dc:identifier><dc:title>' + _escape(title) + '</dc:title><dc:language>en</dc:language><dc:creator>' + _escape(PARENT_BRAND) + '</dc:creator><meta property="dcterms:modified">' + modified + '</meta></metadata><manifest>' + manifest + '</manifest><spine toc="ncx">' + spine + '</spine></package>')
    files = {'META-INF/container.xml': '<?xml version="1.0"?><container xmlns="urn:oasis:names:tc:opendocument:xmlns:container" version="1.0"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>',
             'OEBPS/content.opf': opf, 'OEBPS/nav.xhtml': nav, 'OEBPS/toc.ncx': ncx,
             'OEBPS/styles.css': build_epub_styles(concept_id)}
    files.update({'OEBPS/' + name: xhtml_doc for name, _, xhtml_doc in rendered_xhtml_pages})
    files.update({'OEBPS/images/' + name: svg for name, svg in art.items()})
    output = io.BytesIO()
    with zipfile.ZipFile(output, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr('mimetype', b'application/epub+zip', compress_type=zipfile.ZIP_STORED)
        for name, content in files.items():
            if name.endswith(('.xml', '.opf', '.ncx', '.xhtml', '.svg')):
                ET.fromstring(content)
            archive.writestr(name, content.encode('utf-8'))
    return output.getvalue()


def compute_export_inputs_sha256(
    metadata: object,
    manuscript: object,
    workbook: object,
    diagrams: object,
    scorecard: object,
    concept_id: str,
    sources: object = None,
) -> str:
    meta_d = metadata if isinstance(metadata, dict) else {}
    ms_d = manuscript if isinstance(manuscript, dict) else {}
    wb_d = workbook if isinstance(workbook, dict) else {}
    sc_d = scorecard if isinstance(scorecard, dict) else {}
    diag_list = diagrams.get('diagrams') if isinstance(diagrams, dict) else (list(diagrams) if isinstance(diagrams, (list, tuple)) else [])
    ms_clean = {k: v for k, v in ms_d.items() if k not in ('updated_at', 'generated_at')}
    wb_clean = {k: v for k, v in wb_d.items() if k not in ('updated_at', 'generated_at')}
    sc_clean = {k: v for k, v in sc_d.items() if k not in ('updated_at', 'generated_at')}
    supp_sources = None
    if sources not in (None, '') and not _is_placeholder_appendix(sources):
        supp_sources = _strip_internal_nested(sources, 'sources')
    payload = {
        'concept_id': str(concept_id or ''),
        'public_origin': _public_origin(),
        'volume_id': str(meta_d.get('volume_id') or meta_d.get('volume_slug') or FLAGSHIP_VOLUME_ID),
        'volume_number': _fmt_vol_number(meta_d.get('volume_number', '001')),
        'title': str(meta_d.get('title') or ''),
        'subtitle': str(meta_d.get('subtitle') or ''),
        'manuscript': ms_clean,
        'workbook': wb_clean,
        'diagrams': diag_list,
        'scorecard': sc_clean,
        'supplementary_sources': supp_sources,
    }
    return hashlib.sha256(json.dumps(payload, sort_keys=True, ensure_ascii=False, default=str).encode('utf-8', errors='surrogatepass')).hexdigest()


def _package_files(state, concept_id, volume_id=None):
    metadata, manuscript, workbook, diagrams, scorecard, approved = _unpack_state(state, volume_id=volume_id)
    files = {fmt + '.pdf': render_fymc_pdf_bytes(state, concept_id, fmt, volume_id=volume_id)
             for fmt in ('digital_pdf', 'print_6x9_pdf', 'workbook_pdf')}
    art = _epub_art(state, concept_id, volume_id=volume_id)
    files['book.epub'] = render_fymc_epub_bytes(state, concept_id, _art=art, volume_id=volume_id)
    for name, svg in art.items():
        files['art/' + name] = svg.encode('utf-8')
    supp_sources = _resolve_supplementary_sources(state, volume_id)
    source_inputs_sha = compute_export_inputs_sha256(
        metadata, manuscript, workbook, diagrams, scorecard, concept_id, sources=supp_sources
    )
    manifest = {'concept_id': concept_id,
                'volume_id': str(metadata.get('volume_id') or metadata.get('volume_slug') or FLAGSHIP_VOLUME_ID),
                'approved': approved == concept_id,
                'edition_status': 'approved_master' if approved == concept_id else 'concept_preview',
                'preview_only': not bool(isinstance(state.get('gates'), dict) and state['gates'].get('public_deploy_approved')),
                'renderer_revision': EXPORT_RENDERER_REVISION,
                'source_inputs_sha256': source_inputs_sha,
                'files': {name: {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()} for name, data in files.items()}}
    files['manifest.json'] = json.dumps(manifest, indent=2).encode('utf-8')
    return files


def _zip_files(files):
    output = io.BytesIO()
    with zipfile.ZipFile(output, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
        for name, content in files.items():
            archive.writestr(name, content)
    return output.getvalue()


def render_fymc_bundle_zip_bytes(state: dict, concept_id: str = 'concept_a', *, volume_id: object = None) -> bytes:
    pkg = _package_files(state, concept_id) if volume_id is None else _package_files(state, concept_id, volume_id=volume_id)
    return _zip_files(pkg)


def _write_durable_file(path: Path, data: bytes) -> None:
    fd = os.open(str(path), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    with os.fdopen(fd, 'wb') as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())


def _write_export_journal(previews_dir: Path, journal_path: Path, concept_id: str, payload: dict) -> None:
    serialized = json.dumps(payload, indent=2, ensure_ascii=False, allow_nan=False) + '\n'
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode='w', encoding='utf-8', dir=str(previews_dir),
            prefix=f'.export_journal_{concept_id}.tmp.', suffix='.json', delete=False,
        ) as tmp:
            tmp_path = Path(tmp.name)
            tmp.write(serialized)
            tmp.flush()
            os.fsync(tmp.fileno())
        os.replace(tmp_path, journal_path)
        _fsync_dir(previews_dir)
    finally:
        if tmp_path is not None:
            tmp_path.unlink(missing_ok=True)


def _recover_volume_export_journal(directory: Path, concept_id: str) -> None:
    """Roll back an interrupted nested-volume swap before starting another export."""
    previews_dir = directory.parent
    journal_path = previews_dir / f'.export_journal_{concept_id}.json'
    if not journal_path.exists():
        return
    if journal_path.is_symlink():
        raise ValueError('Invalid export journal')
    payload = json.loads(journal_path.read_text(encoding='utf-8'))
    if (not isinstance(payload, dict) or payload.get('concept_id') != concept_id
            or payload.get('target') != directory.name
            or not isinstance(payload.get('had_existing'), bool)):
        raise ValueError('Invalid export journal')
    paths = {}
    for key, prefix in (('stage', concept_id + '.stage.'), ('backup', concept_id + '.prev.')):
        name = payload.get(key)
        if (not isinstance(name, str) or not name.startswith(prefix)
                or Path(name).name != name or '/' in name or '\\' in name):
            raise ValueError('Invalid export journal path')
        path = previews_dir / name
        if path.is_symlink() or (path.exists() and not path.is_dir()):
            raise ValueError('Invalid export recovery directory')
        paths[key] = path
    stage, backup = paths['stage'], paths['backup']
    if directory.is_symlink() or (directory.exists() and not directory.is_dir()):
        raise ValueError('Invalid export recovery target')
    if payload['had_existing']:
        if backup.exists():
            if directory.exists():
                shutil.rmtree(directory)
            os.replace(backup, directory)
            _fsync_dir(previews_dir)
        elif not directory.exists():
            raise ValueError('Export recovery is missing the previous package')
    elif directory.exists():
        shutil.rmtree(directory)
        _fsync_dir(previews_dir)
    if stage.exists():
        shutil.rmtree(stage)
        _fsync_dir(previews_dir)
    journal_path.unlink()
    _fsync_dir(previews_dir)


def export_concept_package(root_dir: Path, state: dict, concept_id: str = 'concept_a', *, volume_id: object = None) -> dict:
    if concept_id not in {'concept_a', 'concept_b', 'concept_c'}:
        raise ValueError('Unknown concept id')
    root = Path(root_dir).resolve()
    slug = _resolve_state_volume_slug(state, volume_id)
    directory = root / 'publishing' / 'previews'
    if slug != FLAGSHIP_VOLUME_ID:
        directory = directory / slug
    directory = directory / concept_id
    if os.path.commonpath([str(root), str(directory.resolve())]) != str(root):
        raise ValueError('Preview directory escapes the project root')
    files = _package_files(state, concept_id) if volume_id is None else _package_files(state, concept_id, volume_id=slug)
    files['bundle.zip'] = _zip_files(files)
    with _root_lock(root):
        previews_dir = directory.parent
        previews_dir.mkdir(parents=True, exist_ok=True)
        _recover_export_journals(root)
        if os.path.commonpath([str(root), str(directory.resolve())]) != str(root):
            raise ValueError('Preview directory escapes the project root')
        if slug != FLAGSHIP_VOLUME_ID:
            _fsync_dir(previews_dir.parent)
            _recover_volume_export_journal(directory, concept_id)
        stage_dir = Path(tempfile.mkdtemp(prefix=concept_id + '.stage.', dir=str(previews_dir)))
        backup = directory.with_name(concept_id + '.prev.' + uuid4().hex)
        journal_path = previews_dir / f'.export_journal_{concept_id}.json'
        try:
            staged_dirs = {stage_dir}
            for name, data in files.items():
                path = stage_dir / name
                if not path.resolve().is_relative_to(stage_dir.resolve()):
                    raise ValueError('Preview target escapes staging directory')
                path.parent.mkdir(parents=True, exist_ok=True)
                parent = path.parent
                while parent != stage_dir and stage_dir in parent.parents:
                    staged_dirs.add(parent)
                    parent = parent.parent
                _write_durable_file(path, data)
            for dpath in sorted(staged_dirs, key=lambda p: len(p.parts), reverse=True):
                _fsync_dir(dpath)
            _fsync_dir(previews_dir)
            had_existing = directory.exists()
            _write_export_journal(previews_dir, journal_path, concept_id, {
                'concept_id': concept_id,
                'target': directory.name,
                'stage': stage_dir.name,
                'backup': backup.name,
                'had_existing': had_existing,
                'expected_files': sorted(files.keys()),
            })
            if had_existing:
                os.replace(directory, backup)
                _fsync_dir(previews_dir)
            try:
                os.replace(stage_dir, directory)
                _fsync_dir(previews_dir)
            except OSError:
                if backup.exists():
                    if directory.exists() or directory.is_symlink():
                        if directory.is_dir() and not directory.is_symlink():
                            shutil.rmtree(directory)
                        else:
                            directory.unlink(missing_ok=True)
                    os.replace(backup, directory)
                elif not had_existing and (directory.exists() or directory.is_symlink()):
                    if directory.is_dir() and not directory.is_symlink():
                        shutil.rmtree(directory)
                    else:
                        directory.unlink(missing_ok=True)
                journal_path.unlink(missing_ok=True)
                try:
                    _fsync_dir(previews_dir)
                except OSError:
                    pass
                raise
            journal_path.unlink(missing_ok=True)
            _fsync_dir(previews_dir)
            if backup.exists():
                shutil.rmtree(backup)
                _fsync_dir(previews_dir)
        finally:
            if stage_dir.exists():
                shutil.rmtree(stage_dir)
                _fsync_dir(previews_dir)
        return {'concept_id': concept_id, 'output_dir': str(directory),
                'files': {name: str(directory / name) for name in files},
                'preview_only': json.loads(files['manifest.json'])['preview_only']}


def _compute_renderer_revision() -> str:
    h = hashlib.sha256()
    base = Path(__file__).parent
    for fname in ('exporters.py', 'export_cover.py', 'export_editorial.py', 'export_epub.py'):
        fpath = base / fname
        if fpath.is_file():
            h.update(fname.encode('utf-8') + b'\0' + fpath.read_bytes() + b'\0')
    return h.hexdigest()[:16]


EXPORT_RENDERER_REVISION = _compute_renderer_revision()

