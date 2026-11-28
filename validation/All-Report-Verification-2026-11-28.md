# CTI-TH — all-report verification, 28 Nov 2026

**Scope:** all 111 registered reports (28 in `reports/`, 83 in `drafts/reports/`) at `main` commit `047914e` (the v4.2 force-push, 12:52 IST). Re-run after the force-push: every report finding is unchanged from the earlier run on `ec087b4`.
**Method:** read-only. Repository QA tools; a structural audit of every report; key facts compared with primary data pulled today: CISA KEV catalog v2026.11.27, NVD CVE API (all 108 CVEs retrieved), FIRST EPSS; HTTP reachability of all 450 cited URLs.
**Not done:** KQL parser and schema execution (a request to install the Kusto parser was blocked in this session), Mermaid rendering, tenant tests, a line-by-line re-read of every claim against vendor advisories. No report text was changed (see "What this revision changed"). No approval is granted by this review.

## Verdict summary

| Verdict | Count | Where |
|---|---|---|
| BLOCKER (tier or location violates policy) | 13 | all in `reports/` |
| FACT ERROR (contradicted by a primary source) | 5 | 2 in `reports/`, 3 in drafts |
| GAP (completeness only, no contradiction found) | 40 | 12 in `reports/`, 28 in drafts |
| No defect found by these checks | 53 | all drafts |

"No defect found" does not mean verified for promotion. Every report still needs the independent source re-read that §3.4 requires.

## Repository-level findings

1. **CI on `main` failed — fixed in this revision.** `tools/check_repository.py` exited 1. Eight intelligence records use an old shape (`id` instead of `report_id`): apache-roller, checkpoint, geoserver, gpustack, litellm, openssh, php2shell, synology. `generate_reports.py` failed on the same eight. They are now wrapped losslessly in the v3 contract (reports byte-identical; original record kept under `legacy_record`), and all QA passes.
2. **Detection-coverage gate stays open.** 108 frozen legacy findings, plus 3 awaiting independent review (Outlook, SharePoint CVE-2026-65660, SQL Server CVE-2019-1068). `--require-backlog-clear` exits 1.
3. **No `state/approvals.json` exists.** No report has a recorded approval for Reviewed status.
4. **Stale verification state.** Mitel's `current_blob` recorded a v2.1 verifier edit (commit PENDING) that is not on `main`. The entry now records the actual blob and the discrepancy.
5. Inventory, registry and index agree: 111 IDs, no path drift, every report indexed. No secret patterns found. All internal links and anchors resolve.

## BLOCKER — 13 reports in `reports/`

**Ten draft-tier reports are in `reports/`.** Each carries a `PROVISIONAL — EXTERNAL VERIFICATION PENDING` banner, but §3.1 says drafts belong in `drafts/reports/`. The reports are Apache Roller, Barracuda, Check Point Gaia, GeoServer, GPUStack, LiteLLM, Microsoft Outlook, OpenSSH, PHP2Shell and Synology.
- Eight of them (all except Barracuda and Outlook) use the same thin 192-line template. They have no gate table in §00 (the gates appear only in §21). Their hunts live only in the JSON record, with zero KQL and no in-report 27-field hunts.
- Nine of them (all except Barracuda) say KEV is "not independently verified", yet every one is in CISA KEV. Barracuda states its KEV dates correctly, so its only blocker is location.

| Report | KEV added | Due | NVD CVSS |
|---|---|---|---|
| Apache Roller CVE-2026-129448 | 2026-11-20 | 2026-11-23 | 9.8 |
| Check Point Gaia CVE-2026-123039 | 2026-11-13 | 2026-11-16 | 7.8 |
| GeoServer CVE-2026-129243 | 2026-11-27 | 2026-11-30 | no NVD record yet |
| GPUStack CVE-2026-102895 | 2026-11-09 | 2026-11-12 | 9.8 |
| LiteLLM CVE-2026-40217 | 2026-11-18 | 2026-12-02 | 8.8 |
| Microsoft Outlook CVE-2026-124194 | 2026-11-10 | 2026-11-24 | 6.5 |
| OpenSSH CVE-2026-123158 | 2026-11-09 | 2026-11-12 | 8.1 |
| PHP2Shell CVE-2026-109618 | 2026-10-26 | 2026-10-29 | 9.2 / 9.8 |
| Synology CVE-2024-10441 | 2026-11-18 | 2026-11-21 | 9.8 |

- **Synology:** KEV marks known ransomware campaign use, but the report says "no inferred ransomware classification".

**Three reports claim INTELLIGENCE REVIEWED without the five gates passing.** §17 says any gate at PARTIAL blocks Reviewed.
- **Traefik CVE-2026-137481:** its own release gate records validation PARTIAL.
- **Apache HTTP Server CVE-2026-119618:** its §21 gate table records Validation Partial. §23 also has no direct URLs (they are only in §02).
- **WP Rocket CVE-2026-125812:** no five-gate result is recorded anywhere.

The core facts of these three do match NVD and the CNA records:
- Apache: 2.4.55–2.4.70, fixed in 2.4.71, CISA ADP 8.1.
- Traefik: below 2.11.62 and 3.7.18, plus 3.8.0-rc.1; CVSS 4.0 7.8 and 3.1 9.3.
- WP Rocket: below 3.24.2, CVSS 9.8.

The defect is the tier, not the facts.

## FACT ERROR — 5 reports

- **Drupal Core CVE-2026-136716** (`reports/`): says the CVE is not in KEV as of 25 Nov. CISA added it on 27 Nov 2026, due 30 Nov. The KEV corroboration also cites a third-party tracker (breachbriefing.com) rather than CISA. NVD now lists CVSS 9.8, and the report says none is available.
- **Danfoss AK-SM 800A CVE-2023-25915** (`reports/`): cites a `goodfriends.workers.dev` "mirror" of CISA ICSA-26-328-03 instead of cisa.gov. That is an untrusted proxy domain, and it returned HTTP 429. NVD lists 8.8 and 9.9, and the report states no CVSS.
- **Fortinet FortiSandbox CVE-2026-25089** (draft): states CVSS 3.1 **9.1**, but the vector it quotes scores **9.8** as a base score. That matches Fortinet PSIRT's base 9.8 in NVD, so 9.1 looks like the temporal score.
- **Fortinet appliance CVE-2025-61624** (draft): the same problem. It states 5.4, but the vector's base score is 6.0 (NVD 6.0 and 6.5).
- **REDCap CVE-2026-90817** (draft): one cited source returns HTTP 404 (the ccts.uic.edu terms PDF).

## GAP — 40 reports (no contradiction, but incomplete)

- **29 reports state no CVSS score where NVD now publishes one.** Most say "not verified", which was true when they were written. They can now be filled from NVD.
- **Many reports omit an NVD-assigned CWE.** Usually the report cites the CNA's CWE instead; that is not necessarily wrong.
- **Twelve legacy `reports/` files** (Azure APIM, Cisco Expressway, Idunno, Juniper, MONAI, Mitel, N-able, Optimizely, PolinRider, SAP, vCenter, Xen Orchestra): no five-gate table in §00 and no 27-field hunt layout. These are already in the frozen legacy backlog (status PARTIAL).
- Three drafts (1Password, Hex.pm, IBM Aspera) use a hunt-table layout my checker could not parse. A manual look found hunt tables present.

## Verified correct (sample of what passed)

- **KEV:** for the other 93 KEV-listed CVEs, the reports' stated KEV dates match the catalog, or the report correctly records the listing.
- **CVSS:** every stated score other than the two Fortinet cases above matches an NVD-listed score.
- **Not in KEV, as the reports imply:** WP Rocket, Traefik, Apache HTTP Server, Hex.pm and Java (catalog v2026.11.27).
- **Links:** 388 of 450 cited URLs return 200. 58 return 403 from bot protection (GitHub advisories, Cisco, Adobe, NHS and similar); these are not broken links and need a manual check.

## What this revision changed

- `intelligence/` — 8 legacy-shape records migrated to v3; companion artifacts generated with `tools/generate_reports.py --write`. Report Markdown is unchanged.
- `state/verification.json` — a `current_revision_review` for all 111 reports: current blob, gate results, errata and next action. Earlier assessments are kept in `assessment_history`. Every report is recorded as NOT VERIFIED; no gate is marked PASS and no approval is written.

## Why report text was not edited in this revision

Under v4.2 (§0.1 and `tools/check_detection_coverage.py`), any change to a report's text or path makes it a revised report. A revised report fails CI unless it has a complete Sentinel and Defender XDR coverage assessment, and it cannot close without executed parser, schema and fixture tests. Those tests could not run in this session. The errata, location moves and tier corrections are therefore recorded per report in `state/verification.json` and listed below, to be applied in each report's full remediation revision.

## Remaining actions (per report, in the remediation revision)

1. Move the 10 PROVISIONAL reports to `drafts/reports/` (a non-destructive `git mv` with index, registry and inventory updates).
2. Relabel Traefik, Apache HTTP Server and WP Rocket PROVISIONAL, or record evidence that all five gates PASS.
3. Correct the KEV, ransomware and CVSS facts above, and replace the workers.dev and third-party KEV citations with cisa.gov.
4. Run the KQL parser, schema and fixture tests, then re-verify each revision independently.
