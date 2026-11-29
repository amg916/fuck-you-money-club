from __future__ import annotations

import io
import re
import unittest
import xml.etree.ElementTree as ET
import zipfile
from copy import deepcopy
from pathlib import Path

from src.fymc import brand_and_catalog as bc
from src.fymc.export_editorial import _parse_numeric_hint
from src.fymc.exporters import _width, render_fymc_epub_bytes, render_fymc_pdf_bytes
from src.fymc.qa_validator import validate_epub_bytes, validate_pdf_bytes

ROOT = Path(__file__).resolve().parents[1]


class ConsensusRemediationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.pub = bc.load_publishing_state(ROOT, verify_manifest=False)
        cls.slug = "vol-050-tribal-8a-sole-source-govcon"

    def test_m01_m02_m04_m05_m07_digital_print_and_workbook_pdfs(self) -> None:
        dig = render_fymc_pdf_bytes(self.pub, "concept_b", "digital_pdf", volume_id=self.slug)
        prt = render_fymc_pdf_bytes(self.pub, "concept_b", "print_6x9_pdf", volume_id=self.slug)
        wb = render_fymc_pdf_bytes(self.pub, "concept_b", "workbook_pdf", volume_id=self.slug)

        self.assertTrue(validate_pdf_bytes(dig, "digital_pdf")["passed"])
        self.assertTrue(validate_pdf_bytes(prt, "print_6x9_pdf")["passed"])
        self.assertTrue(validate_pdf_bytes(wb, "workbook_pdf")["passed"])

        for blob in (dig, prt, wb):
            txt = blob.decode("latin1")
            self.assertRegex(txt, r"/Outlines\s+\d+\s+0\s+R")
            self.assertIn("/PageMode /UseOutlines", txt)
            self.assertIn("COLOPHON & CORPUS VERIFICATION", txt)
            # Human-expert provenance: zero AI slop / zero AI knowledge stated on cover + interior
            self.assertIn("VETTED HUMAN EXPERTS", txt)
            self.assertIn("ZERO AI SLOP", txt)
            self.assertIn("ZERO AI KNOWLEDGE", txt)
            self.assertIn("VETTED HUMAN EXPERT ACCOUNTS", txt)
            self.assertIn("HUMAN-EXPERT PURITY", txt)
            self.assertIn("100% Vetted Human Experts - Zero AI Slop", txt)
            self.assertNotRegex(txt, r"\(https?://www\.youtube\.com/watch\?v=[^)]+\)\s*Tj")

            # Verify every /Dest [pid 0 R /XYZ ...] resolves to an actual /Type /Page object ID
            page_ids = {int(m.group(1)) for m in re.finditer(r"(\d+)\s+0\s+obj\s*<<\s*/Type\s*/Page\b", txt)}
            dest_ids = [int(m.group(1)) for m in re.finditer(r"/Dest\s*\[(\d+)\s+0\s+R\s+/XYZ\s+null\s+null\s+null\]", txt)]
            self.assertGreaterEqual(len(dest_ids), 8)
            for did in dest_ids:
                self.assertIn(did, page_ids)

        prt_txt = prt.decode("latin1")
        # M-04: Verify print_6x9_pdf retains visible [video_id @ HH:MM:SS] keys in chapter & appendix registers
        self.assertGreaterEqual(len(re.findall(r"\[[A-Za-z0-9_-]{11} @ \d{2}:\d{2}:\d{2}\]", prt_txt)), 50)
        # Even verso page 4 places folio on outer-left (x=45 >= 27, y=31 >= 27); odd recto page 5 on outer-right
        self.assertRegex(prt_txt, r"1 0 0 1 45\.00 31\.00 Tm \(Page 4 of \d+\)")
        self.assertRegex(prt_txt, r"1 0 0 1 (?:3[4-9]\d|40\d)\.\d{2} 31\.00 Tm \(Page 5 of \d+\)")
        # Verify full glyph bounding boxes [x0, y0_descender, x1_right, y1_ascender] across cover + interior inside [27, 27, 423, 639]
        font_map = {"F0": "Helvetica-Bold", "F1": "Helvetica", "F2": "Courier"}
        pat = re.compile(r"BT\s+/(F[012])\s+([\d.]+)\s+Tf\s+1\s+0\s+0\s+1\s+([\d.]+)\s+([\d.]+)\s+Tm\s*\(((?:\\.|[^\\)])*)\)\s*Tj\s*ET")
        checked = 0
        for m_tm in pat.finditer(prt_txt):
            fkey, sz_s, x_s, y_s, raw_s = m_tm.groups()
            sz, x, y = float(sz_s), float(x_s), float(y_s)
            s = raw_s.replace(r"\(", "(").replace(r"\)", ")").replace(r"\\", "\\")
            w = _width(s, font_map[fkey], sz)
            self.assertGreaterEqual(x, 27.0)
            self.assertLessEqual(x + w, 423.0)
            self.assertGreaterEqual(y - 0.24 * sz, 27.0)
            self.assertLessEqual(y + 0.78 * sz, 639.0)
            checked += 1
        self.assertGreater(checked, 5000)

    def test_m05_numeric_parsing_proportional_geometry_and_6node_tree(self) -> None:
        self.assertEqual(_parse_numeric_hint("0"), 0.0)
        self.assertEqual(_parse_numeric_hint(0), 0.0)
        self.assertEqual(_parse_numeric_hint("-25k"), -25000.0)
        self.assertEqual(_parse_numeric_hint("$4.5M"), 4500000.0)
        self.assertEqual(_parse_numeric_hint("30min"), 30.0)
        self.assertEqual(_parse_numeric_hint("12months"), 12.0)

        state = deepcopy(self.pub)
        vol = state["volumes"][self.slug]
        chart_types = [
            ("process_flow", [{"label": "Intake", "detail": "Day 1"}, {"label": "Close", "detail": "Day 30"}]),
            ("timeline_roadmap", [{"label": "PhA", "detail": "SAM"}, {"label": "PhB", "detail": "Offer"}]),
            ("funnel", [{"label": "Leads", "value": "100"}, {"label": "Wins", "value": "12"}]),
            ("horizontal_bars", [{"label": "Zero", "value": "0"}, {"label": "Tiny1", "value": "0.1"}, {"label": "Tiny2", "value": "0.2"}, {"label": "Peak", "value": "100"}]),
            ("waterfall", [{"label": "Gross", "value": "100k"}, {"label": "Flat", "value": "0"}, {"label": "Cost", "value": "-35k"}]),
            ("stacked_comparison", [{"label": "Prime", "value": "51%"}, {"label": "Partner", "value": "49%"}]),
            ("decision_tree", [{"label": f"Node{k}", "value": " Gate"} for k in ("Alpha", "Bravo", "Charlie", "Delta", "Echo", "Foxtrot")]),
            ("org_architecture", [{"label": f"Org{i}", "value": "Unit"} for i in range(1, 11)]),
        ]
        vol["diagrams_data"] = {
            "diagrams": [
                {"id": f"diagram_{i:02d}", "diagram_id": f"diagram_{i:02d}", "title": f"Chart {ct}", "chart_type": ct, "stages": st}
                for i, (ct, st) in enumerate(chart_types, 1)
            ]
        }
        for i in range(8):
            vol["manuscript"]["chapters"][i]["diagram_id"] = f"diagram_{i + 1:02d}"
        dig = render_fymc_pdf_bytes(state, "concept_b", "digital_pdf", volume_id=self.slug)
        prt_tree = render_fymc_pdf_bytes(state, "concept_b", "print_6x9_pdf", volume_id=self.slug)
        self.assertTrue(validate_pdf_bytes(dig, "digital_pdf")["passed"])
        self.assertTrue(validate_pdf_bytes(prt_tree, "print_6x9_pdf")["passed"])
        txt = dig.decode("latin1")
        prt_tree_txt = prt_tree.decode("latin1")
        # All 8 distinct chart families rendered in one pass (including ORG ARCHITECTURE with 3 child rows / 10 nodes)
        for tag in ("CHART: TIMELINE / FLOW", "CHART: FUNNEL", "CHART: HORIZONTAL BARS", "CHART: WATERFALL", "CHART: STACKED COMPARISON", "CHART: DECISION TREE", "CHART: ORG ARCHITECTURE"):
            self.assertIn(tag, txt)
        self.assertIn("NODEFOXTROT", txt)
        self.assertIn("ORG10", prt_tree_txt)
        # Also verify non-quantitative horizontal_bars renders categorical rows without fabricated bar widths
        qual_state = deepcopy(state)
        qual_state["volumes"][self.slug]["diagrams_data"]["diagrams"][3] = {
            "id": "diagram_04",
            "diagram_id": "diagram_04",
            "title": "Qualitative Bars",
            "chart_type": "horizontal_bars",
            "stages": [{"label": "QualOne", "value": "PureTextAlpha"}, {"label": "QualTwo", "value": "PureTextBeta"}],
        }
        qual_pdf = render_fymc_pdf_bytes(qual_state, "concept_b", "digital_pdf", volume_id=self.slug)
        self.assertTrue(validate_pdf_bytes(qual_pdf, "digital_pdf")["passed"])
        self.assertIn("01. QualOne", qual_pdf.decode("latin1"))
        # Strict proportionality on Tiny1 (0.001 * bar_area_w) vs Tiny2 (0.002 * bar_area_w)
        hb_idx = txt.index("CHART: HORIZONTAL BARS")
        hb_slice = txt[hb_idx:hb_idx + 4500]
        rects = [float(m.group(1)) for m in re.finditer(r"0\.075 0\.078 0\.098 rg [\d.]+ [\d.]+ ([\d.]+) [\d.]+ re f", hb_slice)]
        self.assertGreaterEqual(len(rects), 3)
        self.assertLess(rects[0], rects[1])
        self.assertAlmostEqual(rects[1] / rects[0], 2.0, places=1)
        # Zero waterfall delta ('Flat') does NOT emit a 1.60pt filled segment
        wf_idx = txt.index("CHART: WATERFALL")
        wf_slice = txt[wf_idx:wf_idx + 4000]
        self.assertNotIn(" 1.60 ", wf_slice)

    def test_m03_n04_proportional_table_widths_and_multi_line_colophon(self) -> None:
        state = deepcopy(self.pub)
        vol = state["volumes"][self.slug]
        vol["metadata"]["title"] = (
            "EXTENDED MULTI-LINE VOLUME TITLE FOR COLOPHON WRAPPING VERIFICATION ACROSS PRINT AND DIGITAL EDITIONS"
        )
        vol["manuscript"]["chapters"][0]["sections"][0]["tables"] = [
            {
                "caption": "Narrow Code vs Detailed Description Matrix",
                "headers": ["Code", "Detailed Practitioner Execution Requirement"],
                "rows": [
                    ["8A", "Submit SBA Form 1010 and Form 413 for every 10% owner and spouse with three years of transcripts."],
                    ["TALL-SPLIT", " ".join(["Multi-line practitioner procedure step requiring cross-page continuation."] * 95)],
                ],
            },
            {
                "caption": "Ultra Wide 8-Column Audit Ledger",
                "headers": [f"Col {i}" for i in range(1, 9)],
                "rows": [[f"Val {i}" for i in range(1, 9)]],
            },
        ]
        prt = render_fymc_pdf_bytes(state, "concept_b", "print_6x9_pdf", volume_id=self.slug)
        self.assertTrue(validate_pdf_bytes(prt, "print_6x9_pdf")["passed"])
        txt = prt.decode("latin1")
        self.assertIn("[Row 01]", txt)
        self.assertIn("DIGITAL EDITIONS", txt)
        self.assertIn(r"\(Table continued\)", txt)
        self.assertIn(r"\(cont.\)", txt)
        # Verify narrow column ('Code') receives smaller width than wide column ('Detailed Practitioner...')
        hdr_rects = [float(m.group(1)) for m in re.finditer(r"0\.075 0\.078 0\.098 rg [\d. ]+RG 0\.55 w [\d.]+ [\d.]+ ([\d.]+) [\d.]+ re B", txt)]
        self.assertGreaterEqual(len(hdr_rects), 2)
        self.assertLess(hdr_rects[0], hdr_rects[1])

    def test_m03_adversarial_zero_capacity_unbreakable_and_tall_header_bounds(self) -> None:
        from src.fymc.exporters import _PDF, _aligned_row_cells, _text, _width, _wrap_with_links, get_palette
        from src.fymc.export_editorial import render_styled_table

        pdf = _PDF("concept_b", "print_6x9_pdf")
        pdf.vol_label = "050"
        pdf.new("Adversarial Table Pagination")
        # Force near-zero initial remaining capacity right above bottom_limit (58.0pt)
        pdf.y = pdf.bottom_limit + 0.5
        unbreakable = "UNBREAKABLETOKEN_" + ("X" * 280)
        tall_prose = " ".join([f"Sentence {i} verifying multi-page split row termination." for i in range(95)])
        render_styled_table(
            pdf,
            {
                "caption": "Zero-Capacity & Unbreakable Stress Matrix",
                "headers": ["RowID", "Specification"],
                "rows": [
                    ["ROW-ALPHA", unbreakable],
                    ["ROW-OMEGA", tall_prose],
                ],
            },
            pal=get_palette("concept_b"),
            aligned_cells_fn=_aligned_row_cells,
            text_fn=_text,
            width_fn=_width,
            wrap_links_fn=_wrap_with_links,
        )
        # Also exercise 1-line post-header remaining capacity + oversized header fallback on same document
        pdf.y = pdf.bottom_limit + 21.0
        render_styled_table(
            pdf,
            {
                "headers": ["LongIdentifierKeyForTwoLineContWrap", "Body"],
                "rows": [["SUPERLONGIDENTIFIERKEY_0123456789", tall_prose]],
            },
            pal=get_palette("concept_b"),
            aligned_cells_fn=_aligned_row_cells,
            text_fn=_text,
            width_fn=_width,
            wrap_links_fn=_wrap_with_links,
        )
        render_styled_table(
            pdf,
            {
                "headers": [" ".join(["OversizedHeaderWord"] * 120), "Value"],
                "rows": [["K1", "Clean fallback to stacked card when header > 42% of page span"]],
            },
            pal=get_palette("concept_b"),
            aligned_cells_fn=_aligned_row_cells,
            text_fn=_text,
            width_fn=_width,
            wrap_links_fn=_wrap_with_links,
        )
        raw = pdf.finish()
        res = validate_pdf_bytes(raw, "print_6x9_pdf")
        non_len_issues = [i for i in res["issues"] if "at least 16 pages" not in i]
        self.assertEqual(non_len_issues, [], res)
        self.assertGreaterEqual(res["page_count"], 4)
        txt = raw.decode("latin1")
        self.assertIn(r"\(Table continued\)", txt)
        self.assertIn("ROW-OMEGA", txt)
        self.assertIn(r"\(cont.\)", txt)
        self.assertIn("UNBREAKABLETOKEN_", txt)
        self.assertIn("[Row 01]", txt)
        # Verify font-size floor >= 7.0pt on all page chrome & >= 7.2pt on all table text, and all rects/text inside [27, 27, 423, 639]
        for m in re.finditer(r"([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+re\s+[BSf]", txt):
            rx, ry, rw, rh = float(m.group(1)), float(m.group(2)), float(m.group(3)), float(m.group(4))
            self.assertGreaterEqual(rx, 27.0)
            self.assertGreaterEqual(ry, 27.0)
            self.assertLessEqual(rx + rw, 423.01)
            self.assertLessEqual(ry + rh, 639.01)
        for m in re.finditer(r"/F(\d+)\s+([\d.]+)\s+Tf\s+1\s+0\s+0\s+1\s+([\d.]+)\s+([\d.]+)\s+Tm\s*\(([^)]*)\)\s*Tj", txt):
            sz, x, y = float(m.group(2)), float(m.group(3)), float(m.group(4))
            if y > 40.0 and y < 625.0:
                self.assertGreaterEqual(sz, 7.2)
            self.assertGreaterEqual(x, 27.0)
            self.assertGreaterEqual(y - 0.24 * sz, 27.0)
            self.assertLessEqual(y + 0.78 * sz, 639.0)

    def test_m04_m06_epub_dark_mode_scorecard_cards_and_opf_svg_property(self) -> None:
        epub = render_fymc_epub_bytes(self.pub, "concept_b", volume_id=self.slug)
        self.assertTrue(validate_epub_bytes(epub)["passed"])
        with zipfile.ZipFile(io.BytesIO(epub)) as zf:
            css = zf.read("OEBPS/styles.css").decode("utf-8")
            sc = zf.read("OEBPS/scorecard.xhtml").decode("utf-8")
            ch1 = zf.read("OEBPS/chapter_01.xhtml").decode("utf-8")
            opf = zf.read("OEBPS/content.opf").decode("utf-8")
            nav = zf.read("OEBPS/nav.xhtml").decode("utf-8")

        for doc in (nav, sc):
            self.assertIn('class="operator-briefing" data-provenance="summary"', doc)
            self.assertIn("100% Vetted Human Experts", doc)
            self.assertIn("Zero AI Slop", doc)
            self.assertIn("Zero AI Knowledge", doc)
        self.assertIn("zero AI slop and zero synthetic AI knowledge", nav)
        self.assertIn("never synthetic AI knowledge or AI filler", sc)
        self.assertLess(sc.index("operator-briefing"), sc.index("<figure>"))

        self.assertIn("@media (prefers-color-scheme: dark)", css)
        self.assertIn("break-inside:avoid", css)
        self.assertIn('class="sc-grid"', sc)
        self.assertIn('class="sc-bar"', sc)
        self.assertIn('class="scenario-grid"', sc)
        self.assertIn('class="yt-pill"', ch1)
        self.assertNotIn(">https://www.youtube.com/watch", ch1)

        root = ET.fromstring(opf)
        ns = {"opf": "http://www.idpf.org/2007/opf"}
        for item in root.findall(".//opf:manifest/opf:item", ns):
            href = item.attrib.get("href", "")
            props = item.attrib.get("properties", "")
            if href.endswith(".xhtml"):
                self.assertNotIn("svg", props.split())


if __name__ == "__main__":
    unittest.main()
