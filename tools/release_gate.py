"""Metadata checks for tier-specific approval; never certify evidence authenticity."""
from datetime import datetime
from pathlib import Path

TIERS = ("INTELLIGENCE REVIEWED", "DETECTION VALIDATED", "ENVIRONMENT VALIDATED", "PRODUCTION READY")
GATES = ("intelligence", "detection", "validation", "documentation", "operational")
ATTEMPT_STATES = {"PASS", "FAIL", "PARTIAL", "NOT EXECUTED", "NOT APPLICABLE"}


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def timestamp(value):
    try:
        return isinstance(value, str) and datetime.fromisoformat(value.replace("Z", "+00:00")).utcoffset() is not None
    except (ValueError, TypeError):
        return False


def attempts_documented(entries):
    if not isinstance(entries, list) or not entries:
        return False
    for e in entries:
        if not isinstance(e, dict) or e.get("status") not in ATTEMPT_STATES:
            return False
        if not timestamp(e.get("attempted_at_utc")) or not all(nonempty(e.get(k)) for k in ("check", "method", "result")):
            return False
        if e["status"] in {"PARTIAL", "NOT EXECUTED"} and not all(nonempty(e.get(k)) for k in ("blocker", "next_action")):
            return False
    return True


def review_approved(root, report, verification, approvals, minimum_tier="INTELLIGENCE REVIEWED"):
    tier = verification.get("review_tier")
    if tier not in TIERS or TIERS.index(tier) < TIERS.index(minimum_tier):
        return False
    if verification.get("revision_hash_verified") != report["blob"] or not timestamp(verification.get("last_verified_utc")):
        return False
    for gate in GATES:
        status = str(verification.get("gates", {}).get(gate, ""))
        if status != "PASS" and not status.startswith("PASS ("):
            return False
    if not attempts_documented(verification.get("check_attempts")):
        return False
    root = Path(root).resolve()

    def evidence_exists(ref):
        if not nonempty(ref):
            return False
        p = (root / ref).resolve()
        return p.is_relative_to(root) and p.is_file()

    return any(isinstance(a, dict) and a.get("report_id") == report["id"]
               and a.get("approved_revision_hash") == report["blob"]
               and a.get("tier") == tier
               and timestamp(a.get("approved_at_utc"))
               and all(nonempty(a.get(k)) for k in ("approver", "approver_note", "reviewed_commit_sha"))
               and isinstance(a.get("evidence_paths"), list) and bool(a["evidence_paths"])
               and all(evidence_exists(ref) for ref in a["evidence_paths"])
               for a in approvals)
