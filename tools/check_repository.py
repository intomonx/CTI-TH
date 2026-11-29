#!/usr/bin/env python3
"""Offline structural checks only. Does not validate KQL, Mermaid, intel or deployment."""
import csv, hashlib, json, re, sys
from collections import Counter
from pathlib import Path
from report_paths import report_path_ok, draft_banner_ok
ROOT = Path(__file__).resolve().parents[1]
errors = []
def fail(msg):
    errors.append(msg)
def read(p):
    return p.read_text(encoding="utf-8")
def git_blob(p):
    b = p.read_bytes()
    return hashlib.sha1(f"blob {len(b)}\0".encode() + b).hexdigest()
for p in ROOT.glob("*.md"):
    if p.name not in {"README.md", "CHANGELOG.md", "CONTRIBUTING.md", "SECURITY.md", "LICENSE.md", "CODE_OF_CONDUCT.md", "AGENTS.md"}:
        fail(f"{p.relative_to(ROOT)}: unexpected root Markdown; reports belong in reports/")
for p in ROOT.rglob("*.md"):
    if ".git" in p.parts or "node_modules" in p.parts:
        continue
    s = read(p)
    if len(re.findall(r"^\x60\x60\x60", s, re.M)) % 2:
        fail(f"{p.relative_to(ROOT)}: unbalanced fenced code")
    if len(re.findall(r"<details(?:\s|>)", s)) != s.count("</details>"):
        fail(f"{p.relative_to(ROOT)}: unbalanced details")
    anchors = re.findall(r'<a\s+name="([^"]+)"', s)
    if len(anchors) != len(set(anchors)):
        fail(f"{p.relative_to(ROOT)}: duplicate explicit anchors")
    for a in re.findall(r"\]\(#((?:section-\d+|quality-[\w-]+|v2-\d+))\)", s):
        if a not in anchors:
            fail(f"{p.relative_to(ROOT)}: missing anchor {a}")
for p in ROOT.rglob("*.json"):
    if ".git" in p.parts or "node_modules" in p.parts:
        continue
    try:
        json.loads(read(p))
    except (ValueError, OSError) as exc:
        fail(f"{p.relative_to(ROOT)}: invalid JSON: {exc}")
for p in (ROOT / "validation").glob("*/manifest.json"):
    try:
        d = json.loads(read(p))
        report = ROOT / d["report_path"]
        if not report_path_ok(d["report_path"]):
            fail(f"{p.relative_to(ROOT)}: invalid canonical report path")
            continue
        if not report.is_file():
            fail(f"{p.relative_to(ROOT)}: report missing")
            continue
        if git_blob(report) != d["source_blob_sha"]:
            fail(f"{p.relative_to(ROOT)}: source report changed; regenerate inventory")
        expected_blocks = Counter(re.findall(r"^\x60\x60\x60(?:kql|kusto)[ \t]*\r?\n([\s\S]*?)^\x60\x60\x60[ \t]*$", read(report), re.M | re.I))
        exported_blocks = Counter()
        qids = set()
        for q in d["query_inventory"]:
            qpath = ROOT / q["path"]
            if q["id"] in qids:
                fail(f"{p.relative_to(ROOT)}: duplicate query inventory ID")
            qids.add(q["id"])
            if not qpath.is_file():
                fail(f"{p.relative_to(ROOT)}: query missing {q['path']}")
            else:
                exported_blocks[read(qpath)] += 1
            if q["validation_status"] not in ("UNASSESSED","V0","V1","V2","V3","V4","V5"):
                fail(f"{p.relative_to(ROOT)}: invalid maturity")
        if expected_blocks != exported_blocks:
            fail(f"{p.relative_to(ROOT)}: query exports differ from exact report code blocks")
        if d.get("publication_status") == "PUBLISHED_V2_STRUCTURE_MIGRATED_REVIEW_PENDING" or d.get("v2_status") == "PASS":
            actual = re.findall(r"^## (\d{2})\. ", read(report), re.M)
            if actual != [f"{n:02d}" for n in range(24)]:
                fail(f"{p.relative_to(ROOT)}: v2 sections missing, duplicated or out of order")
        scenario_path = p.parent / "scenario-coverage.csv"
        evidence_path = p.parent / "source-evidence.csv"
        if scenario_path.is_file() and evidence_path.is_file():
            with scenario_path.open(encoding="utf-8", newline="") as f:
                scenarios = list(csv.DictReader(f))
            with evidence_path.open(encoding="utf-8", newline="") as f:
                evidence = list(csv.DictReader(f))
            scenario_ids = [r["scenario_id"] for r in scenarios]
            evidence_ids = [r["evidence_id"] for r in evidence]
            native_ids = [hunt["id"] for hunt in d.get("native_hunts", [])]
            if len(native_ids) != len(set(native_ids)) or qids.intersection(native_ids):
                fail(f"{p.relative_to(ROOT)}: duplicate native or query hunt ID")
            available_hunts = qids.union(native_ids)
            if len(scenario_ids) != len(set(scenario_ids)) or len(evidence_ids) != len(set(evidence_ids)):
                fail(f"{p.relative_to(ROOT)}: duplicate candidate scenario/evidence ID")
            for r in scenarios:
                if r["evidence_id"] not in evidence_ids:
                    fail(f"{p.relative_to(ROOT)}: unknown candidate evidence ID")
                for hunt_id in filter(None, r["hunt_id"].split("; ")):
                    if hunt_id not in available_hunts:
                        fail(f"{p.relative_to(ROOT)}: unknown candidate hunt ID {hunt_id}")
            for hunt in d["query_inventory"]:
                if any(s not in scenario_ids for s in hunt.get("scenario_ids", [])):
                    fail(f"{p.relative_to(ROOT)}: unknown candidate scenario link")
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
        if len({r["row_id"] for r in rows}) != len(rows):
            fail(f"{p.relative_to(ROOT)}: duplicate source-row ID")
        report = ROOT / d["source_report"]
        if not report_path_ok(d["source_report"]):
            fail(f"{p.relative_to(ROOT)}: invalid canonical source report path")
            continue
        if not report.is_file() or git_blob(report) != d["source_blob_sha"]:
            fail(f"{p.relative_to(ROOT)}: source report changed; reconcile indicator staging")
    except (KeyError, TypeError, ValueError, OSError) as exc:
        fail(f"{p.relative_to(ROOT)}: invalid source row pair: {exc}")
try:
    inventory = json.loads(read(ROOT / "validation" / "report-inventory.json"))
    entries = inventory["report_inventory"]
    paths = [r["path"] for r in entries]
    if len(paths) != len(set(paths)) or inventory["report_count"] != len(paths):
        fail("report inventory count or uniqueness mismatch")
    actual = {p.relative_to(ROOT).as_posix() for parent in ("reports", "drafts/reports") for p in (ROOT / parent).glob("*.md") if p.name not in {"README.md", "index.md"}}
    if set(paths) != actual:
        fail("report inventory differs from canonical reviewed and draft files")
    if len({Path(p).name for p in actual}) != len(actual):
        fail("Duplicate reserved canonical report filename across tiers")
    for p in actual:
        if not draft_banner_ok(p, read(ROOT / p)):
            fail(f"{p}: missing prominent draft banner")
    for r in entries:
        if not report_path_ok(r["path"]):
            fail(f"inventory: invalid report path {r['path']}")
            continue
        path = ROOT / r["path"]
        if not path.is_file() or git_blob(path) != r["blob"]:
            fail(f"inventory: stale path or blob {r['path']}")
except (KeyError, TypeError, ValueError, OSError) as exc:
    fail(f"invalid report inventory: {exc}")
print("Structural QA only; no intelligence, KQL parser, Mermaid rendering, synthetic or tenant tests performed.")
for error in errors:
    print("FAIL:", error)
print(f"{len(errors)} structural error(s)")
if errors:
    sys.exit(1)
import subprocess
if subprocess.call([sys.executable, str(ROOT / "tools" / "check_detection_coverage.py")]):
    sys.exit(1)
sys.exit(subprocess.call([sys.executable, str(ROOT / "tools" / "check_v3.py")]))
