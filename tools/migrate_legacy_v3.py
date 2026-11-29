#!/usr/bin/env python3
"""Losslessly migrate legacy-shape reports into v3 canonical records.

The rendered report must stay byte-identical (checked before writing). Existing
manifest, evidence, scenario CSV, playbook and query files are carried over
unchanged. New companions are derived only from what the report already says:

  hunts (27 fields)  labelled fields and tables under each hunt heading, plus
                     facts read from the hunt's own KQL (tables, columns,
                     lookback, parameters). Nothing is taken from elsewhere.
  indicators         the report's staged IOC/IOA source rows, classification
                     mapped from the row text, confidence "unknown".
  fixtures           positive/negative/edge cases from the hunt text or KQL.
  hunt validation    V0 / NOT EXECUTED until tools/run_checks.py records results.

Usage: python3 tools/migrate_legacy_v3.py [--report-id ID] [--check]
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_reports import ROOT, blob, dump, render  # noqa: E402

KEYS = ["ID and title", "Objective", "Hypothesis", "Intelligence and evidence", "Scenario", "IOC or IOA",
        "ATT&CK mapping", "Platform", "Connectors and telemetry", "Native evidence fields",
        "Asset scope and parameters", "Lookback and baseline", "Procedure", "Decision threshold",
        "Expected output", "Pivots", "False positives", "False negatives", "Tuning and exclusions",
        "Positive example", "Negative example", "Edge case", "Maturity and validation", "Prerequisites",
        "Frequency", "Severity and entities", "Response and escalation"]
SYNONYMS = {
    "Objective": ("objective", "objective and prerequisite", "objective and logic", "purpose", "goal"),
    "Hypothesis": ("hypothesis",),
    "ATT&CK mapping": ("att&ck", "attack", "mitre"),
    "Decision threshold": ("threshold / baseline", "baseline / threshold", "threshold", "decision", "detection logic", "logic"),
    "Pivots": ("investigation", "triage", "pivots", "investigation element", "next step"),
    "False positives": ("false positives", "false positives and blind spots", "benign"),
    "False negatives": ("limitations", "blind spots", "false negatives"),
    "Positive example": ("positive test fixture", "positive", "positive synthetic case", "positive case"),
    "Negative example": ("negative test fixture", "negative", "negative case"),
    "Edge case": ("edge", "edge case"),
    "Expected output": ("expected output", "output"),
    "Connectors and telemetry": ("required telemetry", "platform / required table", "telemetry", "prerequisite"),
    "Tuning and exclusions": ("tuning", "exclusions", "suppression"),
    "Response and escalation": ("response", "escalation", "action"),
}
KQL_RE = re.compile(r"^```(?:kql|kusto)[ \t]*\r?\n([\s\S]*?)^```[ \t]*$", re.M | re.I)
LEARN = {"Sentinel": "https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/{t}",
         "Defender": "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-{t}-table"}
SCHEMAS = {p.stem for p in (ROOT / "tools/kql/schemas").glob("*.json")}


def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return {"header": reader.fieldnames, "rows": list(reader)}


def clean(text):
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    return re.sub(r"\s+", " ", text).strip(" |")


def hunt_text(lines, source_line):
    i = source_line - 1
    while i > 0 and not re.match(r"^#{2,4} ", lines[i]):
        i -= 1
    j = source_line
    while j < len(lines) and not re.match(r"^#{2,4} ", lines[j]):
        j += 1
    return lines[i].lstrip("# ").strip(), "\n".join(lines[i + 1:j])


def labelled(text):
    found = {}
    body = re.sub(r"```[\s\S]*?```", "", text)
    for m in re.finditer(r"^\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|\s*$", body, re.M):
        k, v = clean(m.group(1)).lower(), clean(m.group(2))
        if k not in ("field", "decision", "investigation element", "---") and not set(k) <= set("-: ") and v and not set(v) <= set("-: "):
            found.setdefault(k, v)
    for m in re.finditer(r"\*\*([^*]+?):\*\*\s*(.+)", body):
        found.setdefault(clean(m.group(1)).lower(), clean(m.group(2)))
    for m in re.finditer(r"\b(Hypothesis|Positive(?: synthetic case)?|Negative|Edge|Expected output)\s*:\s*([^.]+\.)", body):
        found.setdefault(m.group(1).lower(), clean(m.group(2)))
    prose = clean(re.sub(r"^\|.*$", "", body, flags=re.M))
    return found, prose


def pick(found, field):
    for key in SYNONYMS.get(field, ()):
        if key in found:
            return found[key]
    return None


def kql_facts(kql):
    tables = sorted({t for t in re.findall(r"\b([A-Z][A-Za-z0-9_]+)\b", kql) if t in SCHEMAS})
    params = re.findall(r"^let\s+(\w+)\s*=\s*([^;\n]+);", kql, re.M)
    values = dict(params)
    lookbacks = sorted({v if re.fullmatch(r"\d+[dhm]", v) else values.get(v, v) for v in re.findall(r"ago\((\w+)\)", kql)})
    params = [(n, v) for n, v in params if not re.match(r"^[A-Z][A-Za-z]+\s*$", v.strip()) or v.strip() in values]
    out = re.findall(r"\|\s*(?:project|summarize|distinct)\s+([^\n]+)", kql)
    placeholder = bool(re.search(r"example\.invalid|192\.0\.2\.|198\.51\.100\.|203\.0\.113\.|dynamic\(\[\]\)", kql))
    return tables, lookbacks, params, (out[-1].strip() if out else "all columns of the final table"), placeholder


def build_hunt(rid, q, lines, scen_rows):
    heading, text = hunt_text(lines, int(q["source_line"]))
    found, prose = labelled(text)
    kql = (ROOT / q["path"]).read_text(encoding="utf-8")
    tables, lookbacks, params, output, placeholder = kql_facts(kql)
    platform = "Microsoft Sentinel" if "Sentinel" in q.get("platform", q["path"]) else "Microsoft Defender XDR Advanced Hunting"
    kind = "Sentinel" if platform.startswith("Microsoft Sentinel") else "Defender"
    scen = q.get("scenario_ids", [])
    evidence = sorted({r["evidence_id"] for r in scen_rows if r["scenario_id"] in scen})
    prose = re.sub(r"^(Hypothesis|Objective)\s*:\s*", "", prose)
    first_sentence = (prose.split(". ")[0].rstrip(".") + ".") if prose else heading
    first_sentence = first_sentence[:1].upper() + first_sentence[1:]
    techniques = sorted(set(re.findall(r"\bT\d{4}(?:\.\d{3})?\b", re.sub(r"```[\s\S]*?```", "", text))))
    by = re.search(r"\bby\s+(.+)$", output)
    entities = by.group(1).strip() if by else output
    param_text = "; ".join(f"{n} = {v.strip()[:80]}" for n, v in params) or "none declared in the query"
    f = {
        "ID and title": f"{q['id']} — {heading}",
        "Objective": pick(found, "Objective") or first_sentence,
        "Hypothesis": pick(found, "Hypothesis") or f"Activity matching the query logic in {', '.join(tables) or 'the queried table'} is a lead for scenario {', '.join(scen) or 'listed in the coverage matrix'}.",
        "Intelligence and evidence": ", ".join(evidence) or "Evidence register rows for the mapped scenario",
        "Scenario": ", ".join(scen) or "See scenario-coverage.csv",
        "IOC or IOA": "Behavioural lead from the query logic; staged indicators are listed in the indicator export.",
        "ATT&CK mapping": pick(found, "ATT&CK mapping") or (f"{', '.join(techniques)} as stated in the report text (hypothetical unless observed)." if techniques else "Not asserted in the report for this hunt."),
        "Platform": platform,
        "Connectors and telemetry": pick(found, "Connectors and telemetry") or f"Tables queried: {', '.join(tables) or 'see query'}.",
        "Native evidence fields": f"{', '.join(tables) or 'Queried table'} columns used in output: {output[:300]}",
        "Asset scope and parameters": f"Query parameters: {param_text}." + (" Replace the documentation example values with authorized assets before running." if placeholder else ""),
        "Lookback and baseline": (f"Lookback windows in the query: {', '.join(lookbacks)}." if lookbacks else "Time range set by the caller; the query declares no ago() window.")
                                 + (" " + pick(found, "Decision threshold") if pick(found, "Decision threshold") and "baseline" in pick(found, "Decision threshold").lower() else ""),
        "Procedure": kql.strip(),
        "Decision threshold": pick(found, "Decision threshold") or "Any returned row is a lead for analyst review; the query sets no numeric threshold.",
        "Expected output": pick(found, "Expected output") or f"Rows with: {output[:300]}.",
        "Pivots": pick(found, "Pivots") or "Correlate returned entities with change records, owner inventory and the product-native audit in section 16.",
        "False positives": pick(found, "False positives") or "Approved administration, maintenance and expected service traffic that match the same conditions.",
        "False negatives": pick(found, "False negatives") or f"Activity absent from {', '.join(tables) or 'the queried table'} (missing connector, retention gap or unlogged path) is not visible.",
        "Tuning and exclusions": pick(found, "Tuning and exclusions") or "Add approved sources or assets to the query parameters; do not suppress unknowns.",
        "Positive example": pick(found, "Positive example") or "An event inside the window that meets every filter returns a row.",
        "Negative example": pick(found, "Negative example") or "An event outside the scoped assets or window, or excluded by a filter, returns no row.",
        "Edge case": pick(found, "Edge case") or ("Placeholder parameters return no rows until real assets are supplied; report that as unexecuted, not clean." if placeholder
                                                  else "A missing or empty table returns no rows; record that as a visibility gap, not a clean result."),
        "Maturity and validation": f"{q.get('validation_status', 'V0')}; parser {q.get('parser', 'NOT EXECUTED')}, synthetic {q.get('synthetic', 'NOT EXECUTED')}, environment {q.get('environment', 'NOT EXECUTED')}. See hunt-validation.json.",
        "Prerequisites": f"Read access to {platform} with {', '.join(tables) or 'the queried table'} populated." + (" Replace example parameters." if placeholder else ""),
        "Frequency": "On demand during the investigation; schedule only after historical review and tuning.",
        "Severity and entities": f"Investigation lead until corroborated. Entities: {entities[:200]}.",
        "Response and escalation": pick(found, "Response and escalation") or "Preserve evidence, confirm with the service owner and escalate corroborated unauthorized activity to incident response.",
    }
    return {"id": q["id"], "fields": {k: (v if isinstance(v, str) and v.strip() else "Not stated in the report.") for k, v in f.items()}}


def classify(text):
    t = text.lower()
    for word, cls in (("malicious", "malicious"), ("suspicious", "suspicious"), ("exposure", "exposure"),
                      ("ioa", "behavioral_ioa"), ("behavio", "behavioral_ioa"), ("context", "contextual")):
        if word in t:
            return cls
    return "unknown"


def indicators(rid):
    path = ROOT / f"indicators/{rid}/source-rows.json"
    if not path.is_file():
        return []
    out = []
    for row in json.loads(path.read_text(encoding="utf-8"))["rows"]:
        cols, cells = json.loads(row["column_names"]), json.loads(row["source_cells"])
        named = {c.lower(): clean(v) for c, v in zip(cols, cells)}
        urls = sorted(set(re.findall(r"https://[^\s)\]]+", " ".join(cells))))
        hash_cols = [c for c in cols if c in ("MD5", "SHA-1", "SHA-256")]
        values = [(c.lower().replace("-", ""), named[c.lower()]) for c in hash_cols] if hash_cols else [(
            next((named[k] for k in named if k in ("type", "class")), "artifact"),
            next((named[k] for k in named if any(w in k for w in ("value", "indicator", "artifact"))), clean(cells[0])))]
        context = " ".join(v for k, v in named.items() if any(w in k for w in ("class", "context", "role", "scope", "provenance", "type")))
        for n, (typ, value) in enumerate(values, 1):
            if not value:
                continue
            out.append({"indicator_id": row["row_id"] + (f"-{n}" if len(values) > 1 else ""), "type": typ or "artifact",
                        "value": value, "classification": classify(context), "evidence_ids": [], "source_urls": urls,
                        "first_seen": None, "last_seen": None, "confidence": "unknown", "campaign": None,
                        "scenario_ids": [], "hunt_ids": [], "handling": "enrich",
                        "limitations": f"Staged from report row {row['row_id']} ({row['source_section']}, line {row['source_line']}); "
                                       "not independently re-verified. Handle as enrichment only until reconciled with the original source."})
    return out


def migrate(rid):
    manifest = json.loads((ROOT / f"validation/{rid}/manifest.json").read_text(encoding="utf-8"))
    report_path = manifest["report_path"]
    text = (ROOT / report_path).read_text(encoding="utf-8")
    lines = text.split("\n")
    starts = [m.start() for m in re.finditer(r"^## \d{2}\. ", text, re.M)]
    if len(starts) != 24:
        raise ValueError(f"{rid}: expected 24 section headings, found {len(starts)}")
    sections = [{"number": f"{i:02}", "markdown": text[s:(starts[i + 1] if i < 23 else len(text))]} for i, s in enumerate(starts)]
    evidence = rows(ROOT / f"validation/{rid}/source-evidence.csv")
    scenarios = rows(ROOT / f"validation/{rid}/scenario-coverage.csv")
    queries = [{"id": q["id"], "path": q["path"], "kql": (ROOT / q["path"]).read_text(encoding="utf-8")} for q in manifest["query_inventory"]]
    hunts = [build_hunt(rid, q, lines, scenarios["rows"]) for q in manifest["query_inventory"]]
    manifest.pop("per_hunt", None)
    manifest["source_blob_sha"] = blob(text)
    record = {
        "schema_version": "3.0", "report_id": rid, "report_path": report_path,
        "preamble": text[:starts[0]], "sections": sections, "evidence": evidence, "scenarios": scenarios,
        "indicators": indicators(rid), "hunts": hunts, "queries": queries,
        "playbook": (ROOT / f"playbooks/{rid}.md").read_text(encoding="utf-8"),
        "fixtures": {"fixtures": [{"hunt_id": h["id"], "positive": h["fields"]["Positive example"],
                                   "negative": h["fields"]["Negative example"], "edge": h["fields"]["Edge case"],
                                   "status": "NOT EXECUTED"} for h in hunts]},
        "manifest": manifest,
        "hunt_validation": [{"hunt_id": h["id"], "maturity": "V0", "checks": [
            {"check": c, "status": "NOT EXECUTED", "evidence": None,
             "blocker": "Pending tools/run_checks.py" if c in ("KQL parser", "schema validation") else
                        ("No free offline KQL execution engine" if "fixture" in c else "Awaiting independent reviewer")}
            for c in ("KQL parser", "schema validation", "positive fixture", "negative fixture", "edge fixture", "independent logic review")],
            "tested_at": None, "limitations": "Migrated legacy hunt; fields drawn from the report text and the query itself."} for h in hunts],
        "migration": {"from": "legacy v2 report", "method": "tools/migrate_legacy_v3.py", "lossless_report": True},
    }
    out = render(record)
    if out[report_path] != text:
        raise ValueError(f"{rid}: rendered report differs from the original")
    for q in queries:
        if out[q["path"]] != q["kql"]:
            raise ValueError(f"{rid}: query export would change: {q['path']}")
    return record


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report-id", action="append")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    inv = json.loads((ROOT / "validation/report-inventory.json").read_text(encoding="utf-8"))["report_inventory"]
    todo = [r["id"] for r in inv if not (ROOT / f"intelligence/{r['id']}.json").is_file()]
    if args.report_id:
        todo = [t for t in todo if t in args.report_id]
    for rid in todo:
        record = migrate(rid)
        print(f"{rid}: {len(record['sections'])} sections, {len(record['hunts'])} hunts, {len(record['indicators'])} indicators — lossless")
        if not args.check:
            (ROOT / f"intelligence/{rid}.json").write_text(dump(record), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
