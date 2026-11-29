# v4.0 publication readiness checkpoint — 28 November 2026 (IST)

> [!NOTE]
> Historical checkpoint (v4.0, 28 Nov 2026, 27 reports). Counts and blockers here are out of date. Current status: [report inventory](report-inventory.json), [verification state](../state/verification.json) and the [29 Nov repair record](repair-2026-11-29.md).

- Repository census head: `6a3a7c0cc788c67b68b55b481b67d78ab1428cc7`.
- Main policy blob `a79ca776244b69cf2906c06b912f5c9834b07098` differs from scheduler pin. Pinned commit `cbdac7db28e3466e717caad84811bfd0cde9c345`, blob `7c75b9a390fda0fedda809bf37a0ccb68a1a123b`, retrieved and verified. Main change adds delegated verifier (§3.4); not applied by this run. Scheduler repin requires explicit approval.
- Census: 27 registered reports, 10 legacy PROVISIONAL paths under reports/, no draft reports. No root report files identified.
- Read and parsed 11 canonical JSON records. Apache HTTP Server record matches initial required key, 24-section object and 27-field hunt shape checks; this is not full validation. Ten provisional records fail all three initial shape checks. Missing fields: report_id, schema_version, report_path, preamble, manifest, queries, scenarios, hunt_validation, playbook, fixtures. Affected IDs: apache-roller-cve-2026-129448, barracuda-nov-2026, checkpoint-cve-2026-123039, geoserver-nov-2026, gpustack-cve-2026-102895, litellm-cve-2026-40217, openssh-cve-2026-123158, outlook-cve-2026-124194, php2shell, synology-cve-2024-10441.
- Generator currently requires reports/ parent; structural checker likewise restricts manifest paths, indicator source paths and inventory to reports/. Correct all in a scoped pilot with regression tests before moving reports or publishing drafts. Do not blindly rename fields, infer evidence or upgrade maturity.
- Primary sources refreshed for Hex.pm, 1Password and SoftwareOK; candidate queue remains RESEARCHING. CISA Nov 27 alert could not be accessed. Full source reconciliation, semantic dedup, parser, schema validation beyond initial shape checks, secret scan, fixtures, Mermaid and tenant tests NOT EXECUTED. Repository code was inspected, not executed.
- Next: losslessly map one canonical record, test exact regeneration and draft-aware path checks on benign fixtures; preserve legacy URLs until validated migration is authorized. No report or approval changes in this checkpoint.
