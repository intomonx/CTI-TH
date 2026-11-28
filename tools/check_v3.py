#!/usr/bin/env python3
"""v3 offline data, integrity and duplicate checks. Not intelligence or detection validation."""
import csv
import json
from pathlib import Path
from urllib.parse import urlparse
from generate_reports import ROOT, run, blob

def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def schema_errors(value, schema, path="$"):
    # Implements only the keywords used by the repository's current schemas.
    types = {"object": dict, "array": list, "string": str, "null": type(None)}
    allowed = schema.get("type", [])
    if isinstance(allowed, str):
        allowed = [allowed]
    if allowed and not any(t in types and isinstance(value, types[t]) for t in allowed):
        yield f"{path}: type mismatch"
        return
    if "enum" in schema and value not in schema["enum"]:
        yield f"{path}: enum mismatch"
    if isinstance(value, str):
        if len(value) < schema.get("minLength", 0):
            yield f"{path}: empty string"
        if schema.get("format") == "uri":
            url = urlparse(value)
            if url.scheme not in ("https", "http") or not url.netloc:
                yield f"{path}: invalid source URL"
    if isinstance(value, dict):
        properties = schema.get("properties", {})
        for k in schema.get("required", []):
            if k not in value:
                yield f"{path}: missing {k}"
        if schema.get("additionalProperties") is False and set(value) - set(properties):
            yield f"{path}: unexpected properties {sorted(set(value)-set(properties))}"
        for k in value.keys() & properties.keys():
            yield from schema_errors(value[k], properties[k], f"{path}.{k}")
    if isinstance(value, list) and "items" in schema:
        for i, item in enumerate(value):
            yield from schema_errors(item, schema["items"], f"{path}[{i}]")

def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def main():
    errors = run()
    ind_schema = read("schemas/indicator.schema.json")
    hunt_schema = read("schemas/validation-manifest.schema.json")
    for path in sorted((ROOT / "indicators").glob("*/indicators.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data, list):
                raise ValueError("Expected indicator array")
            peer = rows(path.with_suffix(".csv"))
            if len(peer) != len(data):
                raise ValueError("CSV and JSON count differ")
            seen = set()
            manifest = read(f"validation/{path.parent.name}/manifest.json")
            evidence = {x["evidence_id"] for x in rows(ROOT / "validation" / path.parent.name / "source-evidence.csv")}
            scenarios = {x["scenario_id"] for x in rows(ROOT / "validation" / path.parent.name / "scenario-coverage.csv")}
            hunts = {x["id"] for x in manifest.get("query_inventory", []) + manifest.get("native_hunts", [])}
            for i, item in enumerate(data):
                errs = list(schema_errors(item, ind_schema, f"{path.parent.name}[{i}]"))
                errors.extend(errs)
                if errs:
                    continue
                ident = item["indicator_id"]
                if ident in seen:
                    errors.append(f"{path}: duplicate ID {ident}")
                seen.add(ident)
                if not set(item["evidence_ids"]) <= evidence or not set(item["scenario_ids"]) <= scenarios:
                    errors.append(f"{path}: unknown evidence/scenario reference {ident}")
                # Legacy reviewed manifests may encode native inventory differently.
                if path.parent.name == "apache-http-server-cve-2026-119618" and not set(item["hunt_ids"]) <= hunts:
                    errors.append(f"{path}: unknown hunt reference {ident}")
                expected = {k: json.dumps(v, ensure_ascii=False, separators=(",", ":")) if isinstance(v, list) else "" if v is None else str(v) for k, v in item.items()}
                actual = dict(peer[i])
                for k, v in item.items():
                    if isinstance(v, list):
                        actual[k] = json.dumps(json.loads(actual[k]), ensure_ascii=False, separators=(",", ":"))
                if actual != expected:
                    errors.append(f"{path}: CSV/JSON mismatch {ident}")
        except (ValueError, KeyError, TypeError, OSError) as exc:
            errors.append(f"{path}: {exc}")
    for path in (ROOT / "validation").glob("*/hunt-validation.json"):
        items = json.loads(path.read_text(encoding="utf-8"))
        for item in items:
            errors.extend(schema_errors(item, hunt_schema, str(path)))
        record = read(f"intelligence/{path.parent.name}.json")
        if {x["hunt_id"] for x in items} != {h["id"] for h in record["hunts"]}:
            errors.append(f"{path}: hunt validation coverage mismatch")
    registry = read("detections/library/registry.json")
    managed = set()
    for group in registry["groups"]:
        p = ROOT / group["canonical_path"]
        if not p.is_file() or blob(p.read_text(encoding="utf-8")) != group["git_blob_sha"]:
            errors.append(f"Canonical query drift: {p}")
            continue
        for name in group["retired_exports"]:
            if name in managed or (ROOT / name).exists():
                errors.append(f"Retired duplicate restored or mapped twice: {name}")
            managed.add(name)
            rid = Path(name).parent.name
            manifest = read(f"validation/{rid}/manifest.json")
            matches = [q for q in manifest["query_inventory"] if q.get("historical_export_path") == name]
            if len(matches) != 1 or matches[0]["path"] != group["canonical_path"] or matches[0].get("shared_hunt_id") != group["id"] or matches[0].get("shared_hunt_version") != group["version"]:
                errors.append(f"Missing or incorrect shared hunt reference: {name}")
    hashes = {}
    for path in sorted((ROOT / "detections").rglob("*.kql")):
        key = blob(path.read_text(encoding="utf-8"))
        if key in hashes:
            errors.append(f"Duplicate KQL: {path.relative_to(ROOT)} and {hashes[key]}")
        else:
            hashes[key] = path.relative_to(ROOT)
    inv = read("validation/report-inventory.json")
    registry = read("state/report-registry.json")
    pairs = [(x["id"], x["path"]) for x in registry["reports"]]
    if len(pairs) != len(set(x[0] for x in pairs)) or set(pairs) != {(x["id"], x["path"]) for x in inv["report_inventory"]}:
        errors.append("Report identity registry differs from inventory")
    print(f"v3 data QA: {len(managed)} retired duplicate query references")
    for error in errors:
        print("FAIL:", error)
    print(f"{len(errors)} v3 data error(s); no live or parser validation performed")
    return bool(errors)

if __name__ == "__main__":
    raise SystemExit(main())
