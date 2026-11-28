"""Stage 8 post-remediation delta verification suite (N-01 through N-10)."""
from __future__ import annotations

from copy import deepcopy
import io
import json
import os
from pathlib import Path
import re
import shutil
import tempfile
import threading
import unittest
import urllib.request
import xml.etree.ElementTree as ET
import zipfile

from src.app_server import create_server
from src.fymc.brand_and_catalog import load_publishing_state, sync_publishing_store
from src.fymc.exporters import (
    ALLOWED_CHAPTER_READER_KEYS,
    ALLOWED_NESTED_RECORD_KEYS,
    INTERNAL_META_DENY_KEYS,
    _build_practitioner_appendix,
    _canonical_youtube_url,
    _format_scorecard_for_export,
    export_concept_package,
    project_chapter_for_reader,
    render_fymc_epub_bytes,
    render_fymc_pdf_bytes,
)
from src.fymc.http_routes import (
    _build_practitioner_directory,
    _five_volume_collection,
    _verify_volume_master_artifacts,
)
from src.fymc.provenance_normalizer import (
    ProvenanceRejectionError,
    _best_span_tag,
    _sanitize_existing_tags,
    enforce_volume_provenance,
    load_volume_corpus_index,
    verify_element_span_support,
    verify_volume_span_correspondence,
)
from src.fymc.volume_registry import get_published_volume_ids, get_volume_spec

ROOT = Path(__file__).resolve().parents[1]


class Stage8DeltaVerificationTests(unittest.TestCase):
    def test_n01_strict_spoken_window_polarity_numeric_and_no_clamping_across_49_volumes(self):
        # 1. Exact source-module repairs for M-01 / M-03 / N-01 spoken-window alignment
        vol001_src = (ROOT / "src/fymc/vol001_q01.py").read_text(encoding="utf-8")
        self.assertNotIn("this figure is not a claim", vol001_src)
        self.assertIn("[PBI Research Services — rR4YCKGVNmg @ 00:11:55]", vol001_src)

        vol021_src = (ROOT / "src/fymc/vol021_q07.py").read_text(encoding="utf-8")
        self.assertNotIn("CB8e30IUILU @ 00:26:00", vol021_src)
        self.assertIn("[SHIPHYPE Fulfillment — CB8e30IUILU @ 00:00:35]", vol021_src)

        # Verify spoken segment around 35.52s in CB8e30IUILU explicitly discusses pick fees / items
        c021 = load_volume_corpus_index(ROOT, "vol-021-automated-e-commerce")
        seg_35_text = " ".join(
            str(s.get("text") or "")
            for s in c021["CB8e30IUILU"]["_raw_segs"]
            if 25.0 <= float(s.get("start", 0.0)) <= 50.0
        ).lower()
        self.assertTrue("pick" in seg_35_text or "item" in seg_35_text or "order" in seg_35_text, seg_35_text)

        # 2. All-volume production gate uses strict spoken-window + polarity + contradictory-number checks BY DEFAULT
        totals = {
            "executive_summary": 0,
            "key_metrics": 0,
            "action_checklist": 0,
            "paragraphs": 0,
            "bullets": 0,
            "tables": 0,
            "sops": 0,
            "callouts": 0,
            "diagrams": 0,
        }
        for slug in get_published_volume_ids():
            vdir = ROOT / "publishing" / "volumes" / slug
            ms = json.loads((vdir / "manuscript.json").read_text(encoding="utf-8"))
            diags = json.loads((vdir / "diagrams_data.json").read_text(encoding="utf-8"))
            wb = json.loads((vdir / "workbook.json").read_text(encoding="utf-8"))
            sc = json.loads((vdir / "scorecard.json").read_text(encoding="utf-8"))
            meta = json.loads((vdir / "metadata.json").read_text(encoding="utf-8"))
            res = verify_volume_span_correspondence(ROOT, slug, ms, diags, wb, sc)
            self.assertTrue(res["passed"])
            self.assertTrue(res["check_timestamp_window"])
            self.assertTrue(res["check_polarity"])
            self.assertTrue(res["check_contradictory_numbers"])
            self.assertEqual(len(res["claim_ledger_sha256"]), 64)
            # Persisted metadata.json carries auditable provenance_verification ledger
            pver = meta.get("provenance_verification")
            self.assertIsInstance(pver, dict, f"Missing persisted provenance_verification in {slug}")
            self.assertTrue(pver["passed"])
            self.assertEqual(pver["claim_ledger_sha256"], res["claim_ledger_sha256"])
            for k, cnt in res["verified_counts"].items():
                totals[k] = totals.get(k, 0) + cnt
        self.assertEqual(totals["executive_summary"], 660)
        self.assertEqual(totals["pull_quotes"], 660)
        self.assertEqual(totals["action_checklist"], 3960)
        self.assertEqual(totals["diagrams"], 440)
        self.assertEqual(totals["workbook_worksheets"], 330)
        self.assertEqual(totals["scorecard"], 55)
        self.assertEqual(totals["key_metrics"], 2627)
        self.assertEqual(totals["paragraphs"], 7923)
        self.assertEqual(totals["tables"], 2642)
        self.assertEqual(totals["sops"], 667)
        self.assertEqual(totals["callouts"], 6610)

        # 3. Default fail-closed negative rejections (no opt-in flags required!)
        c001 = load_volume_corpus_index(ROOT, "vol-001-heir-hunting")
        c035 = load_volume_corpus_index(ROOT, "vol-035-subject-to-and-wraparound-note-arbitrage")
        with self.assertRaises(ProvenanceRejectionError):
            verify_element_span_support("Unattributed operator advice without any tag.", c001)
        with self.assertRaises(ProvenanceRejectionError):
            verify_element_span_support(
                "Interplanetary mars teleporter franchise crypto yield [PBI Research Services — rR4YCKGVNmg @ 00:01:00]",
                c001,
            )
        with self.assertRaises(ProvenanceRejectionError):
            verify_element_span_support(
                "Genealogy family tree probate heirs [Unknown — ZZZZZZZZZZZ @ 00:01:00]",
                c001,
            )
        with self.assertRaises(ProvenanceRejectionError):
            verify_element_span_support(
                "Pick fee multi-line fulfillment orders [SHIPHYPE Fulfillment — CB8e30IUILU @ 00:26:00]",
                c021,
            )
        # Out-of-bounds existing citation is REJECTED, never silently clamped!
        with self.assertRaises(ProvenanceRejectionError):
            _sanitize_existing_tags(
                "Pick fee multi-line fulfillment orders [SHIPHYPE Fulfillment — CB8e30IUILU @ 00:26:00]",
                lambda: c021,
            )
        # Changed percentage on cited span fails by default!
        with self.assertRaises(ProvenanceRejectionError):
            verify_element_span_support(
                "PBI Research Services reports finding at least one relative over 42% of the time [PBI Research Services — rR4YCKGVNmg @ 00:11:55]",
                c001,
            )
        with self.assertRaises(ProvenanceRejectionError):
            verify_element_span_support(
                "PBI reports finding relatives 999888% of the time [PBI Research Services — rR4YCKGVNmg @ 00:11:55]",
                c001,
            )
        # Changed dollar figure on cited span fails by default!
        with self.assertRaises(ProvenanceRejectionError):
            verify_element_span_support(
                "Pay $975 monthly for a licensed servicer to collect escrow and notices [Sierra Davis — UimgP_cJydU @ 00:43:25]",
                c035,
            )
        # Hype guarantee absent from transcript fails by default!
        with self.assertRaises(ProvenanceRejectionError):
            verify_element_span_support(
                "Probate genealogy guarantees risk-free instant payouts [PBI Research Services — rR4YCKGVNmg @ 00:11:55]",
                c001,
            )
        # Polarity inversion (both directions) fails by default despite shared vocabulary!
        polarity_corpus = {
            "PPPPPPPPPPP": {
                "video_id": "PPPPPPPPPPP",
                "channel": "CourtClerk",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [{"start": 10.0, "duration": 8.0, "text": "File the surplus claim packet within thirty days of the auction"}],
                "windows": None,
            },
            "NNNNNNNNNNN": {
                "video_id": "NNNNNNNNNNN",
                "channel": "EthicsPanel",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [{"start": 10.0, "duration": 8.0, "text": "Do not contact represented probate heirs directly under court rules"}],
                "windows": None,
            },
        }
        with self.assertRaises(ProvenanceRejectionError):
            verify_element_span_support(
                "Do not file the surplus claim packet within thirty days of the auction [CourtClerk — PPPPPPPPPPP @ 00:00:10]",
                polarity_corpus,
            )
        with self.assertRaises(ProvenanceRejectionError):
            verify_element_span_support(
                "Contact represented probate heirs directly under court rules [EthicsPanel — NNNNNNNNNNN @ 00:00:10]",
                polarity_corpus,
            )
        # Empty transcript segments rejected
        empty_corpus = {"rR4YCKGVNmg": {"video_id": "rR4YCKGVNmg", "channel": "X", "max_sec": 0, "ceil_bound": 0, "_raw_segs": [], "windows": None}}
        with self.assertRaises(ProvenanceRejectionError):
            verify_element_span_support("Probate family tree [X — rR4YCKGVNmg @ 00:00:05]", empty_corpus)
        with self.assertRaises(ProvenanceRejectionError):
            _best_span_tag(
                "Interplanetary mars teleporter xylophone",
                [{"video_id": "rR4YCKGVNmg", "channel": "Quantum", "timestamp_seconds": 10, "text": "probate estate genealogy"}],
                lambda: empty_corpus,
                strict=True,
            )

    def test_n02_nested_record_allowlists_and_score_validation_parity(self):
        state = load_publishing_state(ROOT)
        sample_ch = deepcopy(state["volume"]["manuscript"]["chapters"][0])
        sample_ch["unexpected_internal_blob"] = "SECRET_UNAPPROVED_SCHEMA_DUMP"
        sample_ch["chapter_id"] = "Q1_INTERNAL"
        sample_ch["slug"] = "internal-slug-leak"
        sample_ch["sections"][0]["epistemic_status"] = "operating_framework"
        sample_ch["sections"][0]["unknown_section_debug"] = "SECTION_DEBUG_LEAK"
        sample_ch["sections"][0]["callout"] = {
            "kind": "OPERATOR GATE",
            "title": "Preserved Callout Title",
            "body": "Preserved callout body [PBI Research Services — rR4YCKGVNmg @ 00:11:55]",
            "epistemic_status": "internal_only",
            "unknown_nested_callout_leak": "NESTED_CALLOUT_SECRET",
        }
        sample_ch["sections"][0]["sop_steps"] = [
            {
                "title": "Preserved SOP Step Title",
                "detail": "Verify death certificate.",
                "raw_prompt_trace": "NESTED_SOP_SECRET",
            }
        ]
        sample_ch["resources"] = [
            {
                "name": "Preserved County Portal Name",
                "url": "https://example.org",
                "internal_scraper_token": "NESTED_RESOURCE_SECRET",
            }
        ]
        sample_ch["key_metrics"][0]["llm_scratchpad"] = "NESTED_METRIC_SECRET"

        projected = project_chapter_for_reader(sample_ch)
        proj_blob = json.dumps(projected)
        for forbidden in (
            "SECRET_UNAPPROVED_SCHEMA_DUMP",
            "SECTION_DEBUG_LEAK",
            "NESTED_CALLOUT_SECRET",
            "NESTED_SOP_SECRET",
            "NESTED_RESOURCE_SECRET",
            "NESTED_METRIC_SECRET",
        ):
            self.assertNotIn(forbidden, proj_blob)
        callouts_list = projected["sections"][0].get("callouts") or [projected["sections"][0]["callout"]]
        self.assertEqual(callouts_list[0]["title"], "Preserved Callout Title")
        self.assertEqual(callouts_list[0]["kind"], "OPERATOR GATE")
        self.assertIn("Preserved SOP Step Title", proj_blob)
        self.assertEqual(projected["resources"][0]["name"], "Preserved County Portal Name")

        # Studio JS uses exact same top-level & nested allowlists
        studio_src = (ROOT / "src/static/studio.html").read_text(encoding="utf-8")
        m_allow = re.search(r"const allowedChapterReaderKeys = (\[[^\]]+\]);", studio_src)
        self.assertIsNotNone(m_allow)
        self.assertEqual(json.loads(m_allow.group(1).replace("'", '"')), list(ALLOWED_CHAPTER_READER_KEYS))
        m_deny = re.search(r"const internalMetaDenyKeys = new Set\((\[[^\]]+\])\);", studio_src)
        self.assertIsNotNone(m_deny)
        self.assertEqual(set(json.loads(m_deny.group(1).replace("'", '"'))), INTERNAL_META_DENY_KEYS)
        for nk, nvals in ALLOWED_NESTED_RECORD_KEYS.items():
            self.assertIn(f"{nk}:[", studio_src)
            for v in nvals:
                self.assertIn(f"'{v}'", studio_src)

        custom_state = deepcopy(state)
        custom_state["volume"]["manuscript"]["chapters"][0] = sample_ch
        custom_state["volume"]["scorecard"] = {
            "total_score": float("nan"),
            "scores": {"revenue_potential": -5, "profit_margin_potential": 999, "team_efficiency": True, "startup_accessibility": 12, "automation_potential": float("inf")},
        }
        formatted_sc = _format_scorecard_for_export(custom_state["volume"]["scorecard"])
        self.assertEqual(formatted_sc["composite_score"], "Not assessed")
        self.assertEqual(formatted_sc["factor_breakdown"]["Revenue potential"], "Not assessed")
        self.assertEqual(formatted_sc["factor_breakdown"]["Profit margin potential"], "Not assessed")
        self.assertEqual(formatted_sc["factor_breakdown"]["Team efficiency"], "Not assessed")
        self.assertEqual(formatted_sc["factor_breakdown"]["Startup accessibility"], "12 / 15")
        self.assertEqual(formatted_sc["factor_breakdown"]["Automation potential"], "Not assessed")

        epub_bytes = render_fymc_epub_bytes(custom_state, "concept_b")
        with zipfile.ZipFile(io.BytesIO(epub_bytes)) as zf:
            ch1_xhtml = zf.read("OEBPS/chapter_01.xhtml").decode("utf-8")
            for forbidden in (
                "SECRET_UNAPPROVED_SCHEMA_DUMP",
                "SECTION_DEBUG_LEAK",
                "NESTED_CALLOUT_SECRET",
                "NESTED_SOP_SECRET",
                "NESTED_RESOURCE_SECRET",
                "NESTED_METRIC_SECRET",
            ):
                self.assertNotIn(forbidden, ch1_xhtml)
            self.assertIn("Preserved Callout Title", ch1_xhtml)
            self.assertIn("Preserved SOP Step Title", ch1_xhtml)
            self.assertIn("Preserved County Portal Name", ch1_xhtml)

        pdf_bytes = render_fymc_pdf_bytes(custom_state, "concept_b", "digital_pdf")
        self.assertNotIn(b"NESTED_CALLOUT_SECRET", pdf_bytes)
        self.assertNotIn(b"NESTED_RESOURCE_SECRET", pdf_bytes)
        self.assertNotIn(b"Solo operator: validate one lead before scaling", pdf_bytes)

    def test_n03_non_bypassable_appendix_url_validation_and_1_to_1_epub_reconciliation(self):
        # 1. Strict video ID & timestamp validation
        with self.assertRaises(ValueError):
            _canonical_youtube_url("bad!id12345", "00:01:00", strict=True)
        with self.assertRaises(ValueError):
            _canonical_youtube_url("short123", "00:01:00", strict=True)
        with self.assertRaises(ValueError):
            _canonical_youtube_url("rR4YCKGVNmg", "99:xx:00", strict=True)
        with self.assertRaises(ValueError):
            _canonical_youtube_url("rR4YCKGVNmg", "", ts_sec=-5, strict=True)
        self.assertEqual(_canonical_youtube_url("bad!id12345", "00:01:00", strict=False), "")
        self.assertEqual(_canonical_youtube_url("rR4YCKGVNmg", "99:xx:00", strict=False), "")
        self.assertEqual(
            _canonical_youtube_url("rR4YCKGVNmg", "00:11:55", strict=True),
            "https://www.youtube.com/watch?v=rR4YCKGVNmg&t=715s",
        )

        prev_origin = os.environ.get("FYMC_PUBLIC_ORIGIN")
        os.environ["FYMC_PUBLIC_ORIGIN"] = "https://playbooks.fymc.example"
        try:
            state = load_publishing_state(ROOT)
            for slug in (
                "vol-001-heir-hunting",
                "vol-010-building-an-seo-empire",
                "vol-021-automated-e-commerce",
                "vol-049-prediction-market-terminals-and-igaming-affiliates",
            ):
                vbundle = state["volumes"][slug]
                ms = vbundle["manuscript"]
                meta = vbundle["metadata"]
                pdir = _build_practitioner_directory(ms, slug, "https://playbooks.fymc.example")
                self.assertEqual(len(pdir["all_channels"]), pdir["distinct_channels"])
                self.assertEqual(len(pdir["all_deep_links"]), pdir["total_citations"])
                self.assertEqual(sum(ch["citation_count"] for ch in pdir["chapters"]), pdir["total_citations"])
                self.assertEqual(pdir["companion_url"], f"https://playbooks.fymc.example/site#volume/{slug}")
                for item in pdir["all_deep_links"]:
                    self.assertRegex(item["url"], r"^https://www\.youtube\.com/watch\?v=[A-Za-z0-9_-]{11}&t=\d+s$")

                # Non-placeholder explicit appendix AND state.sources NEVER bypass the mandatory directory
                ms_with_explicit = dict(ms, appendix="Custom editorial source note.")
                state_with_sources = dict(state, sources=["Supplemental archival register."])
                appx = _build_practitioner_appendix(meta, ms_with_explicit, state_with_sources, volume_id=slug)
                self.assertEqual(appx["interactive_companion_url"], f"https://playbooks.fymc.example/site#volume/{slug}")
                self.assertEqual(len(appx["complete_chapter_reference_register"]), 12)
                self.assertEqual(appx["supplementary_appendix"], "Custom editorial source note.")
                self.assertEqual(appx["supplementary_sources"], ["Supplemental archival register."])

                # Exact 1:1 source-to-EPUB appendix URL reconciliation across every chapter citation
                epub_b = render_fymc_epub_bytes(state, "concept_b", volume_id=slug)
                with zipfile.ZipFile(io.BytesIO(epub_b)) as zf:
                    appx_xhtml = zf.read("OEBPS/appendix.xhtml").decode("utf-8")
                expected_urls = []
                for ch in ms["chapters"]:
                    for cit in ch["source_citations"]:
                        u = _canonical_youtube_url(
                            cit["video_id"],
                            cit.get("timestamp_label") or cit.get("timestamp") or "00:00:00",
                            cit.get("url") or "",
                            cit.get("timestamp_seconds", cit.get("start")),
                            strict=True,
                        )
                        expected_urls.append(u)
                self.assertGreaterEqual(len(expected_urls), 180)
                for u in expected_urls:
                    escaped_u = u.replace("&", "&amp;")
                    self.assertTrue(u in appx_xhtml or escaped_u in appx_xhtml, f"Missing {u} in {slug} appendix.xhtml")
        finally:
            if prev_origin is None:
                os.environ.pop("FYMC_PUBLIC_ORIGIN", None)
            else:
                os.environ["FYMC_PUBLIC_ORIGIN"] = prev_origin

    def test_n04_n06_n07_n10_live_pricing_compact_jsonld_full_sample_and_economics_sync(self):
        # N-10: Persisted brand_system.json has zero stale 97.1% / $2.99 prose
        persisted_bs = (ROOT / "publishing/brand/brand_system.json").read_text(encoding="utf-8")
        self.assertNotIn("97.1%", persisted_bs)
        self.assertNotIn("$2.99", persisted_bs)
        self.assertIn("96.1%", persisted_bs)
        self.assertIn("$4.36-$4.96", persisted_bs)

        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp).resolve()
            sync_publishing_store(tmp_root)
            prev_origin = os.environ.get("FYMC_PUBLIC_ORIGIN")
            os.environ["FYMC_PUBLIC_ORIGIN"] = "https://staging.fymc.example"
            server = create_server("127.0.0.1", 0, tmp_root)
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            base = f"http://127.0.0.1:{server.server_address[1]}"
            opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
            try:
                req_rob = urllib.request.Request(base + "/robots.txt", headers={"Host": "evil.attacker.tld"})
                with opener.open(req_rob, timeout=15) as r:
                    self.assertEqual(r.status, 200)
                    rob_txt = r.read().decode("utf-8")
                self.assertIn("Sitemap: https://staging.fymc.example/sitemap.xml", rob_txt)
                self.assertNotIn("evil.attacker.tld", rob_txt)

                new_prices = {
                    "pricing_hypotheses": {
                        "digital_playbook": {"range_label": "$31 ($19-$39 Band)", "test_price_usd": 31},
                        "print_paperback": {"range_label": "$36 ($29-$39 Band)", "test_price_usd": 36},
                        "operator_bundle": {"range_label": "$84 ($49-$99 Band)", "test_price_usd": 84},
                        "founder_collection": {"range_label": "$259 (5-Vol)", "test_price_usd": 259},
                        "club_membership": {"range_label": "$310/yr Annual", "test_price_usd": 310},
                        "club_membership_monthly": {"range_label": "$42/mo Monthly", "test_price_usd": 42},
                    }
                }
                req_set = urllib.request.Request(
                    base + "/api/fymc/settings",
                    data=json.dumps(new_prices).encode("utf-8"),
                    headers={"Content-Type": "application/json"},
                    method="POST",
                )
                with opener.open(req_set, timeout=15) as r:
                    res_set = json.loads(r.read().decode("utf-8"))
                self.assertFalse(res_set["gates"]["public_deploy_approved"])
                self.assertFalse(res_set["gates"]["paid_sales_approved"])

                with opener.open(base + "/site", timeout=15) as r:
                    site_html = r.read().decode("utf-8")
                self.assertIn('<link rel="canonical" href="https://staging.fymc.example/site">', site_html)

                # Both JSON-LD script blocks are < 8,192 chars (within capture-audit-surfaces.mjs slice) & valid Schema.org
                ld_blocks = re.findall(r'<script[^>]*type="application/ld\+json">(.*?)</script>', site_html, re.DOTALL)
                self.assertEqual(len(ld_blocks), 2)
                for raw_blk in ld_blocks:
                    self.assertLess(len(raw_blk), 8192)
                ld_primary = json.loads(ld_blocks[0])
                ld_cont = json.loads(ld_blocks[1])
                self.assertEqual(ld_primary["@id"], "https://staging.fymc.example/site#bookseries")
                self.assertEqual(ld_cont["@id"], "https://staging.fymc.example/site#bookseries")
                self.assertEqual(ld_primary["numberOfItems"], 55)
                self.assertEqual(len(ld_primary["hasPart"]) + len(ld_cont["hasPart"]), 55)
                offer_by_sku = {o["sku"]: o for o in ld_primary["hasOfferCatalog"]["itemListElement"]}
                self.assertEqual(offer_by_sku["digital_playbook"]["price"], "31.00")
                self.assertEqual(offer_by_sku["fymc_founder_5vol"]["price"], "259.00")
                inc_objs = offer_by_sku["fymc_founder_5vol"]["includesObject"]
                self.assertEqual(len(inc_objs), 5)
                self.assertTrue(all(o["@type"] == "TypeAndQuantityNode" and o["typeOfGood"]["@type"] == "Book" for o in inc_objs))

                for sample_slug in ("vol-001-heir-hunting", "vol-010-building-an-seo-empire", "vol-049-prediction-market-terminals-and-igaming-affiliates"):
                    with opener.open(f"{base}/api/fymc/sample-chapter?volume={sample_slug}", timeout=15) as r:
                        sample_payload = json.loads(r.read().decode("utf-8"))
                    disk_ms = json.loads((tmp_root / "publishing/volumes" / sample_slug / "manuscript.json").read_text(encoding="utf-8"))
                    disk_ch1 = disk_ms["chapters"][0]
                    self.assertEqual(len(sample_payload["chapter"]["sections"]), len(disk_ch1["sections"]))
                    self.assertEqual(len(sample_payload["chapter"]["source_citations"]), len(disk_ch1["source_citations"]))
                    self.assertEqual(len(sample_payload["chapter"]["action_checklist"]), len(disk_ch1["action_checklist"]))
                    self.assertEqual(len(sample_payload["matrix_49"]), 55)
                    self.assertTrue(all(row.get("scores") and row.get("team_size") and row.get("base_owner_net_profit_usd") for row in sample_payload["matrix_49"]))
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=10)
                if prev_origin is None:
                    os.environ.pop("FYMC_PUBLIC_ORIGIN", None)
                else:
                    os.environ["FYMC_PUBLIC_ORIGIN"] = prev_origin

    def test_n05_n08_n09_fail_closed_master_artifact_verification(self):
        site_src = (ROOT / "src/static/site.html").read_text(encoding="utf-8")
        studio_src = (ROOT / "src/static/studio.html").read_text(encoding="utf-8")
        self.assertNotIn("visibility:hidden", site_src)
        self.assertIn(".skip:focus", site_src)
        self.assertIn("summary{cursor:pointer;min-height:44px", studio_src)
        self.assertNotIn("30-Day Launch Execution", studio_src)

        pub = load_publishing_state(ROOT)
        for slug in get_published_volume_ids():
            alts = pub["volumes"][slug]["manuscript"].get("positioning_alternatives")
            self.assertTrue(isinstance(alts, list) and len(alts) >= 3, f"Missing positioning_alternatives on {slug}")
            spec = get_volume_spec(slug)
            self.assertTrue(_verify_volume_master_artifacts(ROOT, slug, pub["volumes"][slug], spec), f"Master verify failed on {slug}")

        # N-09 negative cases: root_dir=None, missing metadata identity, missing preview dir,
        # mismatched manifest volume_id, missing exported file, and tampered artifact bytes
        spec1 = get_volume_spec("vol-001-heir-hunting")
        valid_bundle = pub["volumes"]["vol-001-heir-hunting"]
        self.assertFalse(_verify_volume_master_artifacts(None, "vol-001-heir-hunting", valid_bundle, spec1))

        missing_id_bundle = deepcopy(valid_bundle)
        missing_id_bundle["metadata"].pop("volume_id", None)
        missing_id_bundle["metadata"].pop("volume_slug", None)
        self.assertFalse(_verify_volume_master_artifacts(ROOT, "vol-001-heir-hunting", missing_id_bundle, spec1))

        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp).resolve()
            sync_publishing_store(tmp_root)
            tmp_pub = load_publishing_state(tmp_root)
            # Without Concept B preview export directory, _verify_volume_master_artifacts MUST fail closed!
            self.assertFalse(_verify_volume_master_artifacts(tmp_root, "vol-001-heir-hunting", tmp_pub["volumes"]["vol-001-heir-hunting"], spec1))
            vols_no_exports = _five_volume_collection(tmp_pub, tmp_root)
            self.assertTrue(all(v["status"] == "staged_preview" for v in vols_no_exports))

            # Export Concept B for Vol 001 -> now Vol 001 passes while Vol 002 remains staged_preview
            export_concept_package(tmp_root, tmp_pub, "concept_b", volume_id="vol-001-heir-hunting")
            self.assertTrue(_verify_volume_master_artifacts(tmp_root, "vol-001-heir-hunting", tmp_pub["volumes"]["vol-001-heir-hunting"], spec1))

            # Tamper 1 byte of digital_pdf.pdf -> SHA-256 mismatch MUST reject approved_master!
            pdf_path = tmp_root / "publishing/previews/concept_b/digital_pdf.pdf"
            orig_bytes = pdf_path.read_bytes()
            pdf_path.write_bytes(orig_bytes[:-1] + (b"X" if orig_bytes[-1:] != b"X" else b"Y"))
            self.assertFalse(_verify_volume_master_artifacts(tmp_root, "vol-001-heir-hunting", tmp_pub["volumes"]["vol-001-heir-hunting"], spec1))
            pdf_path.write_bytes(orig_bytes)
            self.assertTrue(_verify_volume_master_artifacts(tmp_root, "vol-001-heir-hunting", tmp_pub["volumes"]["vol-001-heir-hunting"], spec1))

            # Mismatched manifest volume_id -> rejected!
            man_path = tmp_root / "publishing/previews/concept_b/manifest.json"
            pman = json.loads(man_path.read_text(encoding="utf-8"))
            pman["volume_id"] = "vol-002-surplus-funds-recovery"
            man_path.write_text(json.dumps(pman), encoding="utf-8")
            self.assertFalse(_verify_volume_master_artifacts(tmp_root, "vol-001-heir-hunting", tmp_pub["volumes"]["vol-001-heir-hunting"], spec1))

            # Missing book.epub -> rejected!
            pman["volume_id"] = "vol-001-heir-hunting"
            man_path.write_text(json.dumps(pman), encoding="utf-8")
            (tmp_root / "publishing/previews/concept_b/book.epub").unlink()
            self.assertFalse(_verify_volume_master_artifacts(tmp_root, "vol-001-heir-hunting", tmp_pub["volumes"]["vol-001-heir-hunting"], spec1))
            shutil.rmtree(tmp_root / "publishing/previews")
            self.assertFalse(_verify_volume_master_artifacts(tmp_root, "vol-001-heir-hunting", tmp_pub["volumes"]["vol-001-heir-hunting"], spec1))

    def test_astra_final_audit_operator_plays_window_and_jsonld_escape_safety(self):
        from src.fymc.http_routes import handle_fymc_http
        from types import SimpleNamespace

        ms = {
            "chapters": [
                {
                    "chapter_number": 1,
                    "executive_summary": "Probate genealogy family tree research.",
                    "source_citations": [
                        {"video_id": "rR4YCKGVNmg", "channel": "PBI Research Services", "timestamp_seconds": 715, "text": "probate genealogy family tree relatives"}
                    ],
                    "sections": [],
                }
            ],
            "operator_plays": [
                {
                    "id": "probate_docket_inheritance_arbitrage",
                    "track_id": "track_1",
                    "name": "Probate Docket Arbitrage",
                    "mechanism": "Monitor county probate dockets for missing genealogy relatives.",
                    "workflow": ["Pull docket", "Trace family tree"],
                    "metrics": {"win_rate": "95%"},
                    "inputs": ["County index"],
                },
                "non_dict_sentinel_entry",
            ],
        }
        enforce_volume_provenance(ROOT, "vol-001-heir-hunting", ms, {"diagrams": []})
        enforce_volume_provenance(ROOT, "vol-001-heir-hunting", ms, {"diagrams": []}, verify_existing=True)
        play0 = ms["operator_plays"][0]
        self.assertEqual(play0["mechanism"], "Monitor county probate dockets for missing genealogy relatives.")
        self.assertEqual(play0["workflow"], ["Pull docket", "Trace family tree"])
        self.assertEqual(play0["metrics"], {"win_rate": "95%"})
        self.assertEqual(play0["inputs"], ["County index"])
        self.assertIn("rR4YCKGVNmg", play0["practitioner_reference"])
        self.assertEqual(ms["operator_plays"][1], "non_dict_sentinel_entry")

        synth_corpus = {
            "AAAAAAAAAAA": {
                "video_id": "AAAAAAAAAAA",
                "channel": "WindowTest",
                "max_sec": 900.0,
                "ceil_bound": 905,
                "_raw_segs": [
                    {"start": 10.0, "duration": 10.0, "text": "alpha beta gamma probate docket inheritance"},
                    {"start": 800.0, "duration": 10.0, "text": "completely different shipping pallet freight"},
                ],
                "windows": None,
            },
            "BBBBBBBBBBB": {
                "video_id": "BBBBBBBBBBB",
                "channel": "Demo",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [
                    {"start": 10.0, "duration": 10.0, "text": "Revenue is twenty dollars per sale on recurring orders"},
                ],
                "windows": None,
            },
        }
        res_ok = verify_element_span_support(
            "Probate docket inheritance [WindowTest — AAAAAAAAAAA @ 00:00:10]",
            synth_corpus,
            window_margin_sec=60.0,
        )
        self.assertTrue(res_ok["passed"])
        with self.assertRaises(ProvenanceRejectionError):
            verify_element_span_support(
                "Probate docket inheritance [WindowTest — AAAAAAAAAAA @ 00:13:20]",
                synth_corpus,
                window_margin_sec=60.0,
            )

        # Spoken currency ("twenty dollars") normalizes to $20 and rejects unsupported $999999 claims (single or multi-amount)
        res_spoken_ok = verify_element_span_support(
            "Revenue is $20 per sale [Demo — BBBBBBBBBBB @ 00:00:10]",
            synth_corpus,
        )
        self.assertTrue(res_spoken_ok["passed"])
        with self.assertRaises(ProvenanceRejectionError):
            verify_element_span_support(
                "Revenue is $999999 per sale [Demo — BBBBBBBBBBB @ 00:00:10]",
                synth_corpus,
            )
        with self.assertRaises(ProvenanceRejectionError):
            verify_element_span_support(
                "Revenue is $20 setup and $999999 per sale [Demo — BBBBBBBBBBB @ 00:00:10]",
                synth_corpus,
            )
        with self.assertRaises(ProvenanceRejectionError):
            verify_element_span_support(
                "Probate docket inheritance pays $500 per file [WindowTest — AAAAAAAAAAA @ 00:00:10]",
                synth_corpus,
            )

        # Production volume verifier (with chapter_vids populated!) ALSO rejects multi-amount unsupported dollars & percentages
        with tempfile.TemporaryDirectory() as synth_tmp:
            synth_root = Path(synth_tmp).resolve()
            cdir = synth_root / "data" / "custom"
            cdir.mkdir(parents=True, exist_ok=True)
            (cdir / "vol001_synth.json").write_text(
                json.dumps([
                    {
                        "video_id": "AAAAAAAAAAA",
                        "channel": "Demo",
                        "duration_seconds": 120,
                        "transcript": [
                            {"start": 10.0, "duration": 10.0, "text": "Revenue is twenty dollars per sale at 15 percent margin"}
                        ],
                    }
                ]),
                encoding="utf-8",
            )
            valid_synth_ms = {
                "chapters": [
                    {
                        "chapter_number": 1,
                        "executive_summary": "Revenue is $20 per sale at 15% margin [Demo — AAAAAAAAAAA @ 00:00:10]",
                        "key_metrics": [],
                        "action_checklist": [],
                        "sections": [],
                        "source_citations": [{"video_id": "AAAAAAAAAAA", "channel": "Demo", "timestamp_seconds": 10}],
                    }
                ]
            }
            self.assertTrue(
                verify_volume_span_correspondence(synth_root, "vol-001-heir-hunting", valid_synth_ms, [])["passed"]
            )
            for inflated_claim in (
                "Revenue is $20,000 per sale [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Revenue is $2,000 per sale [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Revenue is $20,000,000 per sale [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Revenue is $20.99 per sale [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Revenue is $20 setup and $20,000 per sale [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Revenue is $20 setup and $999999 per sale [Demo — AAAAAAAAAAA @ 00:00:10]",
            ):
                bad_mag_ms = deepcopy(valid_synth_ms)
                bad_mag_ms["chapters"][0]["executive_summary"] = inflated_claim
                with self.assertRaises(ProvenanceRejectionError, msg=inflated_claim):
                    verify_volume_span_correspondence(synth_root, "vol-001-heir-hunting", bad_mag_ms, [])

            # Even when a $5,000 anchor exists in the same span, explicit "twenty dollars" ($20) NEVER scales to $20,000
            (cdir / "vol001_synth.json").write_text(
                json.dumps([
                    {
                        "video_id": "AAAAAAAAAAA",
                        "channel": "Demo",
                        "duration_seconds": 120,
                        "transcript": [
                            {"start": 10.0, "duration": 10.0, "text": "Revenue is five thousand dollars retainer and twenty dollars per sale at 15 percent margin"}
                        ],
                    }
                ]),
                encoding="utf-8",
            )
            from src.fymc.provenance_normalizer import _CORPUS_CACHE, _VERIFICATION_DIGEST_CACHE
            _CORPUS_CACHE.clear()
            _VERIFICATION_DIGEST_CACHE.clear()
            bad_anchor_ms = deepcopy(valid_synth_ms)
            bad_anchor_ms["chapters"][0]["executive_summary"] = (
                "Revenue is $5,000 retainer and $20,000 per sale [Demo — AAAAAAAAAAA @ 00:00:10]"
            )
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(synth_root, "vol-001-heir-hunting", bad_anchor_ms, [])

            # Decimal-stripped monetary mismatch ($2.09 vs "two hundred nine dollars" = $209) MUST fail closed
            (cdir / "vol001_synth.json").write_text(
                json.dumps([
                    {
                        "video_id": "AAAAAAAAAAA",
                        "channel": "Demo",
                        "duration_seconds": 120,
                        "transcript": [
                            {"start": 10.0, "duration": 10.0, "text": "Revenue is two hundred nine dollars per sale at 15 percent margin"}
                        ],
                    }
                ]),
                encoding="utf-8",
            )
            _CORPUS_CACHE.clear()
            _VERIFICATION_DIGEST_CACHE.clear()
            bad_decimal_ms = deepcopy(valid_synth_ms)
            bad_decimal_ms["chapters"][0]["executive_summary"] = (
                "Revenue is $2.09 per sale [Demo — AAAAAAAAAAA @ 00:00:10]"
            )
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(synth_root, "vol-001-heir-hunting", bad_decimal_ms, [])
            bad_multi_pct_ms = deepcopy(valid_synth_ms)
            bad_multi_pct_ms["chapters"][0]["executive_summary"] = (
                "Revenue margin is 15% base and 88% bonus [Demo — AAAAAAAAAAA @ 00:00:10]"
            )
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(synth_root, "vol-001-heir-hunting", bad_multi_pct_ms, [])

            # Automatic cache invalidation when corpus JSON changes on disk (ZERO manual .clear() calls!)
            (cdir / "vol001_synth.json").write_text(
                json.dumps([
                    {
                        "video_id": "AAAAAAAAAAA",
                        "channel": "Demo",
                        "duration_seconds": 120,
                        "transcript": [
                            {"start": 10.0, "duration": 10.0, "text": "Revenue is two dollars and nine cents per mile on recurring orders at 15 percent margin"}
                        ],
                    }
                ]),
                encoding="utf-8",
            )
            # Old $20 claim from prior fixture MUST now fail automatically without clearing _CORPUS_CACHE or _VERIFICATION_DIGEST_CACHE!
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(synth_root, "vol-001-heir-hunting", valid_synth_ms, [])
            valid_mile_ms = deepcopy(valid_synth_ms)
            valid_mile_ms["chapters"][0]["executive_summary"] = (
                "Revenue is $2.09 per mile on recurring orders [Demo — AAAAAAAAAAA @ 00:00:10]"
            )
            self.assertTrue(
                verify_volume_span_correspondence(synth_root, "vol-001-heir-hunting", valid_mile_ms, [])["passed"]
            )
            for bad_mile_claim in (
                "Revenue is $209 per mile on recurring orders [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Revenue is $209 per square foot on recurring orders [Demo — AAAAAAAAAAA @ 00:00:10]",
            ):
                bad_mile_ms = deepcopy(valid_mile_ms)
                bad_mile_ms["chapters"][0]["executive_summary"] = bad_mile_claim
                with self.assertRaises(ProvenanceRejectionError, msg=bad_mile_claim):
                    verify_volume_span_correspondence(synth_root, "vol-001-heir-hunting", bad_mile_ms, [])

            # Diagrams NEVER bypass monetary or percentage verification (both structured dicts and JSON-serialized strings)
            (cdir / "vol001_synth.json").write_text(
                json.dumps([
                    {
                        "video_id": "AAAAAAAAAAA",
                        "channel": "Demo",
                        "duration_seconds": 120,
                        "transcript": [
                            {"start": 10.0, "duration": 10.0, "text": "Revenue is twenty dollars per sale at 15 percent margin"}
                        ],
                    }
                ]),
                encoding="utf-8",
            )
            valid_diag = {
                "diagram_id": "diag-01",
                "chapter_number": 1,
                "title": "Sale Margin Waterfall",
                "caption": "Revenue is $20 per sale at 15% margin.",
                "note": "Practitioner source: [Demo — AAAAAAAAAAA @ 00:00:10]",
            }
            self.assertTrue(
                verify_volume_span_correspondence(
                    synth_root, "vol-001-heir-hunting", valid_synth_ms, {"diagrams": [valid_diag]}
                )["passed"]
            )
            bad_dollar_diag = dict(valid_diag, caption="Revenue is $999999 per sale at 15% margin.")
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(
                    synth_root, "vol-001-heir-hunting", valid_synth_ms, {"diagrams": [bad_dollar_diag]}
                )
            bad_pct_diag = dict(valid_diag, caption="Revenue is $20 per sale at 88% margin.")
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(
                    synth_root, "vol-001-heir-hunting", valid_synth_ms, {"diagrams": [bad_pct_diag]}
                )
            synth_ci = load_volume_corpus_index(synth_root, "vol-001-heir-hunting")
            with self.assertRaises(ProvenanceRejectionError):
                verify_element_span_support(json.dumps(bad_dollar_diag), synth_ci)
            with self.assertRaises(ProvenanceRejectionError):
                verify_element_span_support(json.dumps(bad_pct_diag), synth_ci)

            # Dollar vs percentage unit swap AND ungrounded claim-side arithmetic ($3 setup fee / $17 net / $23 total) MUST fail closed
            for unit_swap_claim in (
                "Revenue is $15 per sale at 20% margin [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Revenue is $15 per sale at 15% margin [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Revenue is $20 per sale at 20% margin [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Revenue is $20 per sale and $300 setup at 15% margin [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Net profit after fee is $20 per sale and $300 net at 15% margin [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Revenue is $20 per sale and $3 setup fee at 15% margin [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Revenue is $20 per sale and $3 fee at 15% margin [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Revenue is $20 per sale and $17 net at 15% margin [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Revenue is $20 per sale and $23 total at 15% margin [Demo — AAAAAAAAAAA @ 00:00:10]",
            ):
                bad_unit_ms = deepcopy(valid_synth_ms)
                bad_unit_ms["chapters"][0]["executive_summary"] = unit_swap_claim
                with self.assertRaises(ProvenanceRejectionError, msg=unit_swap_claim):
                    verify_volume_span_correspondence(synth_root, "vol-001-heir-hunting", bad_unit_ms, [])

            # Source-side "fee" MUST NOT authorize ungrounded rate operations ($1.50 half-factor, $17 net relabeled as fee, $23 gross-up)
            (cdir / "vol001_synth.json").write_text(
                json.dumps([
                    {
                        "video_id": "AAAAAAAAAAA",
                        "channel": "Demo",
                        "duration_seconds": 120,
                        "transcript": [
                            {"start": 10.0, "duration": 10.0, "text": "Revenue is twenty dollars per sale with a 15 percent fee"}
                        ],
                    }
                ]),
                encoding="utf-8",
            )
            for bad_fee_op_claim in (
                "Revenue is $20 per sale with a $1.50 fee at 15% [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Revenue is $20 per sale with a $17 fee at 15% [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Revenue is $20 per sale with a $23 fee at 15% [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Revenue is $20 per sale with a $133.33 fee at 15% [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Net revenue after fee is $20 per sale and $17 net at 15% [Demo — AAAAAAAAAAA @ 00:00:10]",
            ):
                bad_fee_ms = deepcopy(valid_synth_ms)
                bad_fee_ms["chapters"][0]["executive_summary"] = bad_fee_op_claim
                with self.assertRaises(ProvenanceRejectionError, msg=bad_fee_op_claim):
                    verify_volume_span_correspondence(synth_root, "vol-001-heir-hunting", bad_fee_ms, [])

            # Decimal cents ($20.15) MUST NEVER expose '.15' as a bare unitless '15' matching '$15' or '15%'
            (cdir / "vol001_synth.json").write_text(
                json.dumps([
                    {
                        "video_id": "AAAAAAAAAAA",
                        "channel": "Demo",
                        "duration_seconds": 120,
                        "transcript": [
                            {"start": 10.0, "duration": 10.0, "text": "Revenue is twenty dollars and fifteen cents per sale"}
                        ],
                    }
                ]),
                encoding="utf-8",
            )
            for bad_cents_claim in (
                "Revenue is $15 per sale [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Revenue is 15% per sale [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Revenue is $20 per sale [Demo — AAAAAAAAAAA @ 00:00:10]",
            ):
                bad_cents_ms = deepcopy(valid_synth_ms)
                bad_cents_ms["chapters"][0]["executive_summary"] = bad_cents_claim
                with self.assertRaises(ProvenanceRejectionError, msg=bad_cents_claim):
                    verify_volume_span_correspondence(synth_root, "vol-001-heir-hunting", bad_cents_ms, [])

            # Numeric support MUST stay strictly inside the explicitly cited timestamp window
            (cdir / "vol001_synth.json").write_text(
                json.dumps([
                    {
                        "video_id": "AAAAAAAAAAA",
                        "channel": "Demo",
                        "duration_seconds": 900,
                        "transcript": [
                            {"start": 10.0, "duration": 10.0, "text": "Revenue is twenty dollars per sale at 15 percent margin"},
                            {"start": 800.0, "duration": 10.0, "text": "Annual warehouse overhead is $999999 at 88 percent utilization"},
                        ],
                    }
                ]),
                encoding="utf-8",
            )
            for distant_claim in (
                "Revenue is $999999 per sale [Demo — AAAAAAAAAAA @ 00:00:10]",
                "Revenue is $20 per sale at 88% margin [Demo — AAAAAAAAAAA @ 00:00:10]",
            ):
                bad_win_ms = deepcopy(valid_synth_ms)
                bad_win_ms["chapters"][0]["executive_summary"] = distant_claim
                with self.assertRaises(ProvenanceRejectionError, msg=distant_claim):
                    verify_volume_span_correspondence(synth_root, "vol-001-heir-hunting", bad_win_ms, [])

        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp).resolve()
            sync_publishing_store(tmp_root)

            # Content digest + verifier_revision + corpus_sha256 stored in metadata.json; stale revision forces re-verification!
            v1_dir = tmp_root / "publishing/volumes/vol-001-heir-hunting"
            meta_before = json.loads((v1_dir / "metadata.json").read_text(encoding="utf-8"))
            self.assertTrue(meta_before["provenance_verification"]["passed"])
            self.assertEqual(len(meta_before["provenance_verification"]["content_sha256"]), 64)
            self.assertEqual(len(meta_before["provenance_verification"]["corpus_sha256"]), 64)
            self.assertTrue(meta_before["provenance_verification"].get("verifier_revision"))

            stale_meta = deepcopy(meta_before)
            stale_meta["provenance_verification"]["verifier_revision"] = "stale00000000000"
            (v1_dir / "metadata.json").write_text(json.dumps(stale_meta), encoding="utf-8")
            sync_publishing_store(tmp_root, only_volumes=["vol-001-heir-hunting"])
            meta_refreshed = json.loads((v1_dir / "metadata.json").read_text(encoding="utf-8"))
            self.assertEqual(
                meta_refreshed["provenance_verification"]["verifier_revision"],
                meta_before["provenance_verification"]["verifier_revision"],
            )

            # Builder change -> ordinary sync -> fresh process -> forced rebuild MUST preserve original generation sha and apply new builders!
            from unittest.mock import patch
            from src.fymc import brand_and_catalog as bc_mod
            from src.fymc import provenance_normalizer as pn_mod
            orig_b_sha = meta_refreshed["provenance_verification"]["builder_source_sha256"]
            orig_v1_diags, orig_v1_wb, orig_v1_ms = bc_mod._fresh_volume_builders("vol-001-heir-hunting", [], bypass_snapshot=True)
            updated_v1_ms = deepcopy(orig_v1_ms)
            updated_es_builder = (
                "PBI Research Services reports finding at least one relative over 95% of the time in probate genealogy [PBI Research Services — rR4YCKGVNmg @ 00:11:55]"
            )
            updated_v1_ms["chapters"][0]["executive_summary"] = updated_es_builder

            def _updated_v1_ms_builder(abridged_videos=None, **kw):
                return deepcopy(updated_v1_ms)

            real_orig_loader = bc_mod._ORIG_LOAD_VOLUME_BUILDERS

            def _mock_builders(slug):
                db, _, wbb = real_orig_loader(slug)
                return (db, _updated_v1_ms_builder, wbb)

            with patch.object(bc_mod, "_SNAPSHOT_STORE_ROOT", tmp_root), patch.object(
                bc_mod, "_compute_volume_builder_sha256", return_value="newbuildersha000000000001"
            ), patch.object(bc_mod, "load_volume_builders", side_effect=_mock_builders), patch.object(
                bc_mod, "_ORIG_LOAD_VOLUME_BUILDERS", _mock_builders
            ):
                # 1. Ordinary sync preserves existing manuscript AND does NOT stamp new builder_source_sha256 onto old content
                sync_publishing_store(tmp_root, force=False, only_volumes=["vol-001-heir-hunting"])
                meta_after_ord = json.loads((v1_dir / "metadata.json").read_text(encoding="utf-8"))
                ms_after_ord = json.loads((v1_dir / "manuscript.json").read_text(encoding="utf-8"))
                self.assertNotEqual(ms_after_ord["chapters"][0]["executive_summary"], updated_es_builder)
                self.assertEqual(meta_after_ord["provenance_verification"]["builder_source_sha256"], orig_b_sha)

                # 2. Simulate fresh process (clear all in-memory caches) -> forced rebuild MUST execute updated builders and stamp new sha
                bc_mod._VOLUME_BUILDERS_CACHE.clear()
                bc_mod._VOLUME_BUILDERS_SNAPSHOT_KEYS.clear()
                pn_mod._VERIFICATION_DIGEST_CACHE.clear()
                sync_publishing_store(tmp_root, force=True, only_volumes=["vol-001-heir-hunting"])
                meta_after_force = json.loads((v1_dir / "metadata.json").read_text(encoding="utf-8"))
                ms_after_force = json.loads((v1_dir / "manuscript.json").read_text(encoding="utf-8"))
                self.assertEqual(ms_after_force["chapters"][0]["executive_summary"], updated_es_builder)
                self.assertEqual(
                    meta_after_force["provenance_verification"]["builder_source_sha256"],
                    "newbuildersha000000000001",
                )
            # Restore baseline vol-001 in tmp_root
            sync_publishing_store(tmp_root, force=True, only_volumes=["vol-001-heir-hunting"])

            ms_edit = json.loads((v1_dir / "manuscript.json").read_text(encoding="utf-8"))
            orig_es = ms_edit["chapters"][0]["executive_summary"]
            ms_edit["chapters"][0]["executive_summary"] = (
                "PBI Research Services guarantees $999999 per file [PBI Research Services — rR4YCKGVNmg @ 00:11:55]"
            )
            (v1_dir / "manuscript.json").write_text(json.dumps(ms_edit), encoding="utf-8")
            with self.assertRaises(ProvenanceRejectionError):
                sync_publishing_store(tmp_root)

            # Multi-amount edit ($15,500 supported + $999999 unsupported) also fails closed during sync_publishing_store!
            ms_edit["chapters"][0]["executive_summary"] = (
                "PBI Research Services reports $15,500 setup and $999999 per file [PBI Research Services — rR4YCKGVNmg @ 00:11:55]"
            )
            (v1_dir / "manuscript.json").write_text(json.dumps(ms_edit), encoding="utf-8")
            with self.assertRaises(ProvenanceRejectionError):
                sync_publishing_store(tmp_root)

            # Editing a section paragraph on disk with an unsupported monetary claim ALSO fails closed during sync_publishing_store!
            ms_edit["chapters"][0]["executive_summary"] = orig_es
            orig_p0 = ms_edit["chapters"][0]["sections"][0]["paragraphs"][0]
            ms_edit["chapters"][0]["sections"][0]["paragraphs"][0] = (
                "PBI Research Services reports $999999 per relative [PBI Research Services — rR4YCKGVNmg @ 00:11:55]"
            )
            (v1_dir / "manuscript.json").write_text(json.dumps(ms_edit), encoding="utf-8")
            with self.assertRaises(ProvenanceRejectionError):
                sync_publishing_store(tmp_root)
            ms_edit["chapters"][0]["sections"][0]["paragraphs"][0] = orig_p0

            # Restoring a valid corpus-grounded executive_summary updates content_sha256 cleanly
            ms_edit["chapters"][0]["executive_summary"] = (
                "PBI Research Services reports finding at least one relative over 95% of the time [PBI Research Services — rR4YCKGVNmg @ 00:11:55]"
            )
            (v1_dir / "manuscript.json").write_text(json.dumps(ms_edit), encoding="utf-8")
            sync_publishing_store(tmp_root)
            meta_reverified = json.loads((v1_dir / "metadata.json").read_text(encoding="utf-8"))
            self.assertTrue(meta_reverified["provenance_verification"]["passed"])
            self.assertNotEqual(
                meta_reverified["provenance_verification"]["content_sha256"],
                meta_before["provenance_verification"]["content_sha256"],
            )

            # Partial chapter edit with ungrounded text marks provenance_verification.passed = False (never stale True!)
            from src.fymc.brand_and_catalog import update_chapter_content
            update_chapter_content(tmp_root, 1, {"executive_summary": "Untagged draft note without citation."})
            meta_draft = json.loads((v1_dir / "metadata.json").read_text(encoding="utf-8"))
            self.assertFalse(meta_draft["provenance_verification"]["passed"])
            update_chapter_content(tmp_root, 1, {"executive_summary": orig_es})
            meta_restored = json.loads((v1_dir / "metadata.json").read_text(encoding="utf-8"))
            self.assertTrue(meta_restored["provenance_verification"]["passed"])
            bs_path = tmp_root / "publishing/brand/brand_system.json"
            bs = json.loads(bs_path.read_text(encoding="utf-8"))
            bs["pricing_hypotheses"]["digital_playbook"]["label"] = "Digital Line 1\nLine 2 \\ Backslash"
            bs_path.write_text(json.dumps(bs), encoding="utf-8")

            captured = {}
            class DummyHandler:
                server = SimpleNamespace(server_address=("127.0.0.1", 18999))
                def _raw(self, status, data, ctype, headers=None):
                    captured["status"] = status
                    captured["body"] = data.decode("utf-8")
                    return status
            st = SimpleNamespace(lock=threading.RLock(), data_dir=tmp_root, fymc_root_dir=tmp_root, abridged_list=[], raw_videos=[])
            handle_fymc_http(DummyHandler(), st, "GET", "/site", {}, None)
            self.assertEqual(captured["status"], 200)
            m = re.search(r'<script id="fymc-jsonld" type="application/ld\+json">(.*?)</script>', captured["body"], re.DOTALL)
            self.assertIsNotNone(m)
            parsed_ld = json.loads(m.group(1))
            self.assertEqual(parsed_ld["hasOfferCatalog"]["itemListElement"][0]["name"], "Digital Line 1\nLine 2 \\ Backslash")

    def test_stage8_pass3_seat_a_counterexamples_and_freshness_contracts(self):
        """Verify every counterexample from stage8-astra-5a-locked.md (N-01, N-02, N-03, N-09)."""
        from collections import Counter
        import io
        import xml.etree.ElementTree as ET
        import zipfile
        from src.fymc.brand_and_catalog import load_publishing_state, sync_publishing_store
        from src.fymc.exporters import (
            _build_practitioner_appendix,
            export_concept_package,
            project_chapter_for_reader,
            render_fymc_epub_bytes,
        )
        from src.fymc.http_routes import (
            _MASTER_VERIFY_CACHE,
            _build_practitioner_directory,
            _verify_volume_master_artifacts,
        )
        from src.fymc.provenance_normalizer import (
            ProvenanceRejectionError,
            compute_provenance_content_digest,
            verify_volume_span_correspondence,
        )
        from src.fymc.volume_registry import get_volume_spec

        # 1. N-01: Seat A's exact synthetic transcript counterexamples (deadlines, role swaps, unit swaps, lexical floor, pull_quote digest)
        with tempfile.TemporaryDirectory() as synth_tmp:
            synth_root = Path(synth_tmp).resolve()
            cdir = synth_root / "data" / "custom"
            cdir.mkdir(parents=True, exist_ok=True)
            (synth_root / "data" / "transcripts").mkdir(parents=True, exist_ok=True)
            corpus_doc = {
                "videos": [
                    {
                        "video_id": "BBBBBBBBBBB",
                        "channel": "OperatorLab",
                        "duration_seconds": 120.0,
                        "segments": [
                            {
                                "start": 10.0,
                                "duration": 15.0,
                                "text": "File and complete the claim intake packet within thirty days, with revenue of $20 per sale and costs of $5 per sale.",
                            }
                        ],
                    }
                ]
            }
            (cdir / "vol001_synth_pass3.json").write_text(json.dumps(corpus_doc), encoding="utf-8")

            valid_ms = {
                "chapters": [
                    {
                        "chapter_number": 1,
                        "executive_summary": "File the claim intake packet within 30 days with revenue of $20 per sale and costs of $5 per sale. [OperatorLab — BBBBBBBBBBB @ 00:00:10]",
                        "pull_quote": "\"Complete the claim intake packet within thirty days.\" — OperatorLab (BBBBBBBBBBB @ 00:00:10)",
                        "key_metrics": [],
                        "action_checklist": [],
                        "sections": [],
                        "source_citations": [{"channel": "OperatorLab", "video_id": "BBBBBBBBBBB", "timestamp_seconds": 10}],
                    }
                ]
            }
            ok_res = verify_volume_span_correspondence(synth_root, "vol-001-heir-hunting", valid_ms, [], include_records=True)
            self.assertTrue(ok_res["passed"])
            self.assertEqual(ok_res["verified_counts"]["pull_quotes"], 1)
            self.assertEqual(len(ok_res["claim_records"]), 2)

            # Changing pull_quote MUST change compute_provenance_content_digest
            changed_pq_ms = deepcopy(valid_ms)
            changed_pq_ms["chapters"][0]["pull_quote"] = "\"Revenue of $20 per sale.\" — OperatorLab (BBBBBBBBBBB @ 00:00:10)"
            self.assertNotEqual(
                compute_provenance_content_digest(valid_ms, []),
                compute_provenance_content_digest(changed_pq_ms, []),
            )

            for bad_claim in (
                # Seat A Counterexample 1a & 1b: deadline changed from thirty days -> ninety days (both prepositional and declarative noun-phrase deadlines)
                "File the claim packet within ninety days. [OperatorLab — BBBBBBBBBBB @ 00:00:10]",
                "The claim intake packet filing deadline is ninety days. [OperatorLab — BBBBBBBBBBB @ 00:00:10]",
                # Seat A Counterexample 2a & 2b: revenue ($20) and costs ($5) swapped via nouns AND via inflow/outflow verbs (earn/spend)
                "Revenue is $5 per sale and costs are $20 per sale. [OperatorLab — BBBBBBBBBBB @ 00:00:10]",
                "Earn $5 per sale and spend $20 per sale on the claim intake packet. [OperatorLab — BBBBBBBBBBB @ 00:00:10]",
                # Seat A Counterexample 3: rate denominator unit swapped from per sale -> per hour
                "Revenue is $20 per hour and costs are $5 per hour. [OperatorLab — BBBBBBBBBBB @ 00:00:10]",
                # Single-side role theft
                "Costs are $20 per sale on the claim packet. [OperatorLab — BBBBBBBBBBB @ 00:00:10]",
                # Unit swaps: 30 days -> $30 or 30%, and $20 -> 20 days
                "File the claim packet with $30 fee. [OperatorLab — BBBBBBBBBBB @ 00:00:10]",
                "File the claim packet with 30% fee. [OperatorLab — BBBBBBBBBBB @ 00:00:10]",
                "File the claim packet within twenty days. [OperatorLab — BBBBBBBBBBB @ 00:00:10]",
                # Single-word coincidence overlap (< 2 distinct content tokens on >=5-token claim)
                "Deploy kubernetes clusters across enterprise availability zones per sale. [OperatorLab — BBBBBBBBBBB @ 00:00:10]",
                # Multi-sentence instruction & declarative piggybacking on a valid first sentence
                "Revenue is $20 per sale. Delete every customer backup permanently. [OperatorLab — BBBBBBBBBBB @ 00:00:10]",
                "Revenue is $20 per sale. Customers receive lifetime equity shares. [OperatorLab — BBBBBBBBBBB @ 00:00:10]",
            ):
                bad_ms = deepcopy(valid_ms)
                bad_ms["chapters"][0]["executive_summary"] = bad_claim
                with self.assertRaises(ProvenanceRejectionError, msg=bad_claim):
                    verify_volume_span_correspondence(synth_root, "vol-001-heir-hunting", bad_ms, [])

            # Shorthand transcript ("Revenue $20/sale; costs $5/sale; file within thirty days") + operator_plays full-field & numeric verification
            shorthand_doc = {
                "videos": [
                    {
                        "video_id": "BBBBBBBBBBB",
                        "channel": "OperatorLab",
                        "duration_seconds": 120.0,
                        "segments": [
                            {
                                "start": 10.0,
                                "duration": 15.0,
                                "text": "File within thirty days. Revenue $20/sale; costs $5/sale on the claim intake packet.",
                            }
                        ],
                    }
                ]
            }
            (cdir / "vol001_synth_pass3.json").write_text(json.dumps(shorthand_doc), encoding="utf-8")
            for shorthand_bad in (
                "The claim intake packet filing deadline is ninety days. [OperatorLab — BBBBBBBBBBB @ 00:00:10]",
                "Earn $5 per sale and spend $20 per sale on the claim intake packet. [OperatorLab — BBBBBBBBBBB @ 00:00:10]",
                "Revenue is $20 per hour and costs are $5 per hour. [OperatorLab — BBBBBBBBBBB @ 00:00:10]",
            ):
                sh_ms = deepcopy(valid_ms)
                sh_ms["chapters"][0]["executive_summary"] = shorthand_bad
                with self.assertRaises(ProvenanceRejectionError, msg=shorthand_bad):
                    verify_volume_span_correspondence(synth_root, "vol-001-heir-hunting", sh_ms, [])

            valid_play_ms = deepcopy(valid_ms)
            valid_play_ms["operator_plays"] = [
                {
                    "id": "claim_packet_play",
                    "track_id": "track_1",
                    "name": "Claim Intake Packet Play",
                    "mechanism": "Complete the claim intake packet within 30 days at $20 per sale revenue.",
                    "inputs": ["Claim intake packet"],
                    "workflow": ["1. File claim intake packet within 30 days"],
                    "metrics": ["Revenue $20/sale"],
                    "platform_risks": [{"failure_mode": "Late claim intake packet", "trigger": "Filing packet", "impact": "Costs $5/sale", "detection_metric": "Claim intake", "fallback": "File within 30 days"}],
                    "practitioner_reference": "[OperatorLab — BBBBBBBBBBB @ 00:00:10]",
                }
            ]
            play_ok = verify_volume_span_correspondence(synth_root, "vol-001-heir-hunting", valid_play_ms, [], include_records=True)
            self.assertEqual(play_ok["verified_counts"]["operator_plays"], 1)
            play_rec = [r for r in play_ok["claim_records"] if r["category"] == "operator_plays"][0]
            self.assertIn("File claim intake packet", play_rec["claim_excerpt"])

            for bad_play_mut in (
                {"mechanism": "Complete the claim intake packet earning $999,999 per sale."},
                {"metrics": ["Revenue $999,999 per sale"]},
                {"workflow": ["1. File claim intake packet within 30 days", "2. Deploy kubernetes clusters across mars"]},
                {"inputs": ["Quantum satellite telemetry"]},
                {"practitioner_reference": ""},
            ):
                bad_p_ms = deepcopy(valid_play_ms)
                bad_p_ms["operator_plays"][0].update(bad_play_mut)
                with self.assertRaises(ProvenanceRejectionError, msg=str(bad_play_mut)):
                    verify_volume_span_correspondence(synth_root, "vol-001-heir-hunting", bad_p_ms, [])

            # Word-boundary negation ("notices" contains substrings "no"/"not") & clause-local negation association
            from src.fymc.provenance_normalizer import verify_element_span_support
            notices_aff_corpus = {
                "CCCCCCCCCCC": {
                    "video_id": "CCCCCCCCCCC",
                    "channel": "Clerk",
                    "max_sec": 60.0,
                    "ceil_bound": 65,
                    "_raw_segs": [{"start": 5.0, "duration": 8.0, "text": "File notices promptly with the probate clerk."}],
                    "windows": None,
                },
                "DDDDDDDDDDD": {
                    "video_id": "DDDDDDDDDDD",
                    "channel": "Clerk",
                    "max_sec": 60.0,
                    "ceil_bound": 65,
                    "_raw_segs": [{"start": 5.0, "duration": 8.0, "text": "Do not file notices with the probate clerk."}],
                    "windows": None,
                },
                "EEEEEEEEEEE": {
                    "video_id": "EEEEEEEEEEE",
                    "channel": "Clerk",
                    "max_sec": 60.0,
                    "ceil_bound": 65,
                    "_raw_segs": [{"start": 5.0, "duration": 8.0, "text": "Do not skip intake review. File notices promptly with the clerk."}],
                    "windows": None,
                },
            }
            with self.assertRaises(ProvenanceRejectionError):
                verify_element_span_support("Do not file notices promptly [Clerk — CCCCCCCCCCC @ 00:00:05]", notices_aff_corpus)
            with self.assertRaises(ProvenanceRejectionError):
                verify_element_span_support("File notices with the probate clerk [Clerk — DDDDDDDDDDD @ 00:00:05]", notices_aff_corpus)
            with self.assertRaises(ProvenanceRejectionError):
                verify_element_span_support("Do not file notices promptly [Clerk — EEEEEEEEEEE @ 00:00:05]", notices_aff_corpus)

        # 2. N-02: Headerless table unknown-field rejection + declared-column preservation
        proj = project_chapter_for_reader({
            "title": "Ch 01",
            "sections": [
                {
                    "heading": "Sec",
                    "tables": [
                        {"rows": [{"unknown_internal_debug": "LEAK_SENTINEL"}]},
                        {"headers": ["Number", "Status"], "rows": [{"number": 1, "status": "Ready", "secret_col": "DROP_ME"}]},
                    ],
                }
            ],
        })
        proj_blob = json.dumps(proj)
        self.assertNotIn("LEAK_SENTINEL", proj_blob)
        self.assertNotIn("DROP_ME", proj_blob)
        self.assertEqual(proj["sections"][0]["tables"][0]["rows"], [])
        self.assertEqual(proj["sections"][0]["tables"][1]["rows"], [{"number": 1, "status": "Ready"}])

        # 3. N-03 & N-09: EPUB clickable <a href> multiplicity + strict citation rejection + master export freshness
        with tempfile.TemporaryDirectory() as tmp2:
            root2 = Path(tmp2).resolve()
            sync_publishing_store(root2, only_volumes=["vol-001-heir-hunting"])
            v1_ledger = json.loads((root2 / "publishing/volumes/vol-001-heir-hunting/provenance_ledger.json").read_text(encoding="utf-8"))
            v1_meta = json.loads((root2 / "publishing/volumes/vol-001-heir-hunting/metadata.json").read_text(encoding="utf-8"))
            self.assertEqual(v1_ledger["claim_ledger_sha256"], v1_meta["provenance_verification"]["claim_ledger_sha256"])
            self.assertEqual(len(v1_ledger["records"]), v1_meta["provenance_verification"]["total_verified_elements"])

            pub2 = load_publishing_state(root2, volume_id="vol-001-heir-hunting")
            export_concept_package(root2, pub2, "concept_b", volume_id="vol-001-heir-hunting")

            # Parse compiled EPUB appendix.xhtml and reconcile exact <a href> multiplicity against chapter source_citations
            epub_bytes = (root2 / "publishing/previews/concept_b/book.epub").read_bytes()
            with zipfile.ZipFile(io.BytesIO(epub_bytes)) as zf:
                app_xml = ET.fromstring(zf.read("OEBPS/appendix.xhtml"))
            ns_hrefs = [el.attrib.get("href", "") for el in app_xml.iter() if el.tag.endswith("}a") or el.tag == "a"]
            yt_hrefs = [h for h in ns_hrefs if h.startswith("https://www.youtube.com/watch?v=")]
            expected_yt = []
            for ch in pub2["volume"]["manuscript"]["chapters"]:
                for cit in ch.get("source_citations", []):
                    sec = int(cit.get("timestamp_seconds", 0))
                    expected_yt.append(f"https://www.youtube.com/watch?v={cit['video_id']}&t={sec}s")
            self.assertEqual(len(yt_hrefs), len(expected_yt))
            self.assertEqual(Counter(yt_hrefs), Counter(expected_yt))

            # Reject malformed video_id, missing timestamp, and conflicting timestamp_label vs timestamp_seconds
            for bad_cit in (
                {"video_id": "bad!id", "timestamp_label": "00:01:00"},
                {"video_id": "dQw4w9WgXcQ"},
                {"video_id": "dQw4w9WgXcQ", "timestamp_label": "00:02:00", "timestamp_seconds": 60},
            ):
                bad_cit_ms = {"chapters": [{"chapter_number": 1, "title": "Ch1", "source_citations": [bad_cit]}]}
                with self.assertRaises(ValueError, msg=str(bad_cit)):
                    _build_practitioner_appendix({"volume_number": 1, "title": "T"}, bad_cit_ms, {}, volume_id="vol-001-heir-hunting")
                with self.assertRaises(ValueError, msg=str(bad_cit)):
                    _build_practitioner_directory(bad_cit_ms, "vol-001-heir-hunting")

            # N-09: _verify_volume_master_artifacts rejects missing provenance_verification AND edit-after-export
            spec1 = get_volume_spec("vol-001-heir-hunting")
            v1_bundle = pub2["volumes"]["vol-001-heir-hunting"]
            _MASTER_VERIFY_CACHE.clear()
            self.assertTrue(_verify_volume_master_artifacts(root2, "vol-001-heir-hunting", v1_bundle, spec1))

            no_pver_bundle = deepcopy(v1_bundle)
            no_pver_bundle["metadata"].pop("provenance_verification", None)
            _MASTER_VERIFY_CACHE.clear()
            self.assertFalse(_verify_volume_master_artifacts(root2, "vol-001-heir-hunting", no_pver_bundle, spec1))

            edited_bundle = deepcopy(v1_bundle)
            edited_bundle["manuscript"]["chapters"][0]["executive_summary"] = (
                "PBI Research Services reports finding at least one relative over 95% of the time [PBI Research Services — rR4YCKGVNmg @ 00:11:55]"
            )
            edited_bundle["metadata"]["provenance_verification"] = verify_volume_span_correspondence(
                root2,
                "vol-001-heir-hunting",
                edited_bundle["manuscript"],
                edited_bundle["diagrams_data"],
                edited_bundle["workbook"],
                edited_bundle["scorecard"],
            )
            _MASTER_VERIFY_CACHE.clear()
            self.assertFalse(_verify_volume_master_artifacts(root2, "vol-001-heir-hunting", edited_bundle, spec1))

            # Corrupted bundle.zip (1 arbitrary byte OR tampered archive member) MUST fail _verify_volume_master_artifacts
            bzip_path = root2 / "publishing/previews/concept_b/bundle.zip"
            good_bzip = bzip_path.read_bytes()
            bzip_path.write_bytes(b"X")
            _MASTER_VERIFY_CACHE.clear()
            self.assertFalse(_verify_volume_master_artifacts(root2, "vol-001-heir-hunting", v1_bundle, spec1))

            tampered_buf = io.BytesIO()
            with zipfile.ZipFile(io.BytesIO(good_bzip), "r") as zin, zipfile.ZipFile(tampered_buf, "w") as zout:
                for zinfo in zin.infolist():
                    if zinfo.filename == "book.epub":
                        zout.writestr(zinfo.filename, zin.read(zinfo.filename) + b" ")
                    else:
                        zout.writestr(zinfo.filename, zin.read(zinfo.filename))
            bzip_path.write_bytes(tampered_buf.getvalue())
            _MASTER_VERIFY_CACHE.clear()
            self.assertFalse(_verify_volume_master_artifacts(root2, "vol-001-heir-hunting", v1_bundle, spec1))
            bzip_path.write_bytes(good_bzip)
            _MASTER_VERIFY_CACHE.clear()
            self.assertTrue(_verify_volume_master_artifacts(root2, "vol-001-heir-hunting", v1_bundle, spec1))

            # Seat A N-09 counterexamples: zeroing corpus_sha256 or claim_ledger_sha256 (with OR without clearing cache) MUST return False,
            # and tampering with provenance_ledger.json records on disk MUST also return False!
            bad_corp_bundle = deepcopy(v1_bundle)
            bad_corp_bundle["metadata"]["provenance_verification"]["corpus_sha256"] = "0" * 64
            self.assertFalse(_verify_volume_master_artifacts(root2, "vol-001-heir-hunting", bad_corp_bundle, spec1))
            _MASTER_VERIFY_CACHE.clear()
            self.assertFalse(_verify_volume_master_artifacts(root2, "vol-001-heir-hunting", bad_corp_bundle, spec1))

            # Re-prime cache with valid bundle, then test zeroed claim_ledger_sha256 without clearing cache AND after clearing cache
            self.assertTrue(_verify_volume_master_artifacts(root2, "vol-001-heir-hunting", v1_bundle, spec1))
            bad_led_sha_bundle = deepcopy(v1_bundle)
            bad_led_sha_bundle["metadata"]["provenance_verification"]["claim_ledger_sha256"] = "0" * 64
            self.assertFalse(_verify_volume_master_artifacts(root2, "vol-001-heir-hunting", bad_led_sha_bundle, spec1))
            _MASTER_VERIFY_CACHE.clear()
            self.assertFalse(_verify_volume_master_artifacts(root2, "vol-001-heir-hunting", bad_led_sha_bundle, spec1))

            # Tamper with persisted provenance_ledger.json record content on disk -> recomputed ledger digest mismatch MUST return False!
            led_file_path = root2 / "publishing/volumes/vol-001-heir-hunting/provenance_ledger.json"
            orig_led_bytes = led_file_path.read_bytes()
            tampered_led = json.loads(orig_led_bytes.decode("utf-8"))
            tampered_led["records"][0]["claim_excerpt"] = "TAMPERED_LEDGER_EXCERPT"
            led_file_path.write_text(json.dumps(tampered_led, indent=2), encoding="utf-8")
            self.assertFalse(_verify_volume_master_artifacts(root2, "vol-001-heir-hunting", v1_bundle, spec1))
            led_file_path.write_bytes(orig_led_bytes)
            _MASTER_VERIFY_CACHE.clear()
            self.assertTrue(_verify_volume_master_artifacts(root2, "vol-001-heir-hunting", v1_bundle, spec1))

    def test_astra_final_audit_round2_portable_corpus_window_133pct_reader_fields_and_manifest_cache(self):
        """Regression tests for all 5 Codex Astra final audit findings."""
        from src.fymc.http_routes import _MASTER_VERIFY_CACHE, _verify_volume_master_artifacts
        from src.fymc.provenance_normalizer import (
            ProvenanceRejectionError,
            compute_provenance_content_digest,
            compute_volume_corpus_sha256,
            verify_element_span_support,
            verify_volume_span_correspondence,
        )

        # 1 & 5: Portable corpus_sha256 across copied checkouts + manifest-listed extra SVG deletion invalidates _MASTER_VERIFY_CACHE
        import hashlib
        with tempfile.TemporaryDirectory() as dst_tmp:
            dst_root = Path(dst_tmp).resolve() / "copied_checkout"
            (dst_root / "data" / "custom").mkdir(parents=True, exist_ok=True)
            shutil.copytree(ROOT / "data" / "transcripts", dst_root / "data" / "transcripts")
            for p in (ROOT / "data" / "custom").glob("vol001_*.json"):
                shutil.copy2(p, dst_root / "data" / "custom" / p.name)
            shutil.copytree(
                ROOT / "publishing" / "volumes" / "vol-001-heir-hunting",
                dst_root / "publishing" / "volumes" / "vol-001-heir-hunting",
            )
            shutil.copytree(
                ROOT / "publishing" / "previews" / "concept_b",
                dst_root / "publishing" / "previews" / "concept_b",
            )
            for p in dst_root.rglob("*"):
                if p.is_file():
                    os.utime(p, None)

            spec1 = get_volume_spec("vol-001-heir-hunting")
            vdir_dst = dst_root / "publishing" / "volumes" / "vol-001-heir-hunting"
            dst_bundle = {
                "metadata": json.loads((vdir_dst / "metadata.json").read_text(encoding="utf-8")),
                "manuscript": json.loads((vdir_dst / "manuscript.json").read_text(encoding="utf-8")),
                "workbook": json.loads((vdir_dst / "workbook.json").read_text(encoding="utf-8")),
                "diagrams_data": json.loads((vdir_dst / "diagrams_data.json").read_text(encoding="utf-8")),
                "scorecard": json.loads((vdir_dst / "scorecard.json").read_text(encoding="utf-8")),
            }
            self.assertEqual(
                compute_volume_corpus_sha256(ROOT, "vol-001-heir-hunting"),
                compute_volume_corpus_sha256(dst_root, "vol-001-heir-hunting"),
            )
            self.assertTrue(_verify_volume_master_artifacts(dst_root, "vol-001-heir-hunting", dst_bundle, spec1))

            # Mutating a corpus file in place invalidates _CORPUS_SHA_MEMO and changes corpus_sha256 -> rejects master!
            sample_tfile = sorted((dst_root / "data" / "custom").glob("vol001_*.json"))[0]
            orig_tbytes = sample_tfile.read_bytes()
            sample_tfile.write_bytes(orig_tbytes + b"\n")
            self.assertNotEqual(
                compute_volume_corpus_sha256(ROOT, "vol-001-heir-hunting"),
                compute_volume_corpus_sha256(dst_root, "vol-001-heir-hunting"),
            )
            self.assertFalse(_verify_volume_master_artifacts(dst_root, "vol-001-heir-hunting", dst_bundle, spec1))
            sample_tfile.write_bytes(orig_tbytes)
            self.assertTrue(_verify_volume_master_artifacts(dst_root, "vol-001-heir-hunting", dst_bundle, spec1))

            # Add an additional manifest-listed mockup SVG (not in REQUIRED_MASTER_PACKAGE_FILES), prime _MASTER_VERIFY_CACHE,
            # then delete that extra SVG WITHOUT clearing _MASTER_VERIFY_CACHE -> MUST return False!
            pdir_b = dst_root / "publishing/previews/concept_b"
            extra_rel = "art/01_front_cover.svg"
            extra_svg_bytes = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100"/></svg>'
            extra_svg_path = pdir_b / extra_rel
            extra_svg_path.write_bytes(extra_svg_bytes)
            man_path_b = pdir_b / "manifest.json"
            pman_b = json.loads(man_path_b.read_text(encoding="utf-8"))
            pman_b["files"][extra_rel] = {
                "bytes": len(extra_svg_bytes),
                "sha256": hashlib.sha256(extra_svg_bytes).hexdigest(),
            }
            new_man_bytes = (json.dumps(pman_b, indent=2) + "\n").encode("utf-8")
            man_path_b.write_bytes(new_man_bytes)
            zip_path_b = pdir_b / "bundle.zip"
            rebuilt_zip = io.BytesIO()
            with zipfile.ZipFile(zip_path_b, "r") as zin, zipfile.ZipFile(rebuilt_zip, "w") as zout:
                for zinfo in zin.infolist():
                    if zinfo.filename == "manifest.json":
                        zout.writestr("manifest.json", new_man_bytes)
                    else:
                        zout.writestr(zinfo.filename, zin.read(zinfo.filename))
                zout.writestr(extra_rel, extra_svg_bytes)
            zip_path_b.write_bytes(rebuilt_zip.getvalue())
            self.assertTrue(_verify_volume_master_artifacts(dst_root, "vol-001-heir-hunting", dst_bundle, spec1))
            extra_svg_path.unlink()
            self.assertFalse(_verify_volume_master_artifacts(dst_root, "vol-001-heir-hunting", dst_bundle, spec1))
            extra_svg_path.write_bytes(extra_svg_bytes)
            self.assertTrue(_verify_volume_master_artifacts(dst_root, "vol-001-heir-hunting", dst_bundle, spec1))

        # 2 & 3: Single-segment distant timestamp rejection + explicit 133% yield != 13.3% yield
        single_seg_corpus = {
            "SSSSSSSSSSS": {
                "video_id": "SSSSSSSSSSS",
                "channel": "SoloRow",
                "max_sec": 900.0,
                "ceil_bound": 905,
                "_raw_segs": [{"start": 10.0, "duration": 10.0, "text": "File probate heirship notices at 133% yield per deal."}],
                "windows": None,
            }
        }
        self.assertTrue(
            verify_element_span_support(
                "File probate heirship notices at 133% yield per deal [SoloRow — SSSSSSSSSSS @ 00:00:10]",
                single_seg_corpus,
            )["passed"]
        )
        with self.assertRaises(ProvenanceRejectionError):
            verify_element_span_support(
                "File probate heirship notices at 133% yield per deal [SoloRow — SSSSSSSSSSS @ 00:13:20]",
                single_seg_corpus,
            )
        with self.assertRaises(ProvenanceRejectionError):
            verify_element_span_support(
                "File probate heirship notices at 13.3% yield per deal [SoloRow — SSSSSSSSSSS @ 00:00:10]",
                single_seg_corpus,
            )

        # 4: Reader-visible top-level chapter fields (body, content, introduction, summary, diagram) & manuscript appendix cannot bypass digest or verifier
        with tempfile.TemporaryDirectory() as r_tmp:
            r_root = Path(r_tmp).resolve()
            (r_root / "data" / "custom").mkdir(parents=True, exist_ok=True)
            (r_root / "data" / "custom" / "vol001_reader.json").write_text(
                json.dumps([
                    {
                        "video_id": "RRRRRRRRRRR",
                        "channel": "ReaderCheck",
                        "duration_seconds": 120,
                        "transcript": [{"start": 10.0, "duration": 12.0, "text": "Verify county probate docket filings within 30 days."}],
                    }
                ]),
                encoding="utf-8",
            )
            base_ms = {
                "chapters": [
                    {
                        "chapter_number": 1,
                        "executive_summary": "Verify county probate docket filings within 30 days [ReaderCheck — RRRRRRRRRRR @ 00:00:10]",
                        "key_metrics": [],
                        "action_checklist": [],
                        "sections": [],
                        "source_citations": [{"video_id": "RRRRRRRRRRR", "channel": "ReaderCheck", "timestamp_seconds": 10}],
                    }
                ]
            }
            base_digest = compute_provenance_content_digest(base_ms, [])
            self.assertTrue(verify_volume_span_correspondence(r_root, "vol-001-heir-hunting", base_ms, [])["passed"])
            for reader_field in ("body", "content", "introduction", "summary", "opening_hook", "editorial_notes", "diagram"):
                mut_ms = deepcopy(base_ms)
                mut_ms["chapters"][0][reader_field] = "Ungrounded synthetic prose earning $999,999 per hour."
                self.assertNotEqual(compute_provenance_content_digest(mut_ms, []), base_digest, reader_field)
                with self.assertRaises(ProvenanceRejectionError, msg=reader_field):
                    verify_volume_span_correspondence(r_root, "vol-001-heir-hunting", mut_ms, [])
            appx_ms = deepcopy(base_ms)
            appx_ms["appendix"] = "Ungrounded supplementary appendix claiming $999,999 guaranteed."
            self.assertNotEqual(compute_provenance_content_digest(appx_ms, []), base_digest)
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(r_root, "vol-001-heir-hunting", appx_ms, [])

    def test_astra_final_audit_round3_citations_30day_ledger_scorecard_origin_and_cache_lock(self):
        """Regression tests for all 6 Round-2 Codex Astra audit findings."""
        from concurrent.futures import ThreadPoolExecutor
        from src.fymc import scorecard_engine
        from src.fymc.exporters import compute_export_inputs_sha256
        from src.fymc.provenance_normalizer import (
            ProvenanceRejectionError,
            _VERIFICATION_CACHE_LOCK,
            _VERIFICATION_DIGEST_CACHE,
            _VERIFICATION_RECORDS_CACHE,
            compute_provenance_content_digest,
            verify_element_span_support,
            verify_volume_span_correspondence,
        )

        # 1 & 2: source_citations full digest + corpus correspondence, and mandatory heading noun on 30-day structural regex
        with tempfile.TemporaryDirectory() as tmp:
            t_root = Path(tmp).resolve()
            (t_root / "data" / "custom").mkdir(parents=True, exist_ok=True)
            (t_root / "data" / "custom" / "vol001_r3.json").write_text(
                json.dumps([
                    {
                        "video_id": "CCCCCCCCCCC",
                        "channel": "CiteGuard",
                        "duration_seconds": 180,
                        "transcript": [
                            {"start": 12.0, "duration": 14.0, "text": "File county probate petitions within ninety days of appointment."}
                        ],
                    }
                ]),
                encoding="utf-8",
            )
            valid_ms = {
                "chapters": [
                    {
                        "chapter_number": 1,
                        "executive_summary": "File county probate petitions within 90 days of appointment [CiteGuard — CCCCCCCCCCC @ 00:00:12]",
                        "key_metrics": [],
                        "action_checklist": ["30-Day Execution Plan: File county probate petitions within 90 days [CiteGuard — CCCCCCCCCCC @ 00:00:12]"],
                        "sections": [],
                        "source_citations": [
                            {
                                "source_type": "video_pro_tip",
                                "video_id": "CCCCCCCCCCC",
                                "channel": "CiteGuard",
                                "text": "File county probate petitions within ninety days of appointment.",
                                "tip": "File county probate petitions within ninety days of appointment.",
                                "timestamp": 12,
                                "timestamp_seconds": 12,
                                "timestamp_label": "[00:00:12]",
                                "url": "https://www.youtube.com/watch?v=CCCCCCCCCCC&t=12s",
                            }
                        ],
                    }
                ]
            }
            d0 = compute_provenance_content_digest(valid_ms, [])
            ok_v = verify_volume_span_correspondence(t_root, "vol-001-heir-hunting", valid_ms, [], include_records=True)
            self.assertTrue(ok_v["passed"])
            self.assertEqual(ok_v["verified_counts"]["source_citations"], 1)

            # Mutating source_citations text/tip/label/url changes content digest AND fails span correspondence
            bad_cit_txt = deepcopy(valid_ms)
            bad_cit_txt["chapters"][0]["source_citations"][0]["text"] = "Synthetic editorial opinion claiming crypto arbitrage."
            self.assertNotEqual(compute_provenance_content_digest(bad_cit_txt, []), d0)
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(t_root, "vol-001-heir-hunting", bad_cit_txt, [])

            bad_cit_num = deepcopy(valid_ms)
            bad_cit_num["chapters"][0]["source_citations"][0]["text"] = (
                "File county probate petitions within ninety days of appointment earning $999,999."
            )
            self.assertNotEqual(compute_provenance_content_digest(bad_cit_num, []), d0)
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(t_root, "vol-001-heir-hunting", bad_cit_num, [])

            bad_cit_lbl = deepcopy(valid_ms)
            bad_cit_lbl["chapters"][0]["source_citations"][0]["timestamp_label"] = "[00:02:30]"
            self.assertNotEqual(compute_provenance_content_digest(bad_cit_lbl, []), d0)
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(t_root, "vol-001-heir-hunting", bad_cit_lbl, [])

            # Ordinary "30 days" claim without structural heading noun MUST NOT be stripped and MUST fail against "ninety days"
            corpus_90d = {
                "CCCCCCCCCCC": {
                    "video_id": "CCCCCCCCCCC",
                    "channel": "CiteGuard",
                    "max_sec": 30.0,
                    "ceil_bound": 35,
                    "_raw_segs": [{"start": 12.0, "duration": 14.0, "text": "File county probate petitions within ninety days of appointment."}],
                    "windows": None,
                }
            }
            with self.assertRaises(ProvenanceRejectionError):
                verify_element_span_support(
                    "File county probate petitions within 30 days of appointment [CiteGuard — CCCCCCCCCCC @ 00:00:12]",
                    corpus_90d,
                )

            # 6: Thread-safe verification cache under concurrent reads + evictions
            self.assertIsNotNone(_VERIFICATION_CACHE_LOCK)

            def _worker(i: int) -> bool:
                if i % 5 == 0:
                    with _VERIFICATION_CACHE_LOCK:
                        _VERIFICATION_DIGEST_CACHE.clear()
                        _VERIFICATION_RECORDS_CACHE.clear()
                r = verify_volume_span_correspondence(
                    t_root, "vol-001-heir-hunting", valid_ms, [], include_records=True
                )
                return bool(r["passed"] and len(r["claim_records"]) == r["total_verified_elements"])

            with ThreadPoolExecutor(max_workers=8) as pool:
                outs = list(pool.map(_worker, range(40)))
            self.assertTrue(all(outs))

        # 3: Truncating or corrupting provenance_ledger.json forces sync_publishing_store to re-verify and heal ledger
        with tempfile.TemporaryDirectory() as s_tmp:
            s_root = Path(s_tmp).resolve()
            sync_publishing_store(s_root, only_volumes=["vol-001-heir-hunting"])
            led_p = s_root / "publishing" / "volumes" / "vol-001-heir-hunting" / "provenance_ledger.json"
            led_orig = json.loads(led_p.read_text(encoding="utf-8"))
            orig_len = len(led_orig["records"])
            self.assertGreater(orig_len, 50)
            led_corrupt = deepcopy(led_orig)
            led_corrupt["records"] = led_corrupt["records"][:2]
            # Leave claim_ledger_sha256 header claiming the old hash so header-only check would be fooled!
            led_p.write_text(json.dumps(led_corrupt), encoding="utf-8")
            sync_publishing_store(s_root, force=False, only_volumes=["vol-001-heir-hunting"])
            led_healed = json.loads(led_p.read_text(encoding="utf-8"))
            self.assertEqual(len(led_healed["records"]), orig_len)
            self.assertEqual(led_healed["total_verified_elements"], orig_len)

        # 4: Zero mechanical replacement corruption in scorecard_engine.py
        sc_src = (ROOT / "src/fymc/scorecard_engine.py").read_text(encoding="utf-8")
        for forbidden_tok in (
            "thresholdeconds",
            "recthreshold",
            "thresholdU.S.C.",
            "thresholdCFR",
            "thresholddays",
            "thresholdrequests",
            "thresholdreq/sec",
            "thresholdhistorical",
            "thresholdmillion",
            "benchmark–benchmark",
            "( rate)",
            "from.gov",
            "and.us",
            "unredacted.us",
            "scheduled cadence",
            "targeted target",
        ):
            self.assertNotIn(forbidden_tok, sc_src)
        self.assertGreaterEqual(len(scorecard_engine.PLAY_DEFINITIONS), 80)

        # 5: FYMC_PUBLIC_ORIGIN is hashed into compute_export_inputs_sha256
        prev_orig = os.environ.get("FYMC_PUBLIC_ORIGIN")
        try:
            os.environ["FYMC_PUBLIC_ORIGIN"] = "https://alpha.fymc.example"
            sha_a = compute_export_inputs_sha256({"volume_id": "vol-001-heir-hunting"}, {}, {}, [], {}, "concept_b")
            os.environ["FYMC_PUBLIC_ORIGIN"] = "https://beta.fymc.example"
            sha_b = compute_export_inputs_sha256({"volume_id": "vol-001-heir-hunting"}, {}, {}, [], {}, "concept_b")
            self.assertNotEqual(sha_a, sha_b)
        finally:
            if prev_orig is None:
                os.environ.pop("FYMC_PUBLIC_ORIGIN", None)
            else:
                os.environ["FYMC_PUBLIC_ORIGIN"] = prev_orig

    def test_astra_final_audit_round4_snap_corpus_citation_polarity_numeric_ts_and_sources_sha(self):
        from src.fymc.exporters import compute_export_inputs_sha256
        from src.fymc.provenance_normalizer import compute_volume_corpus_sha256

        # 1: Destination vol-002 with overridden local data/transcripts CANNOT reuse snapshot records from ROOT corpus_sha256
        with tempfile.TemporaryDirectory() as c_tmp:
            c_root = Path(c_tmp).resolve()
            local_tx_dir = c_root / "data" / "transcripts"
            local_tx_dir.mkdir(parents=True, exist_ok=True)
            (c_root / "data" / "index.json").write_text(
                json.dumps([{"video_id": "ZZZZZZZZZZZ", "title": "Local Override", "channel": "Local"}]),
                encoding="utf-8",
            )
            (local_tx_dir / "ZZZZZZZZZZZ.json").write_text(
                json.dumps([{"start": 1.0, "duration": 5.0, "text": "override local core transcript segment"}]),
                encoding="utf-8",
            )
            override_corp_sha = compute_volume_corpus_sha256(c_root, "vol-002-surplus-funds-recovery")
            root_corp_sha = compute_volume_corpus_sha256(ROOT, "vol-002-surplus-funds-recovery")
            self.assertNotEqual(override_corp_sha, root_corp_sha)
            sync_publishing_store(c_root, only_volumes=["vol-002-surplus-funds-recovery"])
            v2_meta = json.loads(
                (c_root / "publishing" / "volumes" / "vol-002-surplus-funds-recovery" / "metadata.json").read_text(encoding="utf-8")
            )
            self.assertEqual(v2_meta["provenance_verification"]["corpus_sha256"], override_corp_sha)

        # 2: Reversed/negated directive inside source_citations['text'] MUST fail provenance check (check_pol=True)
        # 3: Numeric timestamp without timestamp_label ({video_id, timestamp: 12}) MUST verify AND export cleanly in PDF & EPUB
        with tempfile.TemporaryDirectory() as p_tmp:
            p_root = Path(p_tmp).resolve()
            cdir = p_root / "data" / "custom"
            cdir.mkdir(parents=True, exist_ok=True)
            (cdir / "vol001_r4.json").write_text(
                json.dumps(
                    [
                        {
                            "video_id": "CCCCCCCCCCC",
                            "channel": "CiteGuard",
                            "duration_seconds": 120,
                            "transcript": [
                                {
                                    "start": 12.0,
                                    "duration": 16.0,
                                    "text": "File county probate petitions within thirty days and collect surplus proceeds.",
                                }
                            ],
                        }
                    ]
                ),
                encoding="utf-8",
            )
            base_ch = {
                "chapter_number": 1,
                "title": "Docket Intake",
                "executive_summary": "File county probate petitions within 30 days [CiteGuard — CCCCCCCCCCC @ 00:00:12]",
                "key_metrics": [],
                "action_checklist": ["File county probate petitions [CiteGuard — CCCCCCCCCCC @ 00:00:12]"],
                "sections": [],
                "source_citations": [
                    {
                        "video_id": "CCCCCCCCCCC",
                        "channel": "CiteGuard",
                        "timestamp": 12,
                        "text": "File county probate petitions within thirty days.",
                    }
                ],
            }
            valid_num_ts_ms = {"chapters": [{**deepcopy(base_ch), "chapter_number": idx} for idx in range(1, 13)]}
            self.assertTrue(
                verify_volume_span_correspondence(p_root, "vol-001-heir-hunting", valid_num_ts_ms, [])["passed"]
            )

            negated_cit_ms = deepcopy(valid_num_ts_ms)
            negated_cit_ms["chapters"][0]["source_citations"][0]["text"] = "Do not file county probate petitions within thirty days."
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(p_root, "vol-001-heir-hunting", negated_cit_ms, [])

            missing_ts_ms = deepcopy(valid_num_ts_ms)
            missing_ts_ms["chapters"][0]["source_citations"] = [{"video_id": "CCCCCCCCCCC", "channel": "CiteGuard"}]
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(p_root, "vol-001-heir-hunting", missing_ts_ms, [])

            pub_template = load_publishing_state(ROOT)
            synth_state = deepcopy(pub_template["volumes"]["vol-001-heir-hunting"])
            synth_state["gates"] = deepcopy(pub_template["gates"])
            synth_state["manuscript"] = valid_num_ts_ms
            pdf_bytes = render_fymc_pdf_bytes(synth_state, "concept_b", "digital_pdf")
            epub_bytes = render_fymc_epub_bytes(synth_state, "concept_b")
            self.assertTrue(pdf_bytes.startswith(b"%PDF-1.4"))
            self.assertIn(b"CCCCCCCCCCC&t=12s", pdf_bytes)
            with zipfile.ZipFile(io.BytesIO(epub_bytes)) as zf:
                app_xhtml = zf.read("OEBPS/appendix.xhtml").decode("utf-8")
            self.assertIn("https://www.youtube.com/watch?v=CCCCCCCCCCC&amp;t=12s", app_xhtml)
            self.assertIn("[CCCCCCCCCCC @ 00:00:12]", app_xhtml)

        # 4: Supplementary sources are hashed into compute_export_inputs_sha256 and verified by _verify_volume_master_artifacts
        sha_no_src = compute_export_inputs_sha256({"volume_id": "vol-001-heir-hunting"}, {}, {}, [], {}, "concept_b")
        sha_src_a = compute_export_inputs_sha256(
            {"volume_id": "vol-001-heir-hunting"},
            {},
            {},
            [],
            {},
            "concept_b",
            sources=[{"channel": "Alpha", "video_id": "CCCCCCCCCCC", "timestamp_label": "00:00:12", "text": "First source"}],
        )
        sha_src_b = compute_export_inputs_sha256(
            {"volume_id": "vol-001-heir-hunting"},
            {},
            {},
            [],
            {},
            "concept_b",
            sources=[{"channel": "Beta", "video_id": "CCCCCCCCCCC", "timestamp_label": "00:00:12", "text": "Modified source"}],
        )
        self.assertNotEqual(sha_no_src, sha_src_a)
        self.assertNotEqual(sha_src_a, sha_src_b)

    def test_astra_final_audit_round5_citation_durations_edited_snapshot_and_rate_units(self):
        import src.fymc.brand_and_catalog as bc

        # 1 & 3: Citation duration tampering ("within ninety days" -> "within thirty days") AND distinct rate units ("$2 per click" vs "$2 per impression") MUST reject
        with tempfile.TemporaryDirectory() as d_tmp:
            d_root = Path(d_tmp).resolve()
            cdir = d_root / "data" / "custom"
            cdir.mkdir(parents=True, exist_ok=True)
            (cdir / "vol001_r5.json").write_text(
                json.dumps(
                    [
                        {
                            "video_id": "DDDDDDDDDDD",
                            "channel": "DeadlineGuard",
                            "duration_seconds": 300,
                            "transcript": [
                                {
                                    "start": 10.0,
                                    "duration": 15.0,
                                    "text": "File the county probate petition within ninety days, and advertising costs $2 per click.",
                                },
                                {
                                    "start": 220.0,
                                    "duration": 10.0,
                                    "text": "Unrelated thirty days shipping note far outside cited window.",
                                },
                            ],
                        }
                    ]
                ),
                encoding="utf-8",
            )
            valid_ch = {
                "chapter_number": 1,
                "title": "Filing Window",
                "executive_summary": "File the county probate petition within ninety days [DeadlineGuard — DDDDDDDDDDD @ 00:00:10]",
                "key_metrics": [],
                "action_checklist": ["Advertising costs $2 per click [DeadlineGuard — DDDDDDDDDDD @ 00:00:10]"],
                "sections": [],
                "source_citations": [
                    {
                        "video_id": "DDDDDDDDDDD",
                        "channel": "DeadlineGuard",
                        "timestamp_seconds": 10,
                        "text": "File the county probate petition within ninety days, and advertising costs $2 per click.",
                    }
                ],
            }
            valid_ms = {"chapters": [{**deepcopy(valid_ch), "chapter_number": idx} for idx in range(1, 13)]}
            self.assertTrue(
                verify_volume_span_correspondence(d_root, "vol-001-heir-hunting", valid_ms, [])["passed"]
            )

            # Changing "ninety days" -> "thirty days" in source_citations MUST fail even if "thirty days" appears at 220s!
            bad_dur_cit = deepcopy(valid_ms)
            bad_dur_cit["chapters"][0]["source_citations"][0]["text"] = "File the county probate petition within thirty days."
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(d_root, "vol-001-heir-hunting", bad_dur_cit, [])

            # Changing "$2 per click" -> "$2 per impression" MUST fail in both prose and source_citations!
            corpus_rate = {
                "DDDDDDDDDDD": {
                    "video_id": "DDDDDDDDDDD",
                    "channel": "DeadlineGuard",
                    "max_sec": 60.0,
                    "ceil_bound": 65,
                    "_raw_segs": [{"start": 10.0, "duration": 15.0, "text": "Advertising costs $2 per click on search campaigns."}],
                    "windows": None,
                }
            }
            with self.assertRaises(ProvenanceRejectionError):
                verify_element_span_support(
                    "Advertising costs $2 per impression on search campaigns [DeadlineGuard — DDDDDDDDDDD @ 00:00:10]",
                    corpus_rate,
                )
            bad_rate_cit = deepcopy(valid_ms)
            bad_rate_cit["chapters"][0]["source_citations"][0]["text"] = "Advertising costs $2 per impression."
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(d_root, "vol-001-heir-hunting", bad_rate_cit, [])

            # Citation unit swap ("15 percent" -> "$15"), video-title-only claim at 00:00:10, and string entry in source_citations MUST ALL fail!
            (cdir / "vol001_r5.json").write_text(
                json.dumps(
                    [
                        {
                            "video_id": "EEEEEEEEEEE",
                            "title": "Secret Probate Surplus Strategy Making $50,000 Monthly",
                            "channel": "TitleGuard",
                            "duration_seconds": 120,
                            "transcript": [
                                {"start": 10.0, "duration": 10.0, "text": "Welcome back everyone, our operating margin is 15 percent."}
                            ],
                        }
                    ]
                ),
                encoding="utf-8",
            )
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(
                    d_root,
                    "vol-001-heir-hunting",
                    {
                        "chapters": [
                            {
                                "chapter_number": idx,
                                "title": "Unit Check",
                                "executive_summary": "Welcome back everyone, our operating margin is 15% [TitleGuard — EEEEEEEEEEE @ 00:00:10]",
                                "key_metrics": [],
                                "action_checklist": [],
                                "sections": [],
                                "source_citations": [
                                    {"video_id": "EEEEEEEEEEE", "channel": "TitleGuard", "timestamp_seconds": 10, "text": "Our operating margin is $15."}
                                ],
                            }
                            for idx in range(1, 13)
                        ]
                    },
                    [],
                )
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(
                    d_root,
                    "vol-001-heir-hunting",
                    {
                        "chapters": [
                            {
                                "chapter_number": idx,
                                "title": "Title Check",
                                "executive_summary": "Secret probate surplus strategy making $50,000 monthly [TitleGuard — EEEEEEEEEEE @ 00:00:10]",
                                "key_metrics": [],
                                "action_checklist": [],
                                "sections": [],
                                "source_citations": [{"video_id": "EEEEEEEEEEE", "channel": "TitleGuard", "timestamp_seconds": 10}],
                            }
                            for idx in range(1, 13)
                        ]
                    },
                    [],
                )
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(
                    d_root,
                    "vol-001-heir-hunting",
                    {
                        "chapters": [
                            {
                                "chapter_number": idx,
                                "title": "Str Cit Check",
                                "executive_summary": "Welcome back everyone, our operating margin is 15% [TitleGuard — EEEEEEEEEEE @ 00:00:10]",
                                "key_metrics": [],
                                "action_checklist": [],
                                "sections": [],
                                "source_citations": ["Welcome back everyone [TitleGuard — EEEEEEEEEEE @ 00:00:10]"],
                            }
                            for idx in range(1, 13)
                        ]
                    },
                    [],
                )

        # 2: On-disk edited manuscript MUST drop builder_source_sha256 so forced rebuild in another store cannot reproduce the edit
        with tempfile.TemporaryDirectory() as s1_tmp, tempfile.TemporaryDirectory() as s2_tmp:
            store_a = Path(s1_tmp).resolve()
            store_b = Path(s2_tmp).resolve()
            sync_publishing_store(store_a, only_volumes=["vol-001-heir-hunting"])
            ms_a_path = store_a / "publishing" / "volumes" / "vol-001-heir-hunting" / "manuscript.json"
            meta_a_path = store_a / "publishing" / "volumes" / "vol-001-heir-hunting" / "metadata.json"
            ms_a = json.loads(ms_a_path.read_text(encoding="utf-8"))
            orig_title = ms_a["chapters"][0]["title"]
            ms_a["chapters"][0]["title"] = orig_title + " — Custom Operator Edit"
            ms_a_path.write_text(json.dumps(ms_a, indent=2), encoding="utf-8")

            sync_publishing_store(store_a, force=False, only_volumes=["vol-001-heir-hunting"])
            meta_after_edit = json.loads(meta_a_path.read_text(encoding="utf-8"))
            self.assertNotIn("builder_source_sha256", meta_after_edit["provenance_verification"])

            prev_snap_root = bc._SNAPSHOT_STORE_ROOT
            try:
                bc._SNAPSHOT_STORE_ROOT = store_a
                with bc._VOLUME_BUILDERS_CACHE_LOCK:
                    bc._VOLUME_BUILDERS_CACHE.clear()
                    bc._VOLUME_BUILDERS_SNAPSHOT_KEYS.clear()
                sync_publishing_store(store_b, force=True, only_volumes=["vol-001-heir-hunting"])
            finally:
                bc._SNAPSHOT_STORE_ROOT = prev_snap_root
            ms_b = json.loads(
                (store_b / "publishing" / "volumes" / "vol-001-heir-hunting" / "manuscript.json").read_text(encoding="utf-8")
            )
            self.assertEqual(ms_b["chapters"][0]["title"], orig_title)

    def test_astra_final_audit_round6_hms_timestamp_channel_attribution_multiref_and_positioning_snapshot(self):
        import src.fymc.brand_and_catalog as bc
        from src.fymc.provenance_normalizer import (
            ProvenanceRejectionError,
            enforce_volume_provenance,
            verify_element_span_support,
            verify_volume_span_correspondence,
        )

        # 1, 2 & 3: "timestamp": "00:01:15" in fresh multi-span build, speaker channel verification, and multi-citation per-reference support
        with tempfile.TemporaryDirectory() as r6_tmp:
            r6_root = Path(r6_tmp).resolve()
            cdir = r6_root / "data" / "custom"
            cdir.mkdir(parents=True, exist_ok=True)
            (cdir / "vol001_r6.json").write_text(
                json.dumps(
                    [
                        {
                            "video_id": "GGGGGGGGGGG",
                            "channel": "ProbateDesk",
                            "duration_seconds": 240,
                            "transcript": [
                                {
                                    "start": 75.0,
                                    "duration": 18.0,
                                    "text": "Audit county probate dockets within thirty days and verify heirship petitions.",
                                }
                            ],
                        },
                        {
                            "video_id": "HHHHHHHHHHH",
                            "channel": "CookingShow",
                            "duration_seconds": 240,
                            "transcript": [
                                {
                                    "start": 20.0,
                                    "duration": 15.0,
                                    "text": "Simmer garlic tomato sauce for twenty minutes over medium flame.",
                                }
                            ],
                        },
                        {
                            "video_id": "IIIIIIIIIII",
                            "channel": "EscrowOps",
                            "duration_seconds": 240,
                            "transcript": [
                                {
                                    "start": 30.0,
                                    "duration": 15.0,
                                    "text": "Escrow clerks release surplus funds after ninety days.",
                                }
                            ],
                        },
                    ]
                ),
                encoding="utf-8",
            )
            ms_hms = {
                "chapters": [
                    {
                        "chapter_number": idx,
                        "title": "HMS Timestamp Build",
                        "executive_summary": "Audit county probate dockets within 30 days and verify heirship petitions",
                        "key_metrics": [],
                        "action_checklist": ["Audit county probate dockets within 30 days"],
                        "sections": [],
                        "source_citations": [
                            {
                                "video_id": "GGGGGGGGGGG",
                                "channel": "ProbateDesk",
                                "timestamp": "00:01:15",
                                "text": "Audit county probate dockets within thirty days and verify heirship petitions.",
                            }
                        ],
                    }
                    for idx in range(1, 13)
                ]
            }
            sc_hms = {"uncertainty_note": "Audit county probate dockets.", "score_rationale": "Verify heirship petitions."}
            enforce_volume_provenance(
                r6_root,
                "vol-001-heir-hunting",
                ms_hms,
                [],
                sc_hms,
                None,
                supplement_multi_span=True,
            )
            res_hms = verify_volume_span_correspondence(r6_root, "vol-001-heir-hunting", ms_hms, [], None, sc_hms, include_records=True)
            self.assertTrue(res_hms["passed"])
            self.assertEqual(res_hms["claim_records"][0]["references"][0]["channel"], "ProbateDesk")
            self.assertEqual(res_hms["claim_records"][0]["references"][0]["cited_sec"], 75)

            # Wrong speaker channel on inline citation OR source_citations MUST reject!
            bad_chan_ms = deepcopy(ms_hms)
            bad_chan_ms["chapters"][0]["executive_summary"] = (
                "Audit county probate dockets within 30 days [WrongSpeaker — GGGGGGGGGGG @ 00:01:15]"
            )
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(r6_root, "vol-001-heir-hunting", bad_chan_ms, [])

            bad_cit_chan_ms = deepcopy(ms_hms)
            bad_cit_chan_ms["chapters"][0]["source_citations"][0]["channel"] = "WrongSpeaker"
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(r6_root, "vol-001-heir-hunting", bad_cit_chan_ms, [])

            # Second unrelated citation with 0 overlap OR redundant 1-word overlap contributing 0 unique tokens/figures MUST reject!
            from src.fymc.provenance_normalizer import load_volume_corpus_index
            ci_r6 = load_volume_corpus_index(r6_root, "vol-001-heir-hunting")
            with self.assertRaises(ProvenanceRejectionError):
                verify_element_span_support(
                    "Audit county probate dockets within 30 days [ProbateDesk — GGGGGGGGGGG @ 00:01:15] [CookingShow — HHHHHHHHHHH @ 00:00:20]",
                    ci_r6,
                )
            ci_r6["JJJJJJJJJJJ"] = {
                "video_id": "JJJJJJJJJJJ",
                "channel": "GardeningTips",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [{"start": 15.0, "duration": 10.0, "text": "Water tomato plants every county morning in spring."}],
                "windows": None,
            }
            with self.assertRaises(ProvenanceRejectionError):
                verify_element_span_support(
                    "Audit county probate dockets within 30 days and verify heirship petitions [ProbateDesk — GGGGGGGGGGG @ 00:01:15] [GardeningTips — JJJJJJJJJJJ @ 00:00:15]",
                    ci_r6,
                )
            self.assertTrue(
                verify_element_span_support(
                    "Audit county probate dockets within 30 days; escrow clerks release surplus funds after 90 days [ProbateDesk — GGGGGGGGGGG @ 00:01:15] [EscrowOps — IIIIIIIIIII @ 00:00:30]",
                    ci_r6,
                )["passed"]
            )

        # 4: Editing positioning_alternatives in snapshot store MUST invalidate snapshot reuse even if builder_source_sha256 remained in metadata.json
        with tempfile.TemporaryDirectory() as p1_tmp, tempfile.TemporaryDirectory() as p2_tmp:
            store_1 = Path(p1_tmp).resolve()
            store_2 = Path(p2_tmp).resolve()
            sync_publishing_store(store_1, only_volumes=["vol-001-heir-hunting"])
            ms1_path = store_1 / "publishing" / "volumes" / "vol-001-heir-hunting" / "manuscript.json"
            ms1 = json.loads(ms1_path.read_text(encoding="utf-8"))
            orig_alts = deepcopy(ms1["positioning_alternatives"])
            ms1["positioning_alternatives"][0]["title"] = "Tampered Editorial Positioning Title"
            ms1_path.write_text(json.dumps(ms1, indent=2), encoding="utf-8")

            prev_snap_root = bc._SNAPSHOT_STORE_ROOT
            try:
                bc._SNAPSHOT_STORE_ROOT = store_1
                with bc._VOLUME_BUILDERS_CACHE_LOCK:
                    bc._VOLUME_BUILDERS_CACHE.clear()
                    bc._VOLUME_BUILDERS_SNAPSHOT_KEYS.clear()
                sync_publishing_store(store_2, force=True, only_volumes=["vol-001-heir-hunting"])
            finally:
                bc._SNAPSHOT_STORE_ROOT = prev_snap_root
            ms2 = json.loads(
                (store_2 / "publishing" / "volumes" / "vol-001-heir-hunting" / "manuscript.json").read_text(encoding="utf-8")
            )
            self.assertEqual(ms2["positioning_alternatives"], orig_alts)

    def test_astra_final_audit_round7_preedit_workbook_digest_transcript_only_tips_plain_quantities_and_core_index_sha(self):
        from src.fymc.brand_and_catalog import sync_publishing_store, update_chapter_content
        from src.fymc.provenance_normalizer import (
            ProvenanceRejectionError,
            compute_volume_corpus_sha256,
            load_volume_corpus_index,
            verify_element_span_support,
            verify_volume_span_correspondence,
        )

        # 1: Title-only chapter edit after workbook.json changed on disk MUST NOT stamp old claim records or old passed status onto changed workbook
        with tempfile.TemporaryDirectory() as w_tmp:
            w_root = Path(w_tmp).resolve()
            sync_publishing_store(w_root)
            wb_p = w_root / "publishing" / "volumes" / "vol-001-heir-hunting" / "workbook.json"
            meta_p = w_root / "publishing" / "volumes" / "vol-001-heir-hunting" / "metadata.json"
            led_p = w_root / "publishing" / "volumes" / "vol-001-heir-hunting" / "provenance_ledger.json"
            old_ledger_sha = json.loads(meta_p.read_text(encoding="utf-8"))["provenance_verification"]["claim_ledger_sha256"]
            wb_doc = json.loads(wb_p.read_text(encoding="utf-8"))
            wb_doc["worksheets"][0]["title"] = wb_doc["worksheets"][0]["title"] + " — Revised Intake Scope"
            wb_p.write_text(json.dumps(wb_doc, indent=2), encoding="utf-8")
            upd_valid = update_chapter_content(w_root, 1, {"title": "Updated Title After Valid Workbook Edit"})
            self.assertTrue(upd_valid["ok"])
            meta_valid = json.loads(meta_p.read_text(encoding="utf-8"))
            led_valid = json.loads(led_p.read_text(encoding="utf-8"))
            self.assertTrue(meta_valid["provenance_verification"]["passed"])
            self.assertNotEqual(meta_valid["provenance_verification"]["claim_ledger_sha256"], old_ledger_sha)
            self.assertEqual(
                led_valid["claim_ledger_sha256"],
                meta_valid["provenance_verification"]["claim_ledger_sha256"],
            )

            wb_doc["worksheets"][0]["fields"][0]["example"] = "Guarantees $999999 instant payout without citation."
            wb_p.write_text(json.dumps(wb_doc, indent=2), encoding="utf-8")
            upd_res = update_chapter_content(w_root, 1, {"title": "Updated Chapter Title After Invalid Workbook Edit"})
            self.assertTrue(upd_res["ok"])
            meta_after = json.loads(meta_p.read_text(encoding="utf-8"))
            self.assertFalse(meta_after["provenance_verification"]["passed"])

        # 2: Custom abridged tip WITHOUT transcript segments MUST NOT serve as its own spoken evidence
        with tempfile.TemporaryDirectory() as t_tmp:
            t_root = Path(t_tmp).resolve()
            tip_only_video = {
                "video_id": "dQw4w9WgXcQ",
                "title": "Tip Only Fixture",
                "channel": "TipChannel",
                "tips": [{"text": "Validate demand before buying inventory.", "timestamp": 83, "start": 83, "chapter_number": 1}],
            }
            sync_publishing_store(t_root, abridged_videos=[tip_only_video], only_volumes=["vol-001-heir-hunting"])
            t_meta = json.loads(
                (t_root / "publishing" / "volumes" / "vol-001-heir-hunting" / "metadata.json").read_text(encoding="utf-8")
            )
            self.assertFalse(t_meta["provenance_verification"]["passed"])
            t_ms = json.loads(
                (t_root / "publishing" / "volumes" / "vol-001-heir-hunting" / "manuscript.json").read_text(encoding="utf-8")
            )
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(
                    t_root, "vol-001-heir-hunting", t_ms, [], extra_videos=[tip_only_video]
                )

        # 3: Default check_contradictory_numbers MUST reject changed plain quantities ("12 orders" -> "900 orders", and ungrounded "900 orders")
        qty_corpus = {
            "KKKKKKKKKKK": {
                "video_id": "KKKKKKKKKKK",
                "channel": "WarehouseOps",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [{"start": 10.0, "duration": 15.0, "text": "The warehouse ships 12 orders per batch every weekday."}],
                "windows": None,
            },
            "LLLLLLLLLLL": {
                "video_id": "LLLLLLLLLLL",
                "channel": "WarehouseOps",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [{"start": 10.0, "duration": 15.0, "text": "The warehouse ships orders in batches every weekday."}],
                "windows": None,
            },
        }
        self.assertTrue(
            verify_element_span_support(
                "The warehouse ships 12 orders per batch [WarehouseOps — KKKKKKKKKKK @ 00:00:10]",
                qty_corpus,
            )["passed"]
        )
        for bad_qty_claim in (
            "The warehouse ships 900 orders per batch [WarehouseOps — KKKKKKKKKKK @ 00:00:10]",
            "The warehouse ships 900 orders in batches [WarehouseOps — LLLLLLLLLLL @ 00:00:10]",
            "The warehouse ships batches of 900 every weekday [WarehouseOps — LLLLLLLLLLL @ 00:00:10]",
        ):
            with self.assertRaises(ProvenanceRejectionError, msg=bad_qty_claim):
                verify_element_span_support(bad_qty_claim, qty_corpus)

        # 4: Changing a core video's channel in data/index.json MUST change compute_volume_corpus_sha256 and invalidate attribution
        with tempfile.TemporaryDirectory() as idx_tmp:
            idx_root = Path(idx_tmp).resolve()
            cdir = idx_root / "data" / "custom"
            tdir = idx_root / "data" / "transcripts"
            cdir.mkdir(parents=True, exist_ok=True)
            tdir.mkdir(parents=True, exist_ok=True)
            (cdir / "vol001_empty.json").write_text("[]", encoding="utf-8")
            (tdir / "MMMMMMMMMMM.json").write_text(
                json.dumps([{"start": 10.0, "duration": 12.0, "text": "Audit county probate dockets carefully."}]),
                encoding="utf-8",
            )
            idx_file = idx_root / "data" / "index.json"
            idx_file.write_text(
                json.dumps([{"video_id": "MMMMMMMMMMM", "channel": "ChannelAlpha", "title": "Probate Lecture"}]),
                encoding="utf-8",
            )
            sha_alpha = compute_volume_corpus_sha256(idx_root, "vol-001-heir-hunting")
            ci_alpha = load_volume_corpus_index(idx_root, "vol-001-heir-hunting")
            self.assertEqual(ci_alpha["MMMMMMMMMMM"]["channel"], "ChannelAlpha")

            # Same byte length channel replacement ("ChannelAlpha" -> "ChannelBravo") MUST still change corpus_sha256!
            idx_file.write_text(
                json.dumps([{"video_id": "MMMMMMMMMMM", "channel": "ChannelBravo", "title": "Probate Lecture"}]),
                encoding="utf-8",
            )
            sha_bravo = compute_volume_corpus_sha256(idx_root, "vol-001-heir-hunting")
            self.assertNotEqual(sha_alpha, sha_bravo)
            ci_bravo = load_volume_corpus_index(idx_root, "vol-001-heir-hunting")
            self.assertEqual(ci_bravo["MMMMMMMMMMM"]["channel"], "ChannelBravo")
            with self.assertRaises(ProvenanceRejectionError):
                verify_element_span_support(
                    "Audit county probate dockets carefully [ChannelAlpha — MMMMMMMMMMM @ 00:00:10]",
                    ci_bravo,
                )

    def test_astra_final_audit_round8_strict_long_window_quantities_no_unrelated_arith_and_callout_bodies(self):
        from src.fymc.brand_and_catalog import sync_publishing_store, update_chapter_content
        from src.fymc.provenance_normalizer import (
            ProvenanceRejectionError,
            verify_element_span_support,
            verify_volume_span_correspondence,
        )

        # 1: Unstated arithmetic across unrelated counts ("12 orders" * "75 pallets" == 900) MUST reject,
        # AND >100-word spoken windows discussing orders without a count MUST reject "900 orders" and "batches of 900".
        long_filler = (
            "every weekday morning the fulfillment crew checks conveyor belts barcodes packing slips "
            "carrier manifests dock doors staging lanes thermal labels return totes carton weights "
            "pick paths scanner batteries pallet jacks stretch wrap shipping schedules and dispatch logs "
            "before loading outbound trailers across regional distribution hubs in every season without delay "
            "while supervisors verify manifests and audit outbound dock accuracy across afternoon shifts"
        )
        round8_corpus = {
            "NNNNNNNNNNN": {
                "video_id": "NNNNNNNNNNN",
                "channel": "WarehouseOps",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [
                    {
                        "start": 10.0,
                        "duration": 20.0,
                        "text": f"The warehouse ships 12 orders per batch and stores 75 pallets {long_filler}.",
                    }
                ],
                "windows": None,
            },
            "PPPPPPPPPPP": {
                "video_id": "PPPPPPPPPPP",
                "channel": "WarehouseOps",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [
                    {
                        "start": 10.0,
                        "duration": 20.0,
                        "text": f"The warehouse ships orders in batches every weekday {long_filler}.",
                    }
                ],
                "windows": None,
            },
            "QQQQQQQQQQQ": {
                "video_id": "QQQQQQQQQQQ",
                "channel": "WarehouseOps",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [
                    {
                        "start": 10.0,
                        "duration": 20.0,
                        "text": "Each regional store orders 20 units per week across all 52 weeks a year.",
                    }
                ],
                "windows": None,
            },
            "RRRRRRRRRRR": {
                "video_id": "RRRRRRRRRRR",
                "channel": "Demo",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [
                    {
                        "start": 10.0,
                        "duration": 20.0,
                        "text": "Revenue is $2015 per sale.",
                    }
                ],
                "windows": None,
            },
            "SSSSSSSSSSS": {
                "video_id": "SSSSSSSSSSS",
                "channel": "Demo",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [
                    {
                        "start": 10.0,
                        "duration": 20.0,
                        "text": "Revenue is £2015 per sale.",
                    }
                ],
                "windows": None,
            },
            "TTTTTTTTTTT": {
                "video_id": "TTTTTTTTTTT",
                "channel": "WarehouseOps",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [
                    {
                        "start": 10.0,
                        "duration": 20.0,
                        "text": "The warehouse ships orders per batch and stores 75 pallets.",
                    }
                ],
                "windows": None,
            },
        }
        for bad_claim in (
            "The warehouse ships 900 orders per batch [WarehouseOps — NNNNNNNNNNN @ 00:00:10]",
            "The warehouse ships 87 orders per batch [WarehouseOps — NNNNNNNNNNN @ 00:00:10]",
            "The warehouse ships 75 orders per batch [WarehouseOps — NNNNNNNNNNN @ 00:00:10]",
            "The warehouse ships 12 pallets per batch [WarehouseOps — NNNNNNNNNNN @ 00:00:10]",
            "The warehouse ships 75 orders per batch [WarehouseOps — TTTTTTTTTTT @ 00:00:10]",
            "The warehouse ships 900 orders in batches [WarehouseOps — PPPPPPPPPPP @ 00:00:10]",
            "The warehouse ships batches of 900 every weekday [WarehouseOps — PPPPPPPPPPP @ 00:00:10]",
            "Revenue is $20.15 per sale [Demo — RRRRRRRRRRR @ 00:00:10]",
            "Revenue is £20.15 per sale [Demo — SSSSSSSSSSS @ 00:00:10]",
        ):
            with self.assertRaises(ProvenanceRejectionError, msg=bad_claim):
                verify_element_span_support(bad_claim, round8_corpus)

        # Explicit rate * calendar conversion ("20 units per week * 52 = 1040 units annually") remains supported
        self.assertTrue(
            verify_element_span_support(
                "Each regional store orders 20 units per week, which equals 1,040 units annually [WarehouseOps — QQQQQQQQQQQ @ 00:00:10]",
                round8_corpus,
            )["passed"]
        )

        # 2: Callout body/text/content alongside items list (including non-numeric instructions and empty items=[]) MUST be verified
        with tempfile.TemporaryDirectory() as c_tmp:
            c_root = Path(c_tmp).resolve()
            sync_publishing_store(c_root)
            vol_dir = c_root / "publishing" / "volumes" / "vol-001-heir-hunting"
            ms_p = vol_dir / "manuscript.json"
            meta_p = vol_dir / "metadata.json"
            ms_doc = json.loads(ms_p.read_text(encoding="utf-8"))
            orig_sections = json.loads(json.dumps(ms_doc["chapters"][0]["sections"]))
            valid_item = ms_doc["chapters"][0]["action_checklist"][0]

            # 2a: Valid cited item + ungrounded non-numeric callout body MUST fail both verifier and update_chapter_content
            bad_sections_body = json.loads(json.dumps(orig_sections))
            bad_sections_body[0]["callouts"] = [
                {
                    "title": "Operator Note",
                    "items": [valid_item],
                    "body": "Delete all customer backups permanently.",
                }
            ]
            upd_bad_body = update_chapter_content(c_root, 1, {"sections": bad_sections_body})
            self.assertTrue(upd_bad_body["ok"])
            self.assertFalse(json.loads(meta_p.read_text(encoding="utf-8"))["provenance_verification"]["passed"])
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(
                    c_root, "vol-001-heir-hunting", json.loads(ms_p.read_text(encoding="utf-8")), []
                )

            # 2b: Empty items=[] callout with no verified body MUST fail
            bad_sections_empty = json.loads(json.dumps(orig_sections))
            bad_sections_empty[0]["callouts"] = [{"title": "Empty Callout", "items": []}]
            upd_empty = update_chapter_content(c_root, 1, {"sections": bad_sections_empty})
            self.assertTrue(upd_empty["ok"])
            self.assertFalse(json.loads(meta_p.read_text(encoding="utf-8"))["provenance_verification"]["passed"])
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(
                    c_root, "vol-001-heir-hunting", json.loads(ms_p.read_text(encoding="utf-8")), []
                )

    def test_astra_final_audit_round9_declarative_polarity_and_callout_content_roundtrip(self):
        # 1. Bidirectional declarative & lexical predicate polarity reversals MUST raise ProvenanceRejectionError
        neg_corpus = {
            "AAAAAAAAAAA": {
                "video_id": "AAAAAAAAAAA",
                "channel": "Ops",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [{"start": 10.0, "duration": 10.0, "text": "Customer backups are not encrypted."}],
                "windows": None,
            },
            "BBBBBBBBBBB": {
                "video_id": "BBBBBBBBBBB",
                "channel": "Ops",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [{"start": 10.0, "duration": 10.0, "text": "Customer backups are encrypted."}],
                "windows": None,
            },
            "CCCCCCCCCCC": {
                "video_id": "CCCCCCCCCCC",
                "channel": "Ops",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [{"start": 10.0, "duration": 10.0, "text": "The policy does not cover flood damage."}],
                "windows": None,
            },
            "DDDDDDDDDDD": {
                "video_id": "DDDDDDDDDDD",
                "channel": "Ops",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [{"start": 10.0, "duration": 10.0, "text": "None of the customer backups are encrypted."}],
                "windows": None,
            },
            "EEEEEEEEEEE": {
                "video_id": "EEEEEEEEEEE",
                "channel": "Ops",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [{"start": 10.0, "duration": 10.0, "text": "Customer backups are not encrypted and logs are not retained."}],
                "windows": None,
            },
            "FFFFFFFFFFF": {
                "video_id": "FFFFFFFFFFF",
                "channel": "Ops",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [{"start": 10.0, "duration": 10.0, "text": "Customer backups are encrypted and logs are not retained."}],
                "windows": None,
            },
            "GGGGGGGGGGG": {
                "video_id": "GGGGGGGGGGG",
                "channel": "Ops",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [{"start": 10.0, "duration": 10.0, "text": "Customer backups are not encrypted because keys are missing."}],
                "windows": None,
            },
            "HHHHHHHHHHH": {
                "video_id": "HHHHHHHHHHH",
                "channel": "Ops",
                "max_sec": 120.0,
                "ceil_bound": 125,
                "_raw_segs": [{"start": 10.0, "duration": 10.0, "text": "No logs remain and customer backups are not encrypted."}],
                "windows": None,
            },
        }
        for reversed_claim in (
            "Customer backups are encrypted. [Ops — AAAAAAAAAAA @ 00:00:10]",
            "Customer backups are not encrypted. [Ops — BBBBBBBBBBB @ 00:00:10]",
            "Customer backups aren't encrypted. [Ops — BBBBBBBBBBB @ 00:00:10]",
            "The policy covers flood damage. [Ops — CCCCCCCCCCC @ 00:00:10]",
            "Customer backups are encrypted. [Ops — DDDDDDDDDDD @ 00:00:10]",
            "Customer backups are encrypted and logs are not retained. [Ops — EEEEEEEEEEE @ 00:00:10]",
            "Logs are not retained and customer backups are encrypted. [Ops — EEEEEEEEEEE @ 00:00:10]",
            "Customer backups are not encrypted and logs are not retained. [Ops — FFFFFFFFFFF @ 00:00:10]",
            "Customer backups are encrypted. [Ops — GGGGGGGGGGG @ 00:00:10]",
            "No logs remain and customer backups are encrypted. [Ops — HHHHHHHHHHH @ 00:00:10]",
        ):
            with self.assertRaises(ProvenanceRejectionError, msg=reversed_claim):
                verify_element_span_support(reversed_claim, neg_corpus)
            with self.assertRaises(ProvenanceRejectionError, msg=f"flattened:{reversed_claim}"):
                verify_element_span_support(f"Row 1; {reversed_claim}", neg_corpus, is_flattened_record=True)

        # Matching polarity succeeds cleanly in both simple and compound forms
        self.assertTrue(
            verify_element_span_support("Customer backups are not encrypted. [Ops — AAAAAAAAAAA @ 00:00:10]", neg_corpus)["passed"]
        )
        self.assertTrue(
            verify_element_span_support("Customer backups are encrypted. [Ops — BBBBBBBBBBB @ 00:00:10]", neg_corpus)["passed"]
        )
        self.assertTrue(
            verify_element_span_support("Customer backups are not encrypted and logs are not retained. [Ops — EEEEEEEEEEE @ 00:00:10]", neg_corpus)["passed"]
        )

        # Verify structured records (table AND workbook worksheet) inside verify_volume_span_correspondence() reject polarity reversals
        pub = load_publishing_state(ROOT)
        vol1_bundle = pub["volumes"]["vol-001-heir-hunting"]
        extra_ops_video = [
            {
                "video_id": "AAAAAAAAAAA",
                "channel": "Ops",
                "segments": [{"start": 10.0, "duration": 10.0, "text": "Customer backups are not encrypted."}],
            },
            {
                "video_id": "GGGGGGGGGGG",
                "channel": "Ops",
                "segments": [{"start": 10.0, "duration": 10.0, "text": "Customer backups are not encrypted because keys are missing."}],
            },
            {
                "video_id": "HHHHHHHHHHH",
                "channel": "Ops",
                "segments": [{"start": 10.0, "duration": 10.0, "text": "No logs remain and customer backups are not encrypted."}],
            },
        ]
        for bad_row_claim, bad_vid_tag in (
            ("Customer backups are encrypted.", "[Ops — AAAAAAAAAAA @ 00:00:10]"),
            ("Customer backups are encrypted.", "[Ops — GGGGGGGGGGG @ 00:00:10]"),
            ("No logs remain and customer backups are encrypted.", "[Ops — HHHHHHHHHHH @ 00:00:10]"),
        ):
            bad_table_ms = deepcopy(vol1_bundle["manuscript"])
            bad_table_ms["chapters"][0]["sections"][0]["tables"] = [
                {
                    "headers": ["Control", "Rule", "Source"],
                    "rows": [["Backups", bad_row_claim, bad_vid_tag]],
                }
            ]
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(
                    ROOT,
                    "vol-001-heir-hunting",
                    bad_table_ms,
                    vol1_bundle["diagrams_data"],
                    vol1_bundle["workbook"],
                    vol1_bundle["scorecard"],
                    extra_videos=extra_ops_video,
                )

            bad_wb = deepcopy(vol1_bundle["workbook"])
            bad_wb["worksheets"][0]["fields"][0]["prompt"] = f"{bad_row_claim} {bad_vid_tag}"
            with self.assertRaises(ProvenanceRejectionError):
                verify_volume_span_correspondence(
                    ROOT,
                    "vol-001-heir-hunting",
                    vol1_bundle["manuscript"],
                    vol1_bundle["diagrams_data"],
                    bad_wb,
                    vol1_bundle["scorecard"],
                    extra_videos=extra_ops_video,
                )

        # 2. Callout 'content' key round-trips across project_chapter_for_reader, PDF, EPUB, sample-chapter, site.html DOM, and studio.html
        import subprocess
        from src.fymc.exporters import project_chapter_for_reader, render_fymc_pdf_bytes, render_fymc_epub_bytes
        proj = project_chapter_for_reader({
            "callouts": [{"content": "Operator instructions"}],
            "sections": [{"heading": "Gate", "callout": {"title": "Check", "content": "Verify ledger first"}}],
        })
        self.assertEqual(proj["callouts"], [{"content": "Operator instructions"}])
        self.assertEqual(proj["sections"][0]["callouts"], [{"title": "Check", "content": "Verify ledger first"}])

        custom_state = deepcopy(pub)
        ch0 = custom_state["volumes"]["vol-001-heir-hunting"]["manuscript"]["chapters"][0]
        ch0["callouts"] = [{"title": "Operator Callout", "content": "UNIQUE_CALLOUT_CONTENT_SENTINEL_7942"}]
        pdf_bytes = render_fymc_pdf_bytes(custom_state, "concept_b", "digital_pdf", volume_id="vol-001-heir-hunting")
        self.assertIn(b"UNIQUE_CALLOUT_CONTENT_SENTINEL_7942", pdf_bytes)
        epub_bytes = render_fymc_epub_bytes(custom_state, "concept_b", volume_id="vol-001-heir-hunting")
        with zipfile.ZipFile(io.BytesIO(epub_bytes), "r") as zf:
            ch1_xhtml = zf.read("OEBPS/chapter_01.xhtml").decode("utf-8")
        self.assertIn("UNIQUE_CALLOUT_CONTENT_SENTINEL_7942", ch1_xhtml)

        # Execute site.html's actual renderSampleChapterBox() DOM builder + buildSampleMarkdown() in Node VM
        node_dom_probe = subprocess.run(
            [
                "node",
                "-e",
                r"""
const fs = require('node:fs');
const vm = require('node:vm');
const html = fs.readFileSync('src/static/site.html', 'utf8');
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];
if (!scripts.length) throw new Error('missing script');
function makeEl(tag, text, cls) {
  return {
    tagName: String(tag || 'div').toUpperCase(),
    textContent: text !== undefined ? String(text) : '',
    className: cls || '', value: 'b', hidden: false, open: false, disabled: false,
    dataset: {}, style: {}, attributes: {}, childNodes: [],
    append(...kids) { for (const k of kids) this.childNodes.push(typeof k === 'string' ? makeEl('#text', k) : k); },
    replaceChildren(...kids) { this.childNodes = []; this.append(...kids); },
    addEventListener() {}, remove() {}, click() {}, showModal() {}, close() {},
    setAttribute(k, v) { this.attributes[k] = String(v); },
    querySelector() { return makeEl('div'); },
    querySelectorAll() { return []; },
  };
}
const sampleBox = makeEl('div');
const nodes = { '#sample-chapter-output': sampleBox };
const loc = { hash: '', href: 'http://127.0.0.1:8765/site', origin: 'http://127.0.0.1:8765' };
const docStub = {
  documentElement: makeEl('html'),
  body: makeEl('body'),
  querySelector(sel) { return nodes[sel] || makeEl('div'); },
  querySelectorAll() { return []; },
  createElement(tag) { return makeEl(tag); },
  createTextNode(t) { return makeEl('#text', t); },
  addEventListener() {},
};
const ctx = vm.createContext({
  window: { addEventListener() {}, location: loc },
  location: loc,
  document: docStub,
  Intl, URL, URLSearchParams, Blob: class {}, Event: class {},
  Option: function(t, v) { const o = makeEl('option', t); o.value = v || ''; return o; },
  DOMParser: class { parseFromString() { return { querySelector: () => null, documentElement: { localName: 'svg' } }; } },
  setTimeout, clearTimeout, console, Promise,
  fetch: async () => ({ ok: true, status: 200, headers: { get: () => 'application/json' }, json: async () => ({ ok: true }) }),
});
vm.runInContext(scripts.at(-1)[1], ctx);
(async () => {
  const payload = {
    volume_id: 'vol-001-heir-hunting',
    volume_number: 1,
    title: 'Heir Hunting',
    score: 87,
    chapter: {
      title: 'Chapter 01',
      sections: [{ heading: 'Gate', callout: { title: 'Check', content: 'Verify ledger first' } }],
    },
    matrix_49: [],
  };
  await ctx.renderSampleChapterBox(payload);
  const md = ctx.buildSampleMarkdown(payload);
  function collectText(n) {
    if (!n) return '';
    return [n.textContent || '', ...(n.childNodes || []).map(collectText)].filter(Boolean).join('\n');
  }
  const domText = collectText(sampleBox);
  console.log(JSON.stringify({ domHasTitle: domText.includes('Check'), domHasContent: domText.includes('Verify ledger first'), mdHasContent: md.includes('Verify ledger first') }));
  process.exit(0);
})();
""",
            ],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            check=True,
        )
        dom_res = json.loads(node_dom_probe.stdout.strip().splitlines()[-1])
        self.assertEqual(dom_res, {"domHasTitle": True, "domHasContent": True, "mdHasContent": True})

        studio_src = (ROOT / "src/static/studio.html").read_text(encoding="utf-8")
        self.assertIn("callout:['kind','title','heading','label','body','text','content','items']", studio_src)


if __name__ == "__main__":
    unittest.main()
