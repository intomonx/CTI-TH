# Legacy report migration ledger

Snapshot 28 Nov 2026 IST. Report URLs and original content preserved. Inventory is not evidence or quality certification. All reports remain PARTIAL for v2.0; no promotion to INTELLIGENCE REVIEWED, DETECTION VALIDATED or higher solely from this migration.

| Report | KQL blocks | Mermaid blocks | Staged source rows | Exact v2 headings | Status |
|---|---:|---:|---:|---:|---|
| [azure-apim-classic-mzk9-gh0](../Azure_APIM_Classic_MZK9-GH0_25%20NOV%202026.md) · [audit](azure-apim-classic-mzk9-gh0/README.md) | 11 | 7 | 4 | 0/24 | PARTIAL |
| [cisco-expressway-cve-2026-76466](../Cisco_Expressway_CVE-2026-76466_28%20NOV%202026.md) · [audit](cisco-expressway-cve-2026-76466/README.md) | 4 | 3 | 4 | 0/24 | PARTIAL |
| [danfoss-ak-sm-800a-cve-2023-25915](../Danfoss_AK-SM_800A_CVE-2023-25915_28%20NOV%202026.md) · [audit](danfoss-ak-sm-800a-cve-2023-25915/README.md) | 4 | 3 | 4 | 0/24 | PARTIAL |
| [drupal-core-cve-2026-136716](../Drupal_Core_CVE-2026-136716_28%20NOV%202026.md) · [audit](drupal-core-cve-2026-136716/README.md) | 6 | 3 | 4 | 0/24 | PARTIAL |
| [idunno-anticsrf-cve-2026-131914](../Idunno_AntiCsrf_CVE-2026-131914_28%20NOV%202026.md) · [audit](idunno-anticsrf-cve-2026-131914/README.md) | 6 | 2 | 8 | 0/24 | PARTIAL |
| [juniper-session-smart-cve-2026-103406](../Juniper_Session_Smart_CVE-2026-103406_28%20NOV%202026.md) · [audit](juniper-session-smart-cve-2026-103406/README.md) | 4 | 3 | 4 | 0/24 | PARTIAL |
| [monai-label-cve-2026-133968](../MONAI_Label_CVE-2026-133968_28%20NOV%202026.md) · [audit](monai-label-cve-2026-133968/README.md) | 5 | 3 | 4 | 0/24 | PARTIAL |
| [mitel-micollab-cve-2026-133323](../Mitel_MiCollab_CVE-2026-133323_27%20NOV%202026.md) · [audit](mitel-micollab-cve-2026-133323/README.md) | 25 | 9 | 9 | 0/24 | PARTIAL |
| [n-able-mailassure-cve-2026-134624](../N-able_MailAssure_CVE-2026-134624_28%20NOV%202026.md) · [audit](n-able-mailassure-cve-2026-134624/README.md) | 4 | 3 | 4 | 0/24 | PARTIAL |
| [optimizely-web-experimentation-cve-2026-132224](../Optimizely_Web_Experimentation_CVE-2026-132224_28%20NOV%202026.md) · [audit](optimizely-web-experimentation-cve-2026-132224/README.md) | 4 | 2 | 35 | 0/24 | PARTIAL |
| [polinrider-supply-chain](../PolinRider_Supply-Chain_27%20NOV%202026.md) · [audit](polinrider-supply-chain/README.md) | 17 | 9 | 15 | 0/24 | PARTIAL |
| [sap-netweaver-cve-2025-42884](../SAP_NetWeaver_Enterprise_Portal_CVE-2025-42884_28%20NOV%202026.md) · [audit](sap-netweaver-cve-2025-42884/README.md) | 5 | 3 | 4 | 0/24 | PARTIAL |
| [vmware-vcenter-cve-2026-123890](../VMware_vCenter_CVE-2026-123890_28%20NOV%202026.md) · [audit](vmware-vcenter-cve-2026-123890/README.md) | 6 | 3 | 19 | 0/24 | PARTIAL |
| [xen-orchestra-cve-2026-133469](../Xen_Orchestra_CVE-2026-133469_28%20NOV%202026.md) · [audit](xen-orchestra-cve-2026-133469/README.md) | 7 | 2 | 15 | 0/24 | PARTIAL |

## Remediation sequence

1. Independently re-research each report's public evidence and indicator categories; reconcile contradictions and supported versions/metrics. Record missing sources rather than claiming absence.
2. Migrate into 24 sections in place without losing original content or URLs, and establish stable Evidence/Scenario/Indicator/Hunt IDs.
3. Normalize source rows into verified CSV/JSON registers; source and classification review, historical windows, deduplication, link to scenarios and hunts. No staging exports as blocking lists.
4. Build scenario coverage matrices, improve scenario-specific and native hunts, and assign V0–V5 based on actual evidence. Extracted KQL files must be synchronized on every change.
5. Execute authorized offline structural/format tests and available parser/schema/synthetic checks, validate Mermaid rendering, document inaccessible checks and operational limits; do not promote automatically.

## Priority review

- Optimizely, Xen Orchestra, VMware: reconcile public campaign artifacts against source tables and precise validity windows; VMware has a previously disclosed contradictory early evidence statement that needs analyst reconciliation.
- Idunno: exposure hashes are not malicious indicators. Verify legacy-hash values and source dates separately.
- MONAI: current supported release and multiple CVEs must remain distinct; review clinical data integrity and telemetry assumptions.
- Appliances, SaaS and OT: native audit coverage and evidence acquisition must not be substituted with generic network queries.
- Mitel, PolinRider and APIM: preserve detailed original content and hunt logic during structural migration; re-evaluate per-hunt evidence and deployment maturity.
