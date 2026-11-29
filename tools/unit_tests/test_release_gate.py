"""Benign synthetic metadata regressions, not report or KQL verification."""
import copy
import tempfile
import unittest
from pathlib import Path
from release_gate import GATES, attempts_documented, review_approved


class ReleaseGateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "review.json").write_text("{}")
        self.report = {"id": "synthetic-report", "blob": "a" * 40}
        self.time = "2026-11-29T05:00:00Z"
        self.v = {"review_tier": "INTELLIGENCE REVIEWED", "revision_hash_verified": self.report["blob"],
                  "last_verified_utc": self.time, "gates": dict.fromkeys(GATES, "PASS"),
                  "check_attempts": [{"check": "KQL parser", "status": "NOT EXECUTED", "attempted_at_utc": self.time,
                                      "method": "local runtime capability check", "result": "parser unavailable",
                                      "blocker": "not installed", "next_action": "retry if available"}]}
        self.a = {"report_id": self.report["id"], "approved_revision_hash": self.report["blob"],
                  "tier": self.v["review_tier"], "approved_at_utc": self.time, "approver": "synthetic reviewer",
                  "approver_note": "synthetic only", "reviewed_commit_sha": "b" * 40, "evidence_paths": ["review.json"]}

    def approved(self, minimum="INTELLIGENCE REVIEWED"):
        return review_approved(self.root, self.report, self.v, [self.a], minimum)

    def test_unavailable_optional_check_can_pass_intelligence_metadata(self):
        self.assertTrue(self.approved())

    def test_no_approval(self):
        self.assertFalse(review_approved(self.root, self.report, self.v, []))

    def test_stale_revision(self):
        self.a["approved_revision_hash"] = "c" * 40
        self.assertFalse(self.approved())

    def test_gate_failure(self):
        self.v["gates"]["intelligence"] = "FAIL"
        self.assertFalse(self.approved())

    def test_missing_attempt_log(self):
        del self.v["check_attempts"]
        self.assertFalse(self.approved())

    def test_missing_blocker(self):
        del self.v["check_attempts"][0]["blocker"]
        self.assertFalse(self.approved())

    def test_missing_evidence(self):
        self.a["evidence_paths"] = ["missing.json"]
        self.assertFalse(self.approved())

    def test_wrong_tier(self):
        self.a["tier"] = "DETECTION VALIDATED"
        self.assertFalse(self.approved())

    def test_intelligence_does_not_qualify_as_detection(self):
        self.assertFalse(self.approved("DETECTION VALIDATED"))

    def test_detection_tier_metadata_approval(self):
        self.v["review_tier"] = self.a["tier"] = "DETECTION VALIDATED"
        self.assertTrue(self.approved("DETECTION VALIDATED"))  # Actual execution remains a separate checker condition.

    def test_naive_timestamp_rejected(self):
        self.a["approved_at_utc"] = "2026-11-29T05:00:00"
        self.assertFalse(self.approved())

    def test_outside_evidence_rejected(self):
        self.a["evidence_paths"] = ["../outside.json"]
        self.assertFalse(self.approved())

    def test_attempt_nonapplicable_needs_reason(self):
        e = copy.deepcopy(self.v["check_attempts"][0])
        e["status"] = "NOT APPLICABLE"
        e["result"] = ""
        self.assertFalse(attempts_documented([e]))


if __name__ == "__main__":
    unittest.main()
