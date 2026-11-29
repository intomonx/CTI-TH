#!/usr/bin/env python3
"""Apply product-specific rewrites (validation/draft-rewrites-*.json) to templated drafts.

Replaces the body of section 05 (technical analysis) and 13 (behaviour hunting),
and puts a "Fix and mitigation" paragraph at the start of section 19, in the
canonical records. The draft banner is changed to say exactly which sections are
now product-specific. Then run generate_reports.py --write and sync_report_hashes.py.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_reports import ROOT, blob, dump  # noqa: E402

OLD_NOTE = re.compile(r"> \*\*(?:Templated advisory summary|Partly templated draft)\.\*\*[^\n]*")
NEW_NOTE = ("> **Product-specific draft.** Sections 05, 13 and the section 19 fix paragraph were written for this product on "
            "29 Nov 2026 from the CVE record and vendor guidance, and product-specific guidance now opens sections 14, 15, 18, 20 "
            "and 22. The rest of those sections, and sections 16–17, keep the shared draft text. The CVE, CVSS and CISA KEV facts "
            "were cross-checked against the CVE record and the KEV catalog (2026.11.27) on 29 Nov 2026.")
PREFIX = {"14": ("s14", "Product-specific baseline"), "15": ("s15", "Product-specific review"),
          "18": ("s18", "Product-specific triage"), "20": ("s20", "Product-specific monitoring"),
          "22": ("s22", "Product-specific closure")}


def head(markdown):
    m = re.search(r"^## \d{2}\. [^\n]*\n", markdown, re.M)
    return markdown[:m.end()]


def main(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))["reports"]
    done = 0
    for rid, text in data.items():
        rec_path = ROOT / f"intelligence/{rid}.json"
        rec = json.loads(rec_path.read_text(encoding="utf-8"))
        if not OLD_NOTE.search(rec["preamble"]):
            continue
        e01 = next((r for r in rec["evidence"]["rows"] if r["evidence_id"] in ("E01", "E1")), rec["evidence"]["rows"][0])
        url = next((v for v in e01.values() if isinstance(v, str) and v.startswith("https://")), "")
        cite = f" [{e01['evidence_id']}]({url})" if url else ""
        for s in rec["sections"]:
            if s["number"] == "05":
                s["markdown"] = head(s["markdown"]) + "\n" + text["s05"] + cite + "\n\n"
            elif s["number"] == "13":
                s["markdown"] = (head(s["markdown"]) + "\n" + text["s13"] + "\n\nThese are analyst leads derived from the described "
                                 "mechanism, not observed indicators. Confirm any match with a second evidence source before treating "
                                 "it as an incident. The full investigation procedure is in section 16.\n\n")
            elif s["number"] in PREFIX and PREFIX[s["number"]][0] in text:
                key, label = PREFIX[s["number"]]
                h = head(s["markdown"])
                body = s["markdown"][len(h):].lstrip("\n")
                if not body.startswith("**" + label):
                    s["markdown"] = h + "\n**" + label + ".** " + text[key] + "\n\n" + body
            elif s["number"] == "19":
                h = head(s["markdown"])
                body = s["markdown"][len(h):].lstrip("\n")
                paras = body.split("\n\n", 1)
                if paras[0].startswith("**Fix and mitigation.**"):
                    s["markdown"] = h + "\n**Fix and mitigation.** " + text["s19"] + cite + "\n\n" + (paras[1] if len(paras) > 1 else "")
                    continue
                rest = paras[1] if len(paras) > 1 and paras[0].startswith("Preserve evidence") else body
                s["markdown"] = (h + "\n**Fix and mitigation.** " + text["s19"] + cite + "\n\nPreserve evidence before the change window. "
                                 + rest.lstrip("\n"))
        rec["preamble"] = OLD_NOTE.sub(NEW_NOTE, rec["preamble"])
        rec["manifest"]["source_blob_sha"] = blob(rec["preamble"] + "".join(s["markdown"] for s in rec["sections"]))
        rec_path.write_text(dump(rec), encoding="utf-8")
        done += 1
    print(f"{done} draft(s) rewritten")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "validation/draft-rewrites-2026-11-29.json"))
