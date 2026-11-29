"""Synthetic regressions: editorial fixes to legacy reports stay OPEN, never upgrade."""
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from check_detection_coverage import audit
from fix_table_citations import fix_markdown


def blob(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


class LegacyRevisionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for d in ("validation", "state", "drafts/reports", "reports"):
            (self.root / d).mkdir(parents=True, exist_ok=True)
        self.path = "drafts/reports/Synthetic_28 NOV 2026.md"
        self.write_report(b"# original\n")
        self.baseline_blob = blob(b"# original\n")
        self.save("validation/detection-remediation-baseline.json",
                  {"entries": [{"id": "synthetic", "path": self.path, "blob": self.baseline_blob}]})
        self.verification = {"report_id": "synthetic"}
        self.save("state/approvals.json", {"entries": []})

    def save(self, rel, data):
        (self.root / rel).write_text(json.dumps(data), encoding="utf-8")

    def write_report(self, data, path=None):
        path = path or self.path
        (self.root / path).write_bytes(data)
        self.save("validation/report-inventory.json",
                  {"report_inventory": [{"id": "synthetic", "path": path, "blob": blob(data)}]})

    def run_audit(self):
        self.save("state/verification.json", {"entries": [self.verification]})
        return audit(self.root)

    def test_unchanged_legacy_is_backlog(self):
        errors, backlog, _ = self.run_audit()
        self.assertEqual((errors, backlog), ([], ["synthetic"]))

    def test_editorial_revision_stays_backlog(self):
        self.write_report(b"# original, typo fixed\n")
        errors, backlog, _ = self.run_audit()
        self.assertEqual((errors, backlog), ([], ["synthetic"]))

    def test_revision_cannot_claim_tier_without_approval(self):
        self.write_report(b"# original, typo fixed\n")
        self.verification["review_tier"] = "INTELLIGENCE REVIEWED"
        errors, _, _ = self.run_audit()
        self.assertEqual(len(errors), 1)

    def test_promotion_still_requires_assessment(self):
        self.write_report(b"# original\n", "reports/Synthetic_28 NOV 2026.md")
        errors, backlog, _ = self.run_audit()
        self.assertEqual(backlog, [])
        self.assertIn("no coverage assessment", errors[0])


class TableCitationTests(unittest.TestCase):
    def test_spilled_citation_moves_below_table(self):
        md = "| A | B |\n| --- | --- |\n| 1 | 2 |\n| 3 | 4 | [E01](https://example.org/x)\n\nNext"
        fixed, n = fix_markdown(md)
        self.assertEqual(n, 1)
        self.assertEqual(fixed, "| A | B |\n| --- | --- |\n| 1 | 2 |\n| 3 | 4 |\n\nSource: [E01](https://example.org/x)\n\nNext")

    def test_well_formed_table_untouched(self):
        md = "| A | B |\n| --- | --- |\n| `a|b` | [E01](https://example.org/x) |\n"
        self.assertEqual(fix_markdown(md), (md, 0))


if __name__ == "__main__":
    unittest.main()
