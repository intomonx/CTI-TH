#!/usr/bin/env python3
"""Run every no-cost check on every report and record the real results.

Checks (per report, bound to the current report blob):
  structural QA       tools/check_repository.py (repository-wide)
  KQL parser          Kusto language service syntax diagnostics for every fenced KQL block
  KQL schema binding  semantic binding against tools/kql/schemas (Microsoft table definitions)
  Mermaid render      every fenced diagram rendered in local Chrome
  primary sources     CVE record retrieval, CNA CVSS statements and CISA KEV dates
  detection fixtures  recorded NOT EXECUTED with blocker: no free offline KQL execution engine
  native procedures   recorded NOT EXECUTED with blocker: needs access to the product itself

Writes validation/check-results.json, replaces each report's check_attempts in
state/verification.json (previous attempts move to check_attempt_history), and for
KQL hunts in v3 records writes revision-bound parser/schema evidence and updates the
hunt validation record. Never changes gates, tiers, maturity or approvals.

Setup once: (cd tools/qa && npm install). Needs node and Chrome (CHROME env var).
"""
import argparse
import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QA = ROOT / "tools" / "qa"
SCHEMAS = ROOT / "tools" / "kql" / "schemas"
KQL_RE = re.compile(r"^```(?:kql|kusto)[ \t]*\r?\n([\s\S]*?)^```[ \t]*$", re.M | re.I)
MERMAID_RE = re.compile(r"^```mermaid[ \t]*\r?\n([\s\S]*?)^```[ \t]*$", re.M)
CVE_RE = re.compile(r"CVE-\d{4}-\d{4,7}")
KEV_URL = "https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json"
CVE_URL = "https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/{y}/{b}xxx/{c}.json"
KEV_PATTERNS = (
    re.compile(r"(CVE-\d{4}-\d{4,7}) as exploited and records (\d{4}-\d{2}-\d{2}) as the inclusion date and (\d{4}-\d{2}-\d{2}) as the catalog due date"),
    re.compile(r"()CISA added this issue on (\d{4}-\d{2}-\d{2})()"),
    re.compile(r"()Catalog addition (\d{4}-\d{2}-\d{2}), due (\d{4}-\d{2}-\d{2})"),
)
CVSS_RE = re.compile(r"CVSS (?:3\.[01]|4\.0) (\d+\.\d) \(`(CVSS:[^`]+)`\)")
FIXTURE_BLOCKER = ("No free offline KQL execution engine: the Kusto language service parses and binds "
                   "but does not execute queries, and paid or emulator runtimes are excluded by policy §0.2.")
FIXTURE_NEXT = ("Run tests/<id>/fixtures.json in a free Azure Data Explorer personal cluster or an "
                "authorized Log Analytics workspace once the owner signs in; record revision-bound evidence.")


def now():
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def git_blob(path):
    data = path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def save(rel, data):
    (ROOT / rel).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def node(script, payload):
    if not (QA / "node_modules").is_dir():
        return None, "tools/qa/node_modules missing: run (cd tools/qa && npm install)"
    args = ["node", str(QA / script)] + ([str(SCHEMAS)] if script == "kql_check.js" else [])
    proc = subprocess.run(args, input=json.dumps(payload), capture_output=True, text=True, cwd=QA)
    if proc.returncode:
        return None, (proc.stderr or proc.stdout).strip()[:300]
    return json.loads(proc.stdout), None


def fetch_json(url, cache):
    if url in cache:
        return cache[url]
    try:
        with urllib.request.urlopen(url, timeout=60) as resp:
            cache[url] = (resp.status, json.loads(resp.read().decode("utf-8")))
    except Exception as exc:  # network refusal is recorded, never hidden
        cache[url] = (getattr(exc, "code", None) or str(exc)[:120], None)
    return cache[url]


def attempt(check, status, method, result, blocker=None, next_action=None, when=None):
    entry = {"check": check, "status": status, "attempted_at_utc": when or now(), "method": method, "result": result}
    if status in ("PARTIAL", "NOT EXECUTED", "FAIL"):
        entry["blocker"] = blocker or result
        entry["next_action"] = next_action or "Fix the reported finding and re-run tools/run_checks.py."
    return entry


def source_check(text, cache, kev):
    cves = CVE_RE.findall(text.split("\n", 1)[0])
    if not cves:
        return attempt("primary source lookup", "PARTIAL", "CVE record and KEV comparison",
                       "No CVE in the report title; incident sources are web pages that are not machine-checkable here.",
                       "Non-CVE primary sources need a manual read-back.",
                       "Re-read each cited incident source and confirm the claims it supports.")
    lead, problems, checked = cves[0], [], 0
    y, n = lead.split("-")[1], int(lead.split("-")[2])
    status, record = fetch_json(CVE_URL.format(y=y, b=n // 1000, c=lead), cache)
    if record is None:
        _, idinfo = fetch_json(f"https://cveawg.mitre.org/api/cve-id/{lead}", cache)
        state = (idinfo or {}).get("state", "unknown")
        in_kev = [c for c in cves if kev and c in kev]
        if state == "RESERVED":
            return attempt("primary source lookup", "PARTIAL", "cvelistV5 record, CVE Services ID state and CISA KEV",
                           f"{lead} is RESERVED in CVE Services; no CVE record is published yet. "
                           f"KEV lists {', '.join(in_kev) or 'none of the title CVEs'}.",
                           "CVE record not yet published; CVSS and affected versions cannot be checked against it.",
                           "Rely on the vendor advisory cited in the report; re-run when the CVE record is published.")
        return attempt("primary source lookup", "NOT EXECUTED", "fetch CVE record", f"CVE record fetch returned {status}",
                       f"CVE record for {lead} unavailable ({status}; ID state {state}).", "Retry, or use the vendor advisory.")
    metrics = []
    for blk in [record["containers"].get("cna", {})] + record["containers"].get("adp", []):
        for m in blk.get("metrics", []):
            for k, v in m.items():
                if k.startswith("cvss"):
                    metrics.append((float(v.get("baseScore", -1)), v.get("vectorString")))
    for score, vector in CVSS_RE.findall(text):
        checked += 1
        if (float(score), vector) not in metrics:
            problems.append(f"CVSS {score} {vector} not in CVE record")
    if kev is not None:
        for pat in KEV_PATTERNS:
            for m in pat.finditer(text):
                cve, added, due = m.group(1) or lead, m.group(2), m.group(3)
                checked += 1
                row = kev.get(cve)
                if not row:
                    problems.append(f"{cve} claimed in KEV but absent")
                elif row["dateAdded"] != added or (due and row["dueDate"] != due):
                    problems.append(f"{cve} KEV dates {added}/{due} differ from {row['dateAdded']}/{row['dueDate']}")
    result = (f"{lead} CVE record retrieved; {checked} CVSS/KEV statement(s) compared; "
              + (f"{len(problems)} mismatch(es): " + "; ".join(problems) if problems else "all match"))
    return attempt("primary source lookup", "FAIL" if problems else "PASS",
                   "cvelistV5 record and CISA KEV catalog comparison", result,
                   "; ".join(problems) or None, "Correct the mismatched statements from the primary record.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="print the summary without writing files")
    args = ap.parse_args()
    when = now()
    inv = load("validation/report-inventory.json")["report_inventory"]
    texts = {r["id"]: (ROOT / r["path"]).read_text(encoding="utf-8") for r in inv}
    blobs = {r["id"]: git_blob(ROOT / r["path"]) for r in inv}

    kql_in = [{"id": f"{rid}#{i}", "kql": b} for rid, t in texts.items() for i, b in enumerate(KQL_RE.findall(t), 1)]
    mm_in = [{"id": f"{rid}#{i}", "code": b} for rid, t in texts.items() for i, b in enumerate(MERMAID_RE.findall(t), 1)]
    kql_out, kql_err = node("kql_check.js", kql_in) if kql_in else ({"results": [], "engine": "n/a"}, None)
    mm_out, mm_err = node("mermaid_check.js", mm_in) if mm_in else ({"results": [], "engine": "n/a"}, None)
    qa = subprocess.run([sys.executable, str(ROOT / "tools" / "check_repository.py")], capture_output=True, text=True)
    qa_line = next((l for l in qa.stdout.splitlines() if "structural error" in l), "no summary line")
    cache = {}
    kev_status, kev_doc = fetch_json(KEV_URL, cache)
    kev = {v["cveID"]: v for v in kev_doc["vulnerabilities"]} if kev_doc else None
    kev_version = kev_doc.get("catalogVersion") if kev_doc else f"unavailable ({kev_status})"

    by_report = {}
    for res in (kql_out or {}).get("results", []):
        by_report.setdefault(res["id"].split("#")[0], {"kql": [], "mermaid": []})["kql"].append(res)
    for res in (mm_out or {}).get("results", []):
        by_report.setdefault(res["id"].split("#")[0], {"kql": [], "mermaid": []})["mermaid"].append(res)

    results, summary = {}, {"reports": len(inv)}
    for r in inv:
        rid, attempts = r["id"], []
        rep = by_report.get(rid, {"kql": [], "mermaid": []})
        attempts.append(attempt("structural QA", "PASS" if qa.returncode == 0 else "FAIL",
                                "python3 tools/check_repository.py", f"exit {qa.returncode}; {qa_line}", when=when))
        n_kql = len(KQL_RE.findall(texts[rid]))
        if not n_kql:
            attempts.append(attempt("KQL parser", "NOT APPLICABLE", "count fenced KQL blocks",
                                    "Report contains no KQL blocks; hunts are native procedures.", when=when))
        elif kql_out is None:
            attempts.append(attempt("KQL parser", "NOT EXECUTED", "Kusto language service", kql_err, kql_err,
                                    "Install tools/qa dependencies and re-run.", when=when))
        else:
            syn = [x["id"] for x in rep["kql"] if x["syntax_errors"]]
            sem = {x["id"]: [e["msg"] for e in x["semantic_errors"]] for x in rep["kql"] if x["semantic_errors"]}
            attempts.append(attempt("KQL parser", "FAIL" if syn else "PASS", kql_out["engine"] + " syntax diagnostics",
                                    f"{n_kql} block(s); {len(syn)} with syntax errors" + (f": {', '.join(syn)}" if syn else ""), when=when))
            attempts.append(attempt("KQL schema binding", "FAIL" if sem else "PASS",
                                    kql_out["engine"] + " ParseAndAnalyze against tools/kql/schemas",
                                    f"{n_kql} block(s) bound; {len(sem)} with semantic errors"
                                    + (": " + "; ".join(f"{k}: {v[0][:100]}" for k, v in sem.items()) if sem else ""),
                                    when=when))
        n_mm = len(MERMAID_RE.findall(texts[rid]))
        if not n_mm:
            attempts.append(attempt("Mermaid render", "NOT APPLICABLE", "count fenced Mermaid blocks", "No diagrams.", when=when))
        elif mm_out is None:
            attempts.append(attempt("Mermaid render", "NOT EXECUTED", "local Chrome render", mm_err, mm_err,
                                    "Install tools/qa dependencies and set CHROME.", when=when))
        else:
            bad = [f"{x['id']}: {x['error']}" for x in rep["mermaid"] if not x["ok"]]
            attempts.append(attempt("Mermaid render", "FAIL" if bad else "PASS", mm_out["engine"],
                                    f"{n_mm} diagram(s); {len(bad)} failed" + (": " + "; ".join(bad) if bad else ""), when=when))
        attempts.append(source_check(texts[rid], cache, kev) | {"attempted_at_utc": when})
        attempts.append(attempt("detection fixtures", "NOT EXECUTED", "fixture runner capability check",
                                "Fixtures defined but not executable offline.", FIXTURE_BLOCKER, FIXTURE_NEXT, when=when))
        attempts.append(attempt("native procedures", "NOT EXECUTED", "access check",
                                "Native product procedures need product consoles, logs or appliances.",
                                "No access to the affected product or the owner's environment.",
                                "Owner or service owner runs the section 16 procedure and records the outcome.", when=when))
        results[rid] = {"report_blob": blobs[rid], "attempts": attempts}
        for a in attempts:
            summary.setdefault(a["check"], {}).setdefault(a["status"], 0)
            summary[a["check"]][a["status"]] += 1

    doc = {"checked_at_utc": when, "kev_catalog": kev_version,
           "engines": {"kql": (kql_out or {}).get("engine", kql_err), "mermaid": (mm_out or {}).get("engine", mm_err)},
           "schemas": sorted(p.stem for p in SCHEMAS.glob("*.json")), "summary": summary, "reports": results}
    for check, counts in summary.items():
        if not isinstance(counts, dict):
            continue
        print(f"{check:22} " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    if args.dry_run:
        return 0

    save("validation/check-results.json", doc)
    ver = load("state/verification.json")
    for e in ver["entries"]:
        res = results.get(e["report_id"])
        if not res:
            continue
        if e.get("check_attempts"):
            e.setdefault("check_attempt_history", []).append(
                {"report_blob": e.get("check_attempts_blob"), "attempts": e["check_attempts"]})
        e["check_attempts"] = res["attempts"]
        e["check_attempts_blob"] = res["report_blob"]
    save("state/verification.json", ver)

    # Revision-bound per-hunt parser/schema evidence for KQL hunts in v3 records.
    written = 0
    for rec_path in sorted((ROOT / "intelligence").glob("*.json")):
        rec = json.loads(rec_path.read_text(encoding="utf-8"))
        rid = rec["report_id"]
        if rid not in results or not rec.get("queries"):
            continue
        status = {a["check"]: a for a in results[rid]["attempts"]}
        blocks = {x["id"]: x for x in by_report.get(rid, {}).get("kql", [])}
        block_by_text = {b: f"{rid}#{i}" for i, b in enumerate(KQL_RE.findall(texts[rid]), 1)}
        changed = False
        for q in rec["queries"]:
            res = blocks.get(block_by_text.get(q["kql"], ""))
            hv = next((h for h in rec["hunt_validation"] if h["hunt_id"] == q["id"]), None)
            if res is None or hv is None:
                continue
            for check, errs in (("KQL parser", res["syntax_errors"]), ("schema validation", res["semantic_errors"])):
                ev_rel = f"validation/{rid}/evidence/{q['id']}-{check.replace(' ', '-')}.json"
                ok = not errs
                ev = {"report_id": rid, "report_blob": blobs[rid], "hunt_id": q["id"], "check": check,
                      "status": "PASS" if ok else "FAIL", "executed_at_utc": when, "engine_version": kql_out["engine"],
                      "method": "syntax diagnostics" if check == "KQL parser" else "ParseAndAnalyze against tools/kql/schemas",
                      "result": "no errors" if ok else "; ".join(e["msg"] for e in errs)[:500]}
                (ROOT / ev_rel).parent.mkdir(parents=True, exist_ok=True)
                save(ev_rel, ev)
                written += 1
                entry = {"check": check, "status": ev["status"], "evidence": ev_rel, "blocker": None if ok else ev["result"]}
                for i, c in enumerate(hv["checks"]):
                    if c["check"] == check:
                        hv["checks"][i] = entry
                        break
                else:
                    hv["checks"].append(entry)
                changed = True
            hv["tested_at"] = when
        if changed:
            rec_path.write_text(json.dumps(rec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote validation/check-results.json, check_attempts for {len(results)} reports, {written} per-hunt evidence file(s)")
    print("Regenerate views next: python3 tools/generate_reports.py --write")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
