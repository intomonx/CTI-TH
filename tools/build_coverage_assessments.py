#!/usr/bin/env python3
"""Write Sentinel / Defender XDR coverage assessments for v3 reports that lack one.

For every scenario and both platforms the decision follows what Microsoft telemetry
can actually see (validation/product-telemetry-classes.json):

  HOST       Defender XDR: exact-CVE DeviceTvmSoftwareVulnerabilities lookup for the
             exposure scenario (added to the report as a new hunt if absent).
             Sentinel: no native vulnerability inventory -> documented gap + native hunt.
  APPLIANCE  No Defender sensor; Sentinel may receive CEF/Syslog but has no field for
             the vulnerable build or exploitation -> documented gap + native hunt.
  SERVICE    Provider-side incident -> documented gap + native hunts.

Existing KQL already mapped to a scenario is kept as a KQL decision for its platform.
Every decision cites sources; validation stays NOT EXECUTED (no fixture engine).
Edits canonical records only. Afterwards run generate_reports.py --write,
sync_report_hashes.py and run_checks.py.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_reports import ROOT, blob, dump  # noqa: E402

CLASSES = json.loads((ROOT / "validation/product-telemetry-classes.json").read_text(encoding="utf-8"))
SRC = CLASSES["sources"]
TVM_LEARN = SRC["tvm_table"]
TVM_AZMON = "https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/devicetvmsoftwarevulnerabilities"
DEFENDER_TABLES = re.compile(r"^(Device\w+|Identity\w+|Email\w+|CloudAppEvents|UrlClickEvents|AlertInfo|AlertEvidence)$")
SCHEMAS = {p.stem for p in (ROOT / "tools/kql/schemas").glob("*.json")}
EXPOSURE = re.compile(r"expos|install|inventor|affected|version|build|release", re.I)


def klass(rid):
    for name, ids in CLASSES["classes"].items():
        if rid in ids:
            return name
    raise SystemExit(f"{rid}: not classified in validation/product-telemetry-classes.json")


def schema_url(table, platform):
    if DEFENDER_TABLES.match(table) and platform == "Defender XDR":
        return f"https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-{table.lower()}-table"
    if table.endswith("_CL"):
        return "https://learn.microsoft.com/en-us/azure/sentinel/data-connectors-reference"
    return f"https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/{table.lower()}"


def tables_in(kql):
    return sorted({t for t in re.findall(r"\b([A-Z][A-Za-z0-9_]+)\b", kql) if t in SCHEMAS})


def split_ids(value):
    return [x.strip() for x in re.split(r"[;,]", value or "") if x.strip()]


def tvm_fields(keys, rid, qid, product, cves, scenario, evidence, kql):
    cve_list = ", ".join(cves)
    values = [
        f"{qid} — Defender XDR exact-CVE exposure lookup",
        f"List onboarded devices where Defender Vulnerability Management maps {cve_list} to installed {product} software.",
        f"Hosts running an affected {product} build appear in DeviceTvmSoftwareVulnerabilities with the exact CVE ID.",
        f"{', '.join(evidence)}; schema {TVM_LEARN}",
        scenario,
        "Exposure artifact (CVE ID); no malicious indicator",
        "Exposure inventory; no ATT&CK technique asserted.",
        "Microsoft Defender XDR Advanced Hunting",
        "Defender for Endpoint with Defender Vulnerability Management. This table is not streamed to Microsoft Sentinel by the Defender XDR connector.",
        "DeviceTvmSoftwareVulnerabilities: DeviceId, DeviceName, OSPlatform, SoftwareVendor, SoftwareName, SoftwareVersion, CveId, VulnerabilitySeverityLevel, RecommendedSecurityUpdate (all string).",
        f"All onboarded devices; restrict to device groups that host {product} before triage. CVE list parameter: {cve_list}.",
        "Current assessment snapshot. Historical exposure needs retained build and deployment records (native investigation).",
        kql.strip(),
        "Any row is an exposure lead; group by device and version.",
        "One row per device, software and version with the recommended update; leads only, not compromise.",
        "Confirm the running build on the host, the vendor fixed boundary and the serving interval; hand confirmed hosts to the impact investigation.",
        "Stale assessment after patching, or a package present but not in use.",
        "Unonboarded hosts, unsupported distributions, containers, bundled or vendored copies, and software Defender Vulnerability Management does not inventory. An empty result is not evidence of absence.",
        "No suppression. Exclude a device only with dated evidence that it no longer runs the product.",
        f"A device with {cves[0]} in its assessment returns one row.",
        "A device assessed only for other CVEs returns no row.",
        "A device whose assessment has not run yet returns no row; its status stays unknown.",
        "V0 design; parser and schema binding are recorded in hunt validation; no fixture or tenant execution.",
        "Read-only Advanced Hunting access and a Defender Vulnerability Management licence.",
        "On demand during the incident, then after each remediation wave.",
        "Exposure priority per device; entities: device, software, version.",
        f"Hand affected devices to the {product} owner for patching and to the impact investigation; escalate any corroborated compromise to incident response.",
    ]
    if len(keys) != 27:
        raise ValueError("record hunt field set is not 27 fields")
    return dict(zip(keys, values))


def build(rec, cls, add_tvm):
    rid = rec["report_id"]
    title = rec["preamble"].split("\n", 1)[0].lstrip("# ").strip()
    product = title.split(" — ")[0].strip()
    cves = re.findall(r"CVE-\d{4}-\d{4,7}", title)
    def first_url(row):
        for key in ("source_url", "url", "direct_source", "source"):
            m = re.search(r"https://[^\s)\]\"']+", str(row.get(key, "")))
            if m:
                return m.group(0)
        m = re.search(r"https://[^\s)\]\"']+", json.dumps(row))
        return m.group(0) if m else ""
    ev_urls = {r["evidence_id"]: first_url(r) for r in rec["evidence"]["rows"]}
    rows = rec["scenarios"]["rows"]
    note = CLASSES["notes"].get(rid, "")
    hunts = {h["id"] for h in rec["hunts"]}
    qinv = rec["manifest"]["query_inventory"]
    added = None

    exposure_row = next((r for r in rows if EXPOSURE.search(" ".join(str(r.get(k, "")) for k in ("attack_behavior", "scenario", "telemetry")))), rows[0])
    has_tvm = any("DeviceTvmSoftwareVulnerabilities" in q["kql"] for q in rec["queries"])
    if cls == "HOST" and cves and not has_tvm and add_tvm:
        qid = f"{rid}-Q101"
        kql = ("DeviceTvmSoftwareVulnerabilities\n"
               f"| where CveId in~ ({', '.join(chr(34) + c + chr(34) for c in cves)})\n"
               "| summarize Devices = dcount(DeviceId), DeviceNames = make_set(DeviceName, 100),\n"
               "    Versions = make_set(SoftwareVersion, 20)\n"
               "    by CveId, SoftwareVendor, SoftwareName, VulnerabilitySeverityLevel, RecommendedSecurityUpdate\n"
               "| order by Devices desc\n")
        path = f"detections/Microsoft-Defender-XDR/{rid}/Q101.kql"
        evidence = split_ids(exposure_row.get("evidence_id")) or ["E01"]
        keys = list(rec["hunts"][0]["fields"].keys())
        rec["queries"].append({"id": qid, "path": path, "kql": kql})
        qinv.append({"id": qid, "path": path, "scenario_ids": [exposure_row["scenario_id"]],
                     "validation_status": "V0", "execution": "NOT EXECUTED"})
        rec["hunts"].append({"id": qid, "fields": tvm_fields(keys, rid, qid, product, cves, exposure_row["scenario_id"], evidence, kql)})
        rec["hunt_validation"].append({"hunt_id": qid, "maturity": "V0", "checks": [
            {"check": "KQL parser", "status": "NOT EXECUTED", "evidence": None, "blocker": "Pending tools/run_checks.py"},
            {"check": "schema validation", "status": "NOT EXECUTED", "evidence": None, "blocker": "Pending tools/run_checks.py"},
            {"check": "positive fixture", "status": "NOT EXECUTED", "evidence": None, "blocker": "No free offline KQL execution engine"},
            {"check": "negative fixture", "status": "NOT EXECUTED", "evidence": None, "blocker": "No free offline KQL execution engine"},
            {"check": "edge fixture", "status": "NOT EXECUTED", "evidence": None, "blocker": "No free offline KQL execution engine"},
            {"check": "independent logic review", "status": "NOT EXECUTED", "evidence": None, "blocker": "Awaiting independent reviewer"}],
            "tested_at": None, "limitations": "Exact-CVE exposure lookup; empty results are not evidence of absence."})
        exposure_row["hunt_id"] = "; ".join(split_ids(exposure_row.get("hunt_id")) + [qid])
        hunts.add(qid)
        block = (f"\n**Defender XDR exposure lookup ({qid}).** Where Defender Vulnerability Management runs, this query lists onboarded "
                 f"devices it assesses as affected by {', '.join(cves)}. Rows are exposure leads to confirm against the running build. "
                 "An empty result does not prove absence: unonboarded hosts, containers and bundled copies are not inventoried. "
                 f"Microsoft Sentinel does not receive this table, so Sentinel coverage relies on the native inventory investigation. "
                 f"Schema: [DeviceTvmSoftwareVulnerabilities]({TVM_LEARN}).\n\n```kql\n{kql}```\n")
        for s in rec["sections"]:
            if s["number"] == "07":
                body = s["markdown"].rstrip("\n")
                tail = re.search(r"\n*(<a name=\"[^\"]+\"></a>)$", body)  # keep the next section's anchor last
                if tail:
                    body = body[:tail.start()]
                s["markdown"] = body + "\n" + block + ("\n" + tail.group(1) + "\n" if tail else "") + "\n"
            if s["number"] == "17":
                s["markdown"] = s["markdown"].replace(
                    "Zero KQL blocks.",
                    f"One Defender XDR KQL exposure lookup ({qid}, section 07); behaviour stays with the native investigations.")
        added = qid

    qmap = {q["id"]: q for q in qinv}
    q_platform = {q["id"]: ("Sentinel" if "Sentinel" in (q.get("platform") or q["path"]) else "Defender XDR") for q in qinv}
    qtext = {q["id"]: q["kql"] for q in rec["queries"]}
    scenarios = []
    for row in rows:
        sid = row["scenario_id"]
        ev_ids = split_ids(row.get("evidence_id")) or [rec["evidence"]["rows"][0]["evidence_id"]]
        urls = [ev_urls[e] for e in ev_ids if ev_urls.get(e, "").startswith("https://")] or \
               [u for u in ev_urls.values() if u.startswith("https://")][:1]
        row_hunts = [h for h in split_ids(row.get("hunt_id")) if h in hunts]
        native = [h for h in row_hunts if h not in qmap] or [h for h in hunts if h not in qmap][:1]
        is_exposure = row is exposure_row
        telemetry = str(row.get("telemetry") or row.get("scenario") or product)
        platforms = {}
        for platform in ("Sentinel", "Defender XDR"):
            mapped = [q for q in qmap if q_platform[q] == platform and sid in qmap[q].get("scenario_ids", [])]
            if mapped:
                tabs = sorted({t for q in mapped for t in tables_in(qtext.get(q, ""))})
                platforms[platform] = {
                    "decision": "KQL",
                    "rationale": (f"Exact-CVE vulnerability inventory for host-installed {product}." if any("DeviceTvm" in qtext.get(q, "") for q in mapped)
                                  else f"Existing {platform} query mapped to this scenario on documented tables {', '.join(tabs) or 'listed in the query'}."),
                    "telemetry": ", ".join(tabs) or telemetry,
                    "source_urls": urls + [schema_url(t, platform) for t in tabs][:3],
                    "schema_urls": sorted({schema_url(t, platform) for t in tabs}) or [TVM_LEARN],
                    "hunt_ids": mapped,
                    "alternative": f"Native procedure(s) {', '.join(native)} confirm leads and cover hosts the query cannot see.",
                    "validation": "NOT EXECUTED"}
                continue
            if cls == "HOST" and platform == "Sentinel" and is_exposure:
                why = (f"Sentinel has no native installed-software vulnerability table: DeviceTvmSoftwareVulnerabilities is Defender XDR only "
                       f"and is not streamed by the Defender XDR connector. Exposure of {product} is established from owner inventory.")
                extra = [TVM_LEARN]
            elif cls == "HOST":
                why = (f"The cited sources describe no process, file, network or log artifact specific to exploitation of {product} for this scenario. "
                       f"A generic {platform} behaviour query on the host would not separate exploitation from normal use, so the native investigation "
                       f"is primary and {platform} data is a pivot on the hosts it identifies.")
                extra = []
            elif cls == "APPLIANCE":
                if platform == "Defender XDR":
                    why = f"No Defender for Endpoint sensor runs on {product}, so Defender XDR holds no inventory or event data from the device itself."
                else:
                    why = (f"{product} logs can reach Sentinel through CEF or Syslog (CommonSecurityLog, Syslog), but no documented field identifies the "
                           "vulnerable build or exploitation of this CVE. Forwarded admin and authentication events are corroboration inside the native procedure.")
                extra = [SRC["commonsecuritylog"], SRC["syslog"]] if platform == "Sentinel" else [SRC["mde_linux_requirements"]]
            else:
                why = (f"Provider-side incident. Customer {platform} data covers only the organisation's own identities, endpoints and API use, "
                       "not the provider's systems; the native investigations define what to review.")
                extra = []
            if note:
                why += " " + note
            platforms[platform] = {
                "decision": "NATIVE_OR_GAP",
                "rationale": why,
                "telemetry": telemetry,
                "source_urls": urls + extra,
                "schema_urls": [],
                "hunt_ids": native,
                "alternative": f"Native procedure(s) {', '.join(native)} (report section 16)"
                               + (f"; run {added} in Defender XDR where licensed." if added and platform == "Sentinel" and is_exposure else "."),
                "validation": "NOT EXECUTED"}
        scenarios.append({"scenario_id": sid, "evidence_ids": ev_ids, "platforms": platforms})

    report = rec["preamble"] + "".join(s["markdown"] for s in rec["sections"])
    rec["manifest"]["source_blob_sha"] = blob(report)
    return {"report_id": rid, "report_blob": blob(report), "method": "tools/build_coverage_assessments.py with validation/product-telemetry-classes.json",
            "class": cls, "scenarios": scenarios}, added


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report-id", action="append")
    ap.add_argument("--no-tvm", action="store_true", help="do not add Defender XDR exposure lookups")
    args = ap.parse_args()
    inv_path = ROOT / "validation/report-inventory.json"
    inv = json.loads(inv_path.read_text(encoding="utf-8"))
    done = 0
    for rec_path in sorted((ROOT / "intelligence").glob("*.json")):
        rec = json.loads(rec_path.read_text(encoding="utf-8"))
        rid = rec["report_id"]
        if rec.get("schema_version") != "3.0" or (args.report_id and rid not in args.report_id):
            continue
        out = ROOT / f"validation/{rid}/coverage-assessment.json"
        if out.exists():
            continue
        assessment, added = build(rec, klass(rid), not args.no_tvm)
        rec_path.write_text(dump(rec), encoding="utf-8")
        out.write_text(dump(assessment), encoding="utf-8")
        for r in inv["report_inventory"]:
            if r["id"] == rid:
                r["queries"] = len(rec["queries"])
        done += 1
        print(f"{rid}: {assessment['class']}" + (f", added {added}" if added else ""))
    inv["kql_blocks"] = sum(r["queries"] for r in inv["report_inventory"])
    inv_path.write_text(json.dumps(inv, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{done} coverage assessment(s) written")


if __name__ == "__main__":
    raise SystemExit(main())
