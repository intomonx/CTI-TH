#!/usr/bin/env python3
"""Render v3 canonical records. Offline only; no source or detection execution."""
import argparse
import csv
import hashlib
import io
import json
import re
from pathlib import Path
from report_paths import report_path_ok, draft_banner_ok

ROOT = Path(__file__).resolve().parents[1]
INDICATOR_FIELDS = ["indicator_id", "type", "value", "classification", "evidence_ids", "source_urls", "first_seen", "last_seen", "confidence", "campaign", "scenario_ids", "hunt_ids", "handling", "limitations"]

def dump(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"

def blob(text):
    data = text.encode("utf-8")
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()

def csv_text(table, quote_header=True):
    buf = io.StringIO(newline="")
    writer = csv.writer(buf, quoting=csv.QUOTE_ALL, lineterminator="\n")
    fields = table["header"]
    if quote_header:
        writer.writerow(fields)
    else:
        buf.write(",".join(fields) + "\n")
    for row in table["rows"]:
        if set(row) != set(fields):
            raise ValueError("CSV record fields differ from header")
        writer.writerow([json.dumps(row[k], ensure_ascii=False, separators=(",", ":")) if isinstance(row[k], list) else row[k] for k in fields])
    return buf.getvalue()

def render(record):
    rid = record["report_id"]
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]+", rid):
        raise ValueError("Unsafe report ID")
    if record["schema_version"] != "3.0":
        raise ValueError("Unsupported schema")
    rp = Path(record["report_path"])
    if not report_path_ok(record["report_path"]):
        raise ValueError("Invalid report path")
    sections = record["sections"]
    if [s["number"] for s in sections] != [f"{i:02}" for i in range(24)]:
        raise ValueError("24 ordered sections required")
    report = record["preamble"] + "".join(s["markdown"] for s in sections)
    if not draft_banner_ok(record["report_path"], report):
        raise ValueError("Missing prominent draft banner")
    actual = re.findall(r"^## (\d{2})\. ", report, re.M)
    if actual != [f"{i:02}" for i in range(24)]:
        raise ValueError("Rendered headings mismatch")
    hunts = record["hunts"]
    hunt_ids = {h["id"] for h in hunts}
    if len(hunt_ids) != len(hunts) or any(len(h["fields"]) != 27 or any(not isinstance(v, str) or not v.strip() for v in h["fields"].values()) for h in hunts):
        raise ValueError("Unique complete 27-field hunts required")
    manifest = dict(record["manifest"], per_hunt=hunts)
    if manifest["report_id"] != rid or manifest["report_path"] != rp.as_posix() or manifest["source_blob_sha"] != blob(report):
        raise ValueError("Report manifest identity or hash mismatch")
    queries = record["queries"]
    if [(q["id"], q["path"]) for q in queries] != [(q["id"], q["path"]) for q in manifest["query_inventory"]]:
        raise ValueError("Query inventory mismatch")
    from collections import Counter
    blocks = re.findall(r"^\x60\x60\x60(?:kql|kusto)[ \t]*\r?\n([\s\S]*?)^\x60\x60\x60[ \t]*$", report, re.M | re.I)
    if Counter(blocks) != Counter(q["kql"] for q in queries):
        raise ValueError("Exact query blocks differ")
    output = {
        rp.as_posix(): report,
        f"indicators/{rid}/indicators.json": dump(record["indicators"]),
        f"indicators/{rid}/indicators.csv": csv_text({"header": INDICATOR_FIELDS, "rows": record["indicators"]}, False),
        f"validation/{rid}/source-evidence.csv": csv_text(record["evidence"]),
        f"validation/{rid}/scenario-coverage.csv": csv_text(record["scenarios"]),
        f"validation/{rid}/manifest.json": dump(manifest),
        f"validation/{rid}/hunt-validation.json": dump(record["hunt_validation"]),
        f"playbooks/{rid}.md": record["playbook"],
        f"tests/{rid}/fixtures.json": dump(record["fixtures"]),
    }
    for q in queries:
        p = Path(q["path"])
        shared = len(p.parts) >= 4 and p.parts[:2] == ("detections", "library")
        if p.suffix != ".kql" or ".." in p.parts or not (shared or (len(p.parts) == 4 and p.parts[0] == "detections" and p.parts[2] == rid)):
            raise ValueError("Unsafe query path")
        output[p.as_posix()] = q["kql"]
    return output

def run(write=False):
    failures = []
    records = sorted((ROOT / "intelligence").glob("*.json"))
    if not records:
        return ["No canonical intelligence records"]
    outputs = {}
    for path in records:
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
            if path.stem != record["report_id"]:
                raise ValueError("Canonical filename differs from report ID")
            for name, content in render(record).items():
                if name in outputs and not (name.startswith("detections/library/") and outputs[name] == content):
                    raise ValueError("Output collision: " + name)
                outputs[name] = content
        except (ValueError, KeyError, TypeError, OSError) as exc:
            failures.append(f"{path.name}: {exc}")
    if failures:
        return failures
    for name, content in outputs.items():
        path = ROOT / name
        if not path.resolve().is_relative_to(ROOT.resolve()):
            failures.append(f"Unsafe output: {name}")
            continue
        expected = content.encode("utf-8")
        if write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(expected)
        elif not path.is_file() or path.read_bytes() != expected:
            failures.append(f"Generated artifact drift: {name}")
    print(f"v3 generator: {len(records)} canonical record(s), {len(outputs)} artifacts")
    return failures

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true", help="Regenerate canonical views; review diff before commit")
    args = parser.parse_args()
    errors = run(args.write)
    for error in errors:
        print("FAIL:", error)
    raise SystemExit(bool(errors))
