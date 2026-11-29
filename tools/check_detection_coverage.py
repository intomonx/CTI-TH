#!/usr/bin/env python3
"""Fail closed for new or revised reports; unchanged legacy gaps remain visible.
Metadata/traceability checks only, never intelligence or runtime certification.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlparse
from release_gate import review_approved

ROOT = Path(__file__).resolve().parents[1]
PLATFORMS = ("Sentinel", "Defender XDR")
COMPANIONS = ("intelligence/{id}.json", "indicators/{id}/indicators.json",
              "indicators/{id}/indicators.csv", "validation/{id}/source-evidence.csv",
              "validation/{id}/scenario-coverage.csv", "validation/{id}/manifest.json",
              "validation/{id}/hunt-validation.json", "playbooks/{id}.md",
              "tests/{id}/fixtures.json")
def load(root, name):
    return json.loads((root / name).read_text(encoding="utf-8"))

def blob(path):
    data = path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\x00".encode() + data).hexdigest()

def links(values, microsoft=False):
    if not isinstance(values, list) or not values:
        return False
    for value in values:
        if not isinstance(value, str):
            return False
        url = urlparse(value)
        if url.scheme != "https" or not url.hostname or url.hostname.endswith(".invalid") or "replace-with-" in value:
            return False
        if microsoft and url.hostname != "learn.microsoft.com":
            return False
    return True

def test_evidence(root, ref, rid, report_blob, hunt_id, check):
    # Require an actual repository evidence artifact, bound to the tested revision.
    if not isinstance(ref, str) or not ref.strip():
        return False
    path = root / ref
    if not path.resolve().is_relative_to(root.resolve()) or not path.is_file():
        return False
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return (data.get("report_id") == rid and data.get("report_blob") == report_blob
                and data.get("hunt_id") == hunt_id and data.get("check") == check
                and data.get("status") == "PASS"
                and all(isinstance(data.get(k), str) and data[k].strip()
                        for k in ("executed_at_utc", "engine_version", "method", "result")))
    except (ValueError, OSError, TypeError, AttributeError):
        return False

def audit(root, report_ids=None, release_only=False):
    inv = load(root, "validation/report-inventory.json")["report_inventory"]
    if report_ids is not None:
        report_ids = set(report_ids)
        unknown = report_ids - {r["id"] for r in inv}
        if unknown:
            return ["unknown report ID: " + rid for rid in sorted(unknown)], [], []
        inv = [r for r in inv if r["id"] in report_ids]
    baseline = load(root, "validation/detection-remediation-baseline.json")["entries"]
    old = {r["id"]: r for r in baseline}
    ver = {x["report_id"]: x for x in load(root, "state/verification.json")["entries"]}
    approvals = load(root, "state/approvals.json")["entries"]
    errors, backlog, pending_review = [], [], []
    for r in inv:
        rid = r["id"]
        try:
            report = root / r["path"]
            if release_only and not r["path"].startswith("reports/"):
                raise ValueError("release check requires staged final reports/ path")
            if blob(report) != r["blob"]:
                raise ValueError("inventory blob differs from actual report")
            path = root / f"validation/{rid}/coverage-assessment.json"
            if not path.exists():
                # A baseline report keeps its open legacy status after an
                # in-place editorial revision (same ID and path). Editing never
                # upgrades status: any review-tier claim still needs a current
                # approval below, and promotion/new IDs still need the full set.
                if not release_only and rid in old and r["path"] == old[rid]["path"]:
                    v = ver.get(rid, {})
                    if v.get("review_tier") and not review_approved(root, r, v, approvals):
                        raise ValueError("review-tier claim on legacy report without current approval")
                    backlog.append(rid)
                    continue
                raise ValueError("new or promoted report has no coverage assessment")
            a = json.loads(path.read_text(encoding="utf-8"))
            if a["report_id"] != rid or a["report_blob"] != r["blob"]:
                raise ValueError("coverage assessment is stale or has wrong identity")
            for item in COMPANIONS:
                if not (root / item.format(id=rid)).is_file():
                    raise ValueError("missing companion: " + item.format(id=rid))
            manifest = load(root, f"validation/{rid}/manifest.json")
            if manifest["source_blob_sha"] != r["blob"]:
                raise ValueError("stale manifest")
            import csv
            with (root / f"validation/{rid}/scenario-coverage.csv").open(encoding="utf-8", newline="") as f:
                coverage_rows = list(csv.DictReader(f))
            scenario_ids = {s["scenario_id"] for s in coverage_rows}
            fully_covered = bool(coverage_rows) and all(str(s.get("coverage", "")).upper() in ("FULL", "COVERED") for s in coverage_rows)
            with (root / f"validation/{rid}/source-evidence.csv").open(encoding="utf-8", newline="") as f:
                evidence_ids = {s["evidence_id"] for s in csv.DictReader(f)}
            scenarios = a["scenarios"]
            ids = [s["scenario_id"] for s in scenarios]
            if not scenario_ids or set(ids) != scenario_ids or len(ids) != len(set(ids)):
                raise ValueError("scenario assessment does not match coverage matrix")
            hunts = {h["id"]: h for h in manifest["per_hunt"]}
            if not hunts or any(len(h["fields"]) != 27 or any(not isinstance(v, str) or not v.strip() for v in h["fields"].values()) for h in hunts.values()):
                raise ValueError("missing or incomplete 27-field hunt specs")
            qmap = {q["id"]: q for q in manifest["query_inventory"]}
            if len(qmap) != r["queries"]:
                raise ValueError("query inventory count mismatch")
            content = report.read_text(encoding="utf-8")
            if re.findall(r"^## (\d{2})\. ", content, re.M) != [f"{n:02d}" for n in range(24)]:
                raise ValueError("report must contain all 24 ordered sections")
            from collections import Counter
            blocks = Counter(re.findall(r"^```(?:kql|kusto)[ \t]*\r?\n([\s\S]*?)^```[ \t]*$", content, re.M | re.I))
            exports = Counter((root / q["path"]).read_text(encoding="utf-8") for q in qmap.values())
            if blocks != exports:
                raise ValueError("report/export query mismatch")
            mapped = set()
            material_failed = False
            for s in scenarios:
                if not s["evidence_ids"] or not set(s["evidence_ids"]) <= evidence_ids:
                    raise ValueError("scenario has no valid evidence references")
                if set(s["platforms"]) != set(PLATFORMS):
                    raise ValueError("both Microsoft platforms must be assessed")
                for platform, p in s["platforms"].items():
                    if not p["rationale"].strip() or not p["telemetry"].strip() or not links(p["source_urls"]):
                        raise ValueError("missing applicability rationale, telemetry or sources")
                    if p["decision"] == "KQL":
                        if not links(p["schema_urls"], microsoft=True) or not p["hunt_ids"]:
                            raise ValueError("applicable KQL lacks Microsoft schema or hunt")
                        for hid in p["hunt_ids"]:
                            if hid not in qmap or hid not in hunts or s["scenario_id"] not in qmap[hid].get("scenario_ids", []):
                                raise ValueError("invalid query/scenario mapping")
                            mapped.add(hid)
                    elif p["decision"] == "NATIVE_OR_GAP":
                        if not p["alternative"].strip() or any(hid not in hunts for hid in p["hunt_ids"]):
                            raise ValueError("native/visibility gap lacks alternative or valid hunt")
                        # An unresolved gap must not count toward complete coverage.
                        if p.get("disposition") != "NOT_APPLICABLE" or not p["hunt_ids"]:
                            fully_covered = False
                    else:
                        raise ValueError("unresolved applicability")
                    if p["validation"] not in ("NOT EXECUTED", "MANUAL REVIEW", "EXECUTED PASS", "EXECUTED FAIL"):
                        raise ValueError("invalid validation label")
                    if p["validation"] == "EXECUTED FAIL":
                        material_failed = True
                    if p["validation"] != "EXECUTED PASS":
                        fully_covered = False
                    if p["validation"].startswith("EXECUTED") and not p.get("validation_evidence", "").strip():
                        raise ValueError("executed status lacks evidence reference")
            if mapped != set(qmap):
                raise ValueError("unmapped KQL exports")
            # Content-design acceptance does not close independent remediation.
            v = ver.get(rid, {})
            verified = str(v.get("revision_hash_verified") or "").split(" ", 1)[0]
            required = ("intelligence", "detection", "validation", "documentation", "operational")
            def passed(name):
                value = str(v.get("gates", {}).get(name, ""))
                return value == "PASS" or value.startswith("PASS (")
            # Test claims are separate from design metadata and must have revision-bound artifacts.
            hv = load(root, f"validation/{rid}/hunt-validation.json")
            by_hunt = {h["hunt_id"]: h for h in hv}
            if len(by_hunt) != len(hv) or set(by_hunt) != set(hunts):
                raise ValueError("per-hunt validation inventory differs from hunt specifications")
            test_pass = True
            for hid in hunts:
                required_checks = (("independent logic review", "KQL parser", "schema validation",
                                    "positive fixture", "negative fixture", "edge fixture")
                                   if hid in qmap else ("independent logic review", "native procedure fixture"))
                checks = {x["check"]: x for x in by_hunt[hid]["checks"]}
                if any(str(checks.get(name, {}).get("status", "")).upper() in ("FAIL", "EXECUTED FAIL") for name in required_checks):
                    material_failed = True
                if not all(checks.get(name, {}).get("status") == "PASS"
                           and test_evidence(root, checks[name].get("evidence"), rid, r["blob"], hid, name)
                           for name in required_checks):
                    test_pass = False
                if hid in qmap and by_hunt[hid].get("maturity") not in ("V2", "V3", "V4", "V5"):
                    test_pass = False
            reviewed_release = review_approved(root, r, v, approvals) and not material_failed
            closed = (reviewed_release and review_approved(root, r, v, approvals, "DETECTION VALIDATED")
                      and fully_covered and test_pass)
            if not closed:
                pending_review.append(rid)
            # A new ID or promotion of a baseline draft requires real release approval.
            new_or_promoted = r["path"].startswith("reports/") and (
                rid not in old or old[rid]["path"].startswith("drafts/"))
            higher_claim = v.get("review_tier") in ("DETECTION VALIDATED", "ENVIRONMENT VALIDATED", "PRODUCTION READY")
            current_review_claim = v.get("revision_hash_verified") == r["blob"] and bool(v.get("review_tier"))
            if release_only or new_or_promoted or current_review_claim:
                if not reviewed_release:
                    errors.append(f"{rid}: missing current independent approval, attempt log or unresolved material test failure")
                elif higher_claim and not closed:
                    errors.append(f"{rid}: higher-tier claim lacks complete detection evidence")
            # New unreviewed IDs may not be added to main as drafts.
            if rid not in old and r["path"].startswith("drafts/"):
                errors.append(f"{rid}: new unreviewed ID must stage outside main")
        except (ValueError, KeyError, TypeError, AttributeError, OSError) as exc:
            errors.append(f"{rid}: {exc}")
    return errors, backlog, pending_review

def main():
    parser = argparse.ArgumentParser()
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--require-backlog-clear", action="store_true")
    scope.add_argument("--report-id", action="append", help="Strictly assess only the specified registered report(s); does not certify the repository backlog")
    scope.add_argument("--release-report-id", action="append", help="Intelligence release metadata for staged final report(s); does not certify detection execution")
    args = parser.parse_args()
    errors, backlog, pending_review = audit(ROOT, args.release_report_id or args.report_id, bool(args.release_report_id))
    if args.release_report_id:
        print("SCOPED INTELLIGENCE RELEASE CHECK:", ", ".join(args.release_report_id))
    if args.report_id:
        print("SCOPED STRICT CHECK:", ", ".join(args.report_id))
    for rid in backlog:
        print("OPEN LEGACY COVERAGE:", rid)
    for rid in pending_review:
        print("OPEN INDEPENDENT REVIEW:", rid)
    for error in errors:
        print("FAIL:", error)
    print(f"Coverage metadata: {len(backlog)} open legacy findings; {len(pending_review)} awaiting full detection closure; {len(errors)} gate errors. No intelligence, parser or environment certification.")
    return int(bool(errors or ((args.require_backlog_clear or args.report_id) and (backlog or pending_review))))

if __name__ == "__main__":
    raise SystemExit(main())
