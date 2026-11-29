#!/usr/bin/env python3
"""List what each report is missing, and the step that fixes each gap.

Read-only and offline. Prints the work list; it never edits reports, creates
approvals or certifies anything. Gaps follow the release order of policy
§0.3–0.5, so fixing them top to bottom moves a report toward release.

  python3 tools/report_gaps.py                     # summary and nearest-to-release reports
  python3 tools/report_gaps.py --report-id ID      # every gap and fix step for one report
  python3 tools/report_gaps.py --tier detection    # also list Detection Validated gaps
  python3 tools/report_gaps.py --json              # machine-readable output
"""
import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

from release_gate import GATES, attempts_documented, review_approved

ROOT = Path(__file__).resolve().parents[1]
COMPANIONS = ("intelligence/{id}.json", "indicators/{id}/indicators.json",
              "indicators/{id}/indicators.csv", "validation/{id}/source-evidence.csv",
              "validation/{id}/scenario-coverage.csv", "validation/{id}/manifest.json",
              "validation/{id}/hunt-validation.json", "playbooks/{id}.md",
              "tests/{id}/fixtures.json")
TEMPLATED = "Templated advisory summary"
PARTLY_TEMPLATED = "Partly templated draft"
PROVISIONAL = "PROVISIONAL — EXTERNAL VERIFICATION PENDING"

# Gap code -> (title, fix step). Order is the order to fix them in.
STEPS = {
    "LEGACY_SHAPE": ("No v3 canonical record",
                     "Migrate the report losslessly into intelligence/<id>.json (see validation/v3-migration.md), "
                     "then run generate_reports.py --write and confirm the rendered report is unchanged."),
    "COMPANIONS": ("Missing companion artifacts",
                   "Create the listed files in the canonical record (indicators, hunt validation, fixtures, playbook), "
                   "then regenerate. Use real sources only; mark unknowns as unknown."),
    "TEMPLATED": ("Templated, not product-specific",
                  "Rewrite sections 05–22 with product-specific analysis from the advisory and vendor docs, "
                  "then remove the 'Templated advisory summary' note from the draft banner."),
    "PARTLY_TEMPLATED": ("Some sections still generic",
                         "Rewrite sections 14–18 and 20–22 for the product (anomaly, identity, native forensics, detection, triage, "
                         "post-remediation, closure), then remove the 'Partly templated draft' note from the banner."),
    "COVERAGE": ("No Sentinel / Defender XDR coverage assessment",
                 "Write validation/<id>/coverage-assessment.json: for every scenario, a KQL or NATIVE_OR_GAP decision "
                 "for both platforms with rationale, telemetry, Microsoft Learn schema links and hunt IDs "
                 "(model: validation/traefik-cve-2026-137481/coverage-assessment.json)."),
    "COVERAGE_STALE": ("Coverage assessment bound to an old revision",
                       "Re-check the assessment against the current report. If only wording changed, run "
                       "sync_report_hashes.py --rebind-assessments; otherwise update the assessment."),
    "HUNT_SPECS": ("Incomplete 27-field hunt specifications",
                   "Fill every one of the 27 fields for each hunt in the canonical record's hunts[] and regenerate."),
    "ATTEMPT_LOG": ("No check-attempt log",
                    "Attempt each applicable check (KQL parser, schema, fixtures, Mermaid, sources) and record it in "
                    "state/verification.json check_attempts with status, UTC time, method, result, and blocker/next action."),
    "GATES": ("Review gates not all PASS",
              "Resolve each listed gate finding in the report, then have the reviewer re-assess that gate on the current revision."),
    "APPROVAL": ("No owner approval for the current revision",
                 "Owner or named reviewer adds an entry to state/approvals.json for the exact current blob and tier, "
                 "with evidence paths. The authoring agent never does this."),
    "PROMOTION": ("Not at its release location",
                  "After approval, move the report from drafts/reports/ to reports/, remove the draft banner, "
                  "update both indexes and run sync_report_hashes.py and check_repository.py."),
    "PROVISIONAL_IN_REPORTS": ("Provisional report sitting in reports/",
                               "Either complete review and approval, or move it to drafts/reports/ with its draft banner "
                               "(keep a redirect note at the old path)."),
    "TESTS": ("Detection tests not executed with evidence",
              "For each hunt, run parser, schema and positive/negative/edge fixtures, store revision-bound evidence JSON, "
              "and mark the checks PASS in hunt-validation.json (Detection Validated tier only)."),
}


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def git_blob(path):
    data = path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def report_gaps(r, ver, approvals, tier):
    rid, gaps = r["id"], []
    path = ROOT / r["path"]
    text = path.read_text(encoding="utf-8")
    head = "\n".join(text.splitlines()[:10])
    current = git_blob(path)

    def add(code, detail=""):
        gaps.append({"code": code, "detail": detail})

    record = ROOT / f"intelligence/{rid}.json"
    if not record.is_file() or json.loads(record.read_text(encoding="utf-8")).get("schema_version") != "3.0":
        add("LEGACY_SHAPE")
    missing = [c.format(id=rid) for c in COMPANIONS if not (ROOT / c.format(id=rid)).is_file()]
    if missing:
        add("COMPANIONS", ", ".join(missing))
    if TEMPLATED in head:
        add("TEMPLATED")
    elif PARTLY_TEMPLATED in head:
        add("PARTLY_TEMPLATED")

    assessment = ROOT / f"validation/{rid}/coverage-assessment.json"
    if not assessment.is_file():
        add("COVERAGE")
    elif json.loads(assessment.read_text(encoding="utf-8")).get("report_blob") != current:
        add("COVERAGE_STALE")

    if record.is_file():
        rec = json.loads(record.read_text(encoding="utf-8"))
        bad = [h.get("id", "?") for h in rec.get("hunts", [])
               if len(h.get("fields", {})) != 27
               or any(not isinstance(v, str) or not v.strip() for v in h.get("fields", {}).values())]
        if not rec.get("hunts") or bad:
            add("HUNT_SPECS", ", ".join(bad) or "no hunts")

    v = ver.get(rid, {})
    if not attempts_documented(v.get("check_attempts")):
        add("ATTEMPT_LOG")
    failing = []
    for gate in GATES:
        status = str(v.get("gates", {}).get(gate, "NOT ASSESSED"))
        if status != "PASS" and not status.startswith("PASS ("):
            failing.append(f"{gate}: {status[:140]}")
    if failing:
        add("GATES", " | ".join(failing))

    blob_report = dict(r, blob=current)
    if not review_approved(ROOT, blob_report, v, approvals):
        add("APPROVAL")
    if r["path"].startswith("drafts/"):
        add("PROMOTION")
    elif PROVISIONAL in head:
        add("PROVISIONAL_IN_REPORTS")

    if tier == "detection":
        hv_path = ROOT / f"validation/{rid}/hunt-validation.json"
        open_checks = []
        if hv_path.is_file():
            for h in json.loads(hv_path.read_text(encoding="utf-8")):
                for c in h.get("checks", []):
                    if c.get("status") != "PASS" or not c.get("evidence"):
                        open_checks.append(f"{h.get('hunt_id')}/{c.get('check')}")
        if open_checks or not hv_path.is_file():
            add("TESTS", f"{len(open_checks)} open check(s)" if hv_path.is_file() else "no hunt-validation.json")
    return gaps


def coverage_scenarios(rid):
    p = ROOT / f"validation/{rid}/scenario-coverage.csv"
    if not p.is_file():
        return 0
    with p.open(encoding="utf-8", newline="") as f:
        return sum(1 for _ in csv.DictReader(f))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report-id", action="append")
    ap.add_argument("--tier", choices=("intelligence", "detection"), default="intelligence")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--top", type=int, default=10, help="reports to list in the summary (nearest to release first)")
    args = ap.parse_args()

    inv = load("validation/report-inventory.json")["report_inventory"]
    if args.report_id:
        unknown = set(args.report_id) - {r["id"] for r in inv}
        if unknown:
            raise SystemExit("unknown report ID: " + ", ".join(sorted(unknown)))
        inv = [r for r in inv if r["id"] in args.report_id]
    ver = {e["report_id"]: e for e in load("state/verification.json")["entries"]}
    approvals = load("state/approvals.json")["entries"]
    results = [{"report_id": r["id"], "path": r["path"], "gaps": report_gaps(r, ver, approvals, args.tier)} for r in inv]
    order = list(STEPS)
    for res in results:
        res["gaps"].sort(key=lambda g: order.index(g["code"]))

    if args.json:
        print(json.dumps({"tier": args.tier, "steps": {k: {"title": t, "fix": f} for k, (t, f) in STEPS.items()},
                          "reports": results}, ensure_ascii=False, indent=2))
        return 0

    if args.report_id:
        for res in results:
            print(f"\n{res['report_id']}  ({res['path']})")
            if not res["gaps"]:
                print("  No gaps for the selected tier.")
            for i, g in enumerate(res["gaps"], 1):
                title, fix = STEPS[g["code"]]
                print(f"  {i}. {title}" + (f"\n     Found: {g['detail']}" if g["detail"] else ""))
                print(f"     Fix:   {fix}")
        return 0

    counts = Counter(g["code"] for res in results for g in res["gaps"])
    print(f"Report gaps ({args.tier} tier): {len(results)} reports, "
          f"{sum(1 for r in results if not r['gaps'])} with no gaps.\n")
    print("Fix steps, in order:")
    for code in order:
        if counts[code]:
            title, fix = STEPS[code]
            print(f"  [{counts[code]:>3}] {title}\n        {fix}")
    ranked = sorted(results, key=lambda r: (len(r["gaps"]), -coverage_scenarios(r["report_id"]), r["report_id"]))
    print(f"\nNearest to release (fewest gaps first, top {args.top}):")
    for res in ranked[:args.top]:
        print(f"  {len(res['gaps'])} gap(s)  {res['report_id']}: " + ", ".join(g["code"] for g in res["gaps"]))
    print("\nDetail for one report: python3 tools/report_gaps.py --report-id <id>")
    print("Read-only work list. Nothing is certified, approved or changed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
