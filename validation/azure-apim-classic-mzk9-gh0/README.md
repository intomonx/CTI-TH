# azure-apim-classic-mzk9-gh0 — legacy report audit

[Original report](../../Azure_APIM_Classic_MZK9-GH0_25%20NOV%202026.md) · [Inventory manifest](manifest.json) · [Indicator source rows](../../indicators/azure-apim-classic-mzk9-gh0/source-rows.json)

**PARTIAL — not certified against v2.0.** This read-only inventory was produced from Git blob `ad9e35193ca4474ca6a7a198720f7517fb0c6b4f` on 28 Nov 2026 IST; no source re-research or per-hunt testing occurred.

| Item | Result |
|---|---|
| KQL code blocks | 11 |
| Mermaid blocks | 7 |
| Indicator source table rows (not IOC count) | 4 |
| Exact v2 heading format | 0/24 |
| Fences | PASS |
| Explicit anchors | PASS |
| Details balance | PASS |

## Query inventory

| ID | Source heading | Platform (inferred) | Review status |
|---|---|---|---|
| [Q001](../../detections/Unclassified/azure-apim-classic-mzk9-gh0/Q001.kql) | DETECTION ENGINEERING / 08 — Hunt 01 / Inventory and coverage | Unclassified | UNASSESSED |
| [Q002](../../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q002.kql) | Check that the watchlist and telemetry are populated | Microsoft-Sentinel | UNASSESSED |
| [Q003](../../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q003.kql) | Check that the watchlist and telemetry are populated | Microsoft-Sentinel | UNASSESSED |
| [Q004](../../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q004.kql) | Inspect actual operation names before deploying rules | Microsoft-Sentinel | UNASSESSED |
| [Q005](../../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q005.kql) | DETECTION ENGINEERING / 09 — Hunt 02 / Administrative bursts | Microsoft-Sentinel | UNASSESSED |
| [Q006](../../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q006.kql) | DETECTION ENGINEERING / 10 — Hunt 03 / Novel callers and sources | Microsoft-Sentinel | UNASSESSED |
| [Q007](../../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q007.kql) | DETECTION ENGINEERING / 11 — Hunt 04 / Secret access and changes | Microsoft-Sentinel | UNASSESSED |
| [Q008](../../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q008.kql) | 05 Key Vault audit: reads and enumeration | Microsoft-Sentinel | UNASSESSED |
| [Q009](../../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q009.kql) | 06 Entra service principals and managed identities | Microsoft-Sentinel | UNASSESSED |
| [Q010](../../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q010.kql) | 07 New source for APIM subscription-key identifier | Microsoft-Sentinel | UNASSESSED |
| [Q011](../../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q011.kql) | 08 Graph requests by exposed application identities | Microsoft-Sentinel | UNASSESSED |

## Outstanding gates

- Full independent source and indicator-category reconciliation not performed in repository migration.
- Legacy headings not certified against 24-section master template; content-preserving migration and review required.
- Evidence/Scenario/Hunt/Indicator referential integrity and scenario denominator require analyst mapping.
- Individual maturity, parser/schema verification, executed synthetic tests, Mermaid rendering and authorized tenant backtesting not performed.
- Source-row extracts are not normalized IOC/IOA feeds; final schema validation and cross-artifact synchronization pending.
