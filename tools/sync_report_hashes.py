#!/usr/bin/env python3
"""Refresh live revision hashes after an intentional report edit.

Updates only *live* pointers to the current report revision:
  validation/report-inventory.json  blob (previous value kept in prior_blob)
  state/verification.json           current_blob
  state/remediation-worklist.json   report_blob
  validation/*/manifest.json        source_blob_sha (legacy, non-v3 reports)
  indicators/*/source-rows.json     source_blob_sha

Historical audit records, the frozen detection baseline and any approval or
revision_hash_verified value are never touched: an edit always invalidates
earlier review of that revision. Publisher coverage assessments
(validation/*/coverage-assessment.json) are rebound only with
--rebind-assessments, for edits that do not change scenarios or queries. v3 records are refreshed by
generate_reports.py --write, not here. ``--check`` reports drift only.
"""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def git_blob(path):
    data = path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def save(rel, data):
    (ROOT / rel).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--rebind-assessments", action="store_true",
                    help="also rebind coverage assessments after a non-detection editorial edit")
    args = ap.parse_args()
    inv = load("validation/report-inventory.json")
    current = {r["id"]: git_blob(ROOT / r["path"]) for r in inv["report_inventory"]}
    by_path = {r["path"]: current[r["id"]] for r in inv["report_inventory"]}
    changes = []

    for r in inv["report_inventory"]:
        if r["blob"] != current[r["id"]]:
            changes.append(f"inventory {r['id']}")
            r["prior_blob"], r["blob"] = r["blob"], current[r["id"]]

    ver = load("state/verification.json")
    for e in ver["entries"]:
        if e["report_id"] in current and e.get("current_blob") != current[e["report_id"]]:
            changes.append(f"verification {e['report_id']}")
            e["current_blob"] = current[e["report_id"]]

    work = load("state/remediation-worklist.json")
    for e in work["items"]:
        if e["report_id"] in current and e.get("report_blob") != current[e["report_id"]]:
            changes.append(f"worklist {e['report_id']}")
            e["report_blob"] = current[e["report_id"]]

    v3 = {p.stem for p in (ROOT / "intelligence").glob("*.json")
          if json.loads(p.read_text(encoding="utf-8")).get("schema_version") == "3.0"}
    side = []
    for m in (ROOT / "validation").glob("*/manifest.json"):
        d = json.loads(m.read_text(encoding="utf-8"))
        if d.get("report_id") in v3 or d.get("report_path") not in by_path:
            continue
        if d["source_blob_sha"] != by_path[d["report_path"]]:
            changes.append(f"manifest {m.parent.name}")
            d["source_blob_sha"] = by_path[d["report_path"]]
            side.append((m, d))
    for s in (ROOT / "indicators").glob("*/source-rows.json"):
        d = json.loads(s.read_text(encoding="utf-8"))
        if d.get("source_report") in by_path and d["source_blob_sha"] != by_path[d["source_report"]]:
            changes.append(f"source-rows {s.parent.name}")
            d["source_blob_sha"] = by_path[d["source_report"]]
            side.append((s, d))

    for a in (ROOT / "validation").glob("*/coverage-assessment.json"):
        d = json.loads(a.read_text(encoding="utf-8"))
        if d.get("report_id") in current and d.get("report_blob") != current[d["report_id"]]:
            if not args.rebind_assessments:
                changes.append(f"coverage-assessment {d['report_id']} (rebind with --rebind-assessments)")
                continue
            changes.append(f"coverage-assessment {d['report_id']}")
            d.setdefault("rebind_history", []).append(
                {"from_blob": d["report_blob"], "to_blob": current[d["report_id"]],
                 "reason": "editorial revision; scenarios, queries and validation unchanged"})
            d["report_blob"] = current[d["report_id"]]
            side.append((a, d))

    for c in changes:
        print(("DRIFT: " if args.check else "updated: ") + c)
    if not args.check and changes:
        save("validation/report-inventory.json", inv)
        save("state/verification.json", ver)
        save("state/remediation-worklist.json", work)
        for path, data in side:
            save(path.relative_to(ROOT).as_posix(), data)
    print(f"{len(changes)} live hash pointer(s) {'out of date' if args.check else 'refreshed'}")
    return 1 if (args.check and changes) else 0


if __name__ == "__main__":
    raise SystemExit(main())
