from __future__ import annotations

import re
import unittest
from pathlib import Path

from src.fymc import brand_and_catalog as bc
from src.fymc.export_print_wrap import (
    compute_print_wrap_geometry,
    render_fymc_print_wrap_pdf_bytes,
)
from src.fymc.exporters import _width

ROOT = Path(__file__).resolve().parents[1]


class PrintWrapCoverTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.pub = bc.load_publishing_state(ROOT, verify_manifest=False)
        cls.slug = "vol-050-tribal-8a-sole-source-govcon"

    def test_geometry_math_and_bounds_for_kdp_ingram_and_lulu(self) -> None:
        g_kdp = compute_print_wrap_geometry(186, provider="kdp")
        # 186 * 0.002252 = 0.418872 in -> 30.16 pt; total_w = 18 + 864 + 30.16 = 912.16 pt; total_h = 666.00 pt
        self.assertAlmostEqual(g_kdp["spine_in"], 0.418872, places=5)
        self.assertEqual(g_kdp["media_box"], (0.0, 0.0, 912.16, 666.0))
        self.assertEqual(g_kdp["trim_box"], (9.0, 9.0, 903.16, 657.0))

        # Barcode box must sit strictly inside back_safe_box
        bx0, by0, bx1, by1 = g_kdp["back_safe_box"]
        ix, iy, iw, ih = g_kdp["isbn_barcode_box"]
        self.assertGreaterEqual(ix, bx0)
        self.assertGreaterEqual(iy, by0)
        self.assertLessEqual(ix + iw, bx1)
        self.assertLessEqual(iy + ih, by1)

        g_lulu = compute_print_wrap_geometry(186, provider="lulu")
        self.assertAlmostEqual(g_lulu["spine_in"], (186 / 444.0) + 0.06, places=5)
        lulu_blob = render_fymc_print_wrap_pdf_bytes(
            self.pub,
            "concept_b",
            volume_id=self.slug,
            page_count=186,
            provider="lulu",
            root_dir=ROOT,
        )
        self.assertIn(f"/MediaBox [0 0 {g_lulu['total_w_pt']:.2f} 666.00]", lulu_blob.decode("latin1"))

        with self.assertRaises(ValueError):
            compute_print_wrap_geometry(12, provider="kdp")
        with self.assertRaises(ValueError):
            compute_print_wrap_geometry(900, provider="kdp")
        with self.assertRaises(ValueError):
            compute_print_wrap_geometry(180, provider="unknown_printer")

    def test_render_full_wrap_pdf_provenance_spine_barcode_and_safe_zones(self) -> None:
        geom = compute_print_wrap_geometry(186, provider="kdp")
        blob = render_fymc_print_wrap_pdf_bytes(
            self.pub,
            "concept_b",
            volume_id=self.slug,
            page_count=186,
            provider="kdp",
            isbn13="979-8-9900000-5-0",
            root_dir=ROOT,
        )
        self.assertTrue(blob.startswith(b"%PDF-1.4"))
        self.assertTrue(blob.endswith(b"%%EOF\n"))
        # Verify xref byte offsets match exact "<id> 0 obj" positions in blob
        xref_m = re.search(rb"xref\n0 (\d+)\n((?:\d{10} \d{5} [fn] \n)+)trailer", blob)
        self.assertIsNotNone(xref_m)
        entries = xref_m.group(2).splitlines()
        self.assertEqual(int(xref_m.group(1)), len(entries))
        for obj_id, row in enumerate(entries[1:], 1):
            off = int(row[:10])
            self.assertTrue(blob[off:].startswith(f"{obj_id} 0 obj\n".encode("ascii")))

        txt = blob.decode("latin1")
        self.assertIn("/MediaBox [0 0 912.16 666.00]", txt)
        self.assertIn("/TrimBox [9.00 9.00 903.16 657.00]", txt)
        self.assertIn("100% VETTED HUMAN EXPERTS", txt)
        self.assertIn("ZERO AI SLOP", txt)
        self.assertIn("ZERO AI KNOWLEDGE", txt)
        self.assertIn("CAPITAL / LEVERAGE / FREEDOM", txt)
        self.assertIn("ISBN 979-8-9900000-5-0", txt)
        self.assertIn("1.000 1.000 1.000 rg", txt)  # white barcode box
        self.assertIn("0.0000 -1.0000 1.0000 0.0000", txt)  # vertical spine text matrix

        # Verify every horizontal 1 0 0 1 x y Tm text span stays strictly inside Back Safe Box or Front Safe Box
        bx0, by0, bx1, by1 = geom["back_safe_box"]
        fx0, fy0, fx1, fy1 = geom["front_safe_box"]
        font_map = {"F0": "Helvetica-Bold", "F1": "Helvetica", "F2": "Courier"}
        pat = re.compile(
            r"BT\s+/(F[012])\s+([\d.]+)\s+Tf\s+1\s+0\s+0\s+1\s+([\d.]+)\s+([\d.]+)\s+Tm\s*\(((?:\\.|[^\\)])*)\)\s*Tj\s*ET"
        )
        checked = 0
        for m in pat.finditer(txt):
            fk, sz_s, x_s, y_s, raw_s = m.groups()
            sz, x, y = float(sz_s), float(x_s), float(y_s)
            unesc = raw_s.replace("\\(", "(").replace("\\)", ")").replace("\\\\", "\\")
            tw = _width(unesc, font_map[fk], sz)
            in_back = (x >= bx0 - 0.5) and (x + tw <= bx1 + 0.5) and (y >= by0 - 0.5) and (y + sz * 0.75 <= by1 + 0.5)
            in_front = (x >= fx0 - 0.5) and (x + tw <= fx1 + 0.5) and (y >= fy0 - 0.5) and (y + sz * 0.75 <= fy1 + 0.5)
            self.assertTrue(
                in_back or in_front,
                f"Text {unesc!r} at ({x:.2f}..{x + tw:.2f}, {y:.2f}) fell outside back/front 0.25in safe boxes",
            )
            checked += 1
        self.assertGreaterEqual(checked, 25)


if __name__ == "__main__":
    unittest.main()
