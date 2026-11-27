# Offline structural QA

Run from repository root: `python3 tools/check_repository.py`. Python standard library only; no network access, no execution of KQL/Mermaid, no production access. The script checks fence/details balance, explicit anchors, JSON parsing, extracted-query consistency and paired source-row CSV/JSON consistency. It is a foundation, not the full v2 gate; separate IOC attribution, KQL parser/schema, Mermaid rendering, scenario coverage, secret scanning, broken links and environment validations are still required.

The [structural workflow](../.github/workflows/cti-structural-qa.yml) uses read-only contents permissions and no credentials or production access. Exact report Git blob and KQL block multiset checks prevent silent drift; source-row CSV/JSON pairs must remain synchronized. This does not enforce full publication readiness. Review workflow run results separately; no CI execution is claimed simply by creating it.

For migrated reports, structural checks enforce ordered 00–23 sections, v2 navigation anchors and candidate scenario/evidence/query ID integrity. Passing these checks does not establish full source reconciliation or the 27-field hunt review.

Canonical layout checks reject unexpected root Markdown, noncanonical manifest/source paths, and inventory path/hash drift.
