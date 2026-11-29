#!/usr/bin/env python3
"""Move citation links that spill into an extra, invisible table cell.

GitHub drops cells beyond the header width, so a row such as
``| a | b | c | d | [E01](url)`` silently hides its citation. This tool moves
those trailing citation-only cells to a "Source:" line under the table.

It edits canonical v3 records (intelligence/*.json) and refreshes their
manifest hash; run ``generate_reports.py --write`` and ``sync_report_hashes.py``
afterwards. Use ``--check`` to report affected records without writing.
Content-preserving: only the position of the citation changes.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_reports import ROOT, blob, dump  # noqa: E402

SEP = re.compile(r"^\s*\|?\s*:?-{3}")
CITE_ONLY = re.compile(r"^\s*(\[E\d+\]\([^)\s]+\)\s*)+$")


def split_cells(line):
    s = line.strip()
    s = s[1:] if s.startswith("|") else s
    s = s[:-1] if s.endswith("|") else s
    masked = re.sub(r"`[^`]*`", lambda m: "X" * len(m.group(0)), s)
    cells, start = [], 0
    for i, ch in enumerate(masked):
        if ch == "|" and (i == 0 or masked[i - 1] != "\\"):
            cells.append(s[start:i])
            start = i + 1
    cells.append(s[start:])
    return cells


def fix_markdown(md):
    lines = md.split("\n")
    out, header, pending, fence, changed = [], None, [], False, 0
    for i, line in enumerate(lines):
        if line.startswith("```"):
            fence = not fence
        is_row = not fence and line.strip().startswith("|")
        if not is_row:
            if pending:
                out.extend(["", "Source: " + " ".join(pending)])
                pending = []
                if line.strip():
                    out.append("")
            header = None
            out.append(line)
            continue
        if header is None:
            if i + 1 < len(lines) and SEP.match(lines[i + 1]):
                header = len(split_cells(line))
            out.append(line)
            continue
        cells = split_cells(line)
        if not SEP.match(line) and len(cells) == header + 1 and CITE_ONLY.match(cells[-1]):
            pending.append(cells[-1].strip())
            line = "| " + " | ".join(c.strip() for c in cells[:-1]) + " |"
            changed += 1
        out.append(line)
    if pending:
        out.extend(["", "Source: " + " ".join(pending)])
    return "\n".join(out), changed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    total = 0
    for path in sorted((ROOT / "intelligence").glob("*.json")):
        rec = json.loads(path.read_text(encoding="utf-8"))
        n = 0
        for s in rec.get("sections", []):
            s["markdown"], c = fix_markdown(s["markdown"])
            n += c
        if not n:
            continue
        total += n
        print(f"{rec['report_id']}: {n} row(s)")
        if not args.check:
            report = rec["preamble"] + "".join(s["markdown"] for s in rec["sections"])
            rec["manifest"]["source_blob_sha"] = blob(report)
            path.write_text(dump(rec), encoding="utf-8")
    print(f"{total} spilled citation cell(s)")
    return 1 if (args.check and total) else 0


if __name__ == "__main__":
    raise SystemExit(main())
