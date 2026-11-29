#!/usr/bin/env python3
"""Record the repository owner's review and approval of one exact report revision.

FOR THE OWNER (or a reviewer the owner names) ONLY. The authoring agent must never
run this (policy v4.7 §0.5). It records what you, the reviewer, decided:

  python3 tools/approve.py --report-id traefik-cve-2026-137481 \
      --approver "Your Name" --note "Read sections 00-23 and sources; fit to publish as Intelligence Reviewed"

It refuses unless the report has a coverage assessment and a current check log
(tools/run_checks.py). It writes the five gate results as PASS for this revision,
sets the tier, and adds the approval entry bound to the exact report blob. Use
--promote to also move a draft from drafts/reports/ to reports/.
"""
import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from release_gate import GATES, TIERS, attempts_documented  # noqa: E402
from sync_report_hashes import git_blob, load, save  # noqa: E402


def promote(entry):
    """Move a draft to reports/: drop the draft banner, update paths, indexes and hashes."""
    import re
    from generate_reports import blob as text_blob, dump
    rid, old = entry["id"], entry["path"]
    new = "reports/" + Path(old).name
    rec_path = ROOT / f"intelligence/{rid}.json"
    rec = json.loads(rec_path.read_text(encoding="utf-8"))
    rec["preamble"] = re.sub(r"\n> \[!IMPORTANT\]\n> RESEARCH DRAFT — EXTERNAL VERIFICATION PENDING\n(?:>[^\n]*\n)*", "", rec["preamble"], count=1)
    rec["preamble"] = rec["preamble"].replace("../../", "../")
    for s in rec["sections"]:
        s["markdown"] = s["markdown"].replace("../../", "../")
    rec["playbook"] = rec["playbook"].replace("../drafts/reports/", "../reports/")
    rec["report_path"] = rec["manifest"]["report_path"] = new
    rec["manifest"]["source_blob_sha"] = text_blob(rec["preamble"] + "".join(s["markdown"] for s in rec["sections"]))
    rec_path.write_text(dump(rec), encoding="utf-8")
    (ROOT / old).unlink()
    inv = load("validation/report-inventory.json")
    for r in inv["report_inventory"]:
        if r["id"] == rid:
            r["path"] = new
    save("validation/report-inventory.json", inv)
    reg = load("state/report-registry.json")
    for r in reg["reports"]:
        if r["id"] == rid:
            r["path"], r["status"] = new, "INTELLIGENCE REVIEWED"
    save("state/report-registry.json", reg)
    for name in ("state/verification.json", "state/remediation-worklist.json"):
        d = load(name)
        for e in d.get("entries", d.get("items", [])):
            if e.get("report_id") == rid:
                e["path"] = new
        save(name, d)
    url = Path(old).name.replace(" ", "%20")
    di = (ROOT / "drafts/index.md").read_text(encoding="utf-8")
    line = next((l for l in di.split("\n") if url in l), None)
    if line:
        (ROOT / "drafts/index.md").write_text(di.replace(line + "\n\n", "").replace(line + "\n", ""), encoding="utf-8")
    ri = (ROOT / "reports/index.md").read_text(encoding="utf-8")
    title = rec["preamble"].split("\n", 1)[0].lstrip("# ").strip()
    item = f"- [{title}]({url}) — Intelligence Reviewed (owner approved; not detection validated)."
    if "## Intelligence Reviewed" not in ri:
        ri = ri.rstrip("\n") + "\n\n## Intelligence Reviewed\n"
    (ROOT / "reports/index.md").write_text(ri.rstrip("\n") + ("\n\n" if ri.rstrip("\n").endswith("Reviewed") else "\n") + item + "\n", encoding="utf-8")
    subprocess.run([sys.executable, str(ROOT / "tools/generate_reports.py"), "--write"], check=True, cwd=ROOT)
    subprocess.run([sys.executable, str(ROOT / "tools/sync_report_hashes.py"), "--rebind-assessments"], check=True, cwd=ROOT)
    print(f"Promoted {rid}: {old} -> {new}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report-id", required=True)
    ap.add_argument("--approver", required=True, help="your name; never an agent")
    ap.add_argument("--note", required=True, help="what you reviewed and why it passes")
    ap.add_argument("--tier", default="INTELLIGENCE REVIEWED", choices=TIERS)
    ap.add_argument("--promote", action="store_true", help="move a draft into reports/ after approval")
    args = ap.parse_args()
    if any(w in args.approver.lower() for w in ("claude", "agent", "bot", "verifier")):
        raise SystemExit("approver must be a person, not an agent")

    inv = load("validation/report-inventory.json")
    entry = next((r for r in inv["report_inventory"] if r["id"] == args.report_id), None)
    if not entry:
        raise SystemExit("unknown report ID")
    rid = entry["id"]
    if args.promote and entry["path"].startswith("drafts/reports/"):
        promote(entry)
        subprocess.run([sys.executable, str(ROOT / "tools/run_checks.py")], check=True, cwd=ROOT)
        subprocess.run([sys.executable, str(ROOT / "tools/generate_reports.py"), "--write"], check=True, cwd=ROOT)
        inv = load("validation/report-inventory.json")
        entry = next(r for r in inv["report_inventory"] if r["id"] == args.report_id)
    if not (ROOT / f"validation/{rid}/coverage-assessment.json").is_file():
        raise SystemExit("no coverage assessment: run tools/build_coverage_assessments.py first")
    blob = git_blob(ROOT / entry["path"])
    ver = load("state/verification.json")
    v = next(e for e in ver["entries"] if e["report_id"] == rid)
    if v.get("check_attempts_blob") != blob or not attempts_documented(v.get("check_attempts")):
        raise SystemExit("check log is missing or stale: run python3 tools/run_checks.py first")
    commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, cwd=ROOT).stdout.strip()
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    stamp = f"PASS (owner review {now[:10]} by {args.approver})"
    v.setdefault("assessment_history", []).append({"gates": v.get("gates"), "review_tier": v.get("review_tier"),
                                                   "replaced_at_utc": now})
    v.update({"review_tier": args.tier, "revision_hash_verified": blob, "last_verified_utc": now,
              "gates": {g: stamp for g in GATES}})
    save("state/verification.json", ver)
    approvals = load("state/approvals.json")
    approvals["entries"].append({
        "report_id": rid, "approved_revision_hash": blob, "tier": args.tier, "approved_at_utc": now,
        "approver": args.approver, "approver_note": args.note, "reviewed_commit_sha": commit,
        "evidence_paths": ["validation/check-results.json", f"validation/{rid}/coverage-assessment.json"]})
    save("state/approvals.json", approvals)
    print(f"Approved {rid} at {args.tier} for revision {blob}. Run python3 tools/check_repository.py, then commit.")


if __name__ == "__main__":
    raise SystemExit(main())
