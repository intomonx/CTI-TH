# Offline structural QA

Run from repository root: `python3 tools/check_repository.py`. Python standard library only; no network access, no execution of KQL/Mermaid, no production access. The script checks fence/details balance, explicit anchors, JSON parsing, extracted-query consistency and paired source-row CSV/JSON consistency. It is a foundation, not the full v2 gate; separate IOC attribution, KQL parser/schema, Mermaid rendering, scenario coverage, secret scanning, broken links and environment validations are still required.
