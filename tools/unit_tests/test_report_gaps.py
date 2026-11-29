"""Synthetic regressions for the read-only gap work list."""
import json
import tempfile
import unittest
from pathlib import Path

import report_gaps


class ReportGapTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.old_root = report_gaps.ROOT
        report_gaps.ROOT = self.root
        self.addCleanup(setattr, report_gaps, "ROOT", self.old_root)
        (self.root / "drafts/reports").mkdir(parents=True)
        self.path = "drafts/reports/Synthetic_28 NOV 2026.md"
        (self.root / self.path).write_text(
            "# Synthetic\n\n> [!IMPORTANT]\n> RESEARCH DRAFT — EXTERNAL VERIFICATION PENDING\n>\n"
            "> **Templated advisory summary.** Generic.\n", encoding="utf-8")
        self.r = {"id": "synthetic", "path": self.path}

    def codes(self, tier="intelligence", ver=None):
        return [g["code"] for g in report_gaps.report_gaps(self.r, ver or {}, [], tier)]

    def test_bare_draft_lists_every_release_gap(self):
        codes = self.codes()
        for code in ("LEGACY_SHAPE", "COMPANIONS", "TEMPLATED", "COVERAGE", "ATTEMPT_LOG", "GATES", "APPROVAL", "PROMOTION"):
            self.assertIn(code, codes)
        self.assertNotIn("TESTS", codes)

    def test_detection_tier_adds_tests(self):
        self.assertIn("TESTS", self.codes("detection"))

    def test_stale_assessment_detected(self):
        d = self.root / "validation/synthetic"
        d.mkdir(parents=True)
        (d / "coverage-assessment.json").write_text(json.dumps({"report_blob": "0" * 40}), encoding="utf-8")
        codes = self.codes()
        self.assertIn("COVERAGE_STALE", codes)
        self.assertNotIn("COVERAGE", codes)

    def test_every_code_has_a_fix_step(self):
        for title, fix in report_gaps.STEPS.values():
            self.assertTrue(title and fix)


if __name__ == "__main__":
    unittest.main()
