#!/usr/bin/env python3
"""Offline structural checks only. Does not validate KQL, Mermaid, intel or deployment."""
import csv, hashlib, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
errors = []
def fail(msg):
    errors.append(msg)
def read(p):
    return p.read_text(encoding="utf-8")
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
for p in ROOT.rglob("*.md"):
    if ".git" in p.parts:
        continue
    s = read(p)
    if len(re.findall(r"^\x60\x60\x60", s, re.M)) % 2:
        fail(f"{p.relative_to(ROOT)}: unbalanced fenced code")
    if len(re.findall(r"<details(?:\s|>)", s)) != s.count("</details>"):
        fail(f"{p.relative_to(ROOT)}: unbalanced details")
    anchors = re.findall(r'<a\s+name="([^"]+)"', s)
    if len(anchors) != len(set(anchors)):
        fail(f"{p.relative_to(ROOT)}: duplicate explicit anchors")
    for a in re.findall(r"\]\(#((?:section-\d+|quality-[\w-]+))\)", s):
        if a not in anchors:
            fail(f"{p.relative_to(ROOT)}: missing anchor {a}")
for p in ROOT.rglob("*.json"):
    if ".git" in p.parts:
        continue
    try:
        json.loads(read(p))
    except (ValueError, OSError) as exc:
        fail(f"{p.relative_to(ROOT)}: invalid JSON: {exc}")
for p in (ROOT / "validation").glob("*/manifest.json"):
    try:
        d = json.loads(read(p))
        report = ROOT / d["report_path"]
        if not report.is_file():
            fail(f"{p.relative_to(ROOT)}: report missing")
            continue
        qids = set()
        for q in d["query_inventory"]:
            qpath = ROOT / q["path"]
            if q["id"] in qids:
                fail(f"{p.relative_to(ROOT)}: duplicate query inventory ID")
            qids.add(q["id"])
            if not qpath.is_file():
                fail(f"{p.relative_to(ROOT)}: query missing {q['path']}")
            elif read(qpath).strip() not in read(report):
                fail(f"{p.relative_to(ROOT)}: query differs from report")
            if q["validation_status"] not in ("UNASSESSED","V0","V1","V2","V3","V4","V5"):
                fail(f"{p.relative_to(ROOT)}: invalid maturity")
        if d.get("v2_status") == "PASS":
            for n in range(24):
                if not re.search(rf"^## {n:02d}\\.", read(report), re.M):
                    fail(f"{p.relative_to(ROOT)}: missing v2 section {n:02d}")
    except (KeyError, TypeError, ValueError, OSError) as exc:
        fail(f"{p.relative_to(ROOT)}: invalid manifest: {exc}")
for p in (ROOT / "indicators").glob("*/source-rows.json"):
    try:
        d = json.loads(read(p))
        peer = p.with_suffix(".csv")
        with peer.open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        if rows != d["rows"]:
            fail(f"{p.relative_to(ROOT)}: CSV/JSON source row mismatch")
    except (KeyError, TypeError, ValueError, OSError) as exc:
        fail(f"{p.relative_to(ROOT)}: invalid source row pair: {exc}")
print("Structural QA only; no intelligence, KQL parser, Mermaid rendering, synthetic or tenant tests performed.")
for error in errors:
    print("FAIL:", error)
print(f"{len(errors)} structural error(s)")
sys.exit(bool(errors))
