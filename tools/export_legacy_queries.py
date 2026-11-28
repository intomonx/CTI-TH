#!/usr/bin/env python3
"""Materialize historical query copies outside the repository."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    target = parser.parse_args().output.resolve()
    if target.is_relative_to(ROOT):
        parser.error("Output must be outside the repository")
    registry = json.loads((ROOT / "detections/library/registry.json").read_text(encoding="utf-8"))
    planned = {}
    for group in registry["groups"]:
        source = (ROOT / group["canonical_path"]).resolve()
        if not source.is_relative_to(ROOT / "detections/library"):
            raise ValueError("Invalid canonical query path")
        data = source.read_bytes()
        actual = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        if actual != group["git_blob_sha"]:
            raise ValueError("Canonical query hash mismatch")
        for name in group["retired_exports"]:
            path = (target / name).resolve()
            if not path.is_relative_to(target) or path in planned:
                raise ValueError("Invalid or duplicate export path")
            if path.exists() and path.read_bytes() != data:
                raise ValueError(f"Refusing to overwrite different content: {path}")
            planned[path] = data
    for path, data in planned.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            path.write_bytes(data)
    print(f"Verified or materialized {len(planned)} historical query copies outside repository")

if __name__ == "__main__":
    main()
