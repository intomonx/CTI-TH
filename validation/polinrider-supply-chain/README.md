# polinrider-supply-chain — legacy report audit

[Original report](../../PolinRider_Supply-Chain_27%20NOV%202026.md) · [Inventory manifest](manifest.json) · [Indicator source rows](../../indicators/polinrider-supply-chain/source-rows.json)

**PARTIAL — not certified against v2.0.** This read-only inventory was produced from Git blob `32621b1b41aec3e1ac3f63563753bdcc7e47c883` on 28 Nov 2026 IST; no source re-research or per-hunt testing occurred.

| Item | Result |
|---|---|
| KQL code blocks | 17 |
| Mermaid blocks | 9 |
| Indicator source table rows (not IOC count) | 15 |
| Exact v2 heading format | 0/24 |
| Fences | PASS |
| Explicit anchors | PASS |
| Details balance | PASS |

## Query inventory

| ID | Source heading | Platform (inferred) | Review status |
|---|---|---|---|
| [Q001](../../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q001.kql) | Hunt 01 / Developer runtime inventory | Microsoft-Defender-XDR | UNASSESSED |
| [Q002](../../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q002.kql) | Hunt 02 / Python to Node.js process lineage | Microsoft-Defender-XDR | UNASSESSED |
| [Q003](../../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q003.kql) | Hunt 03 / Reported C2 and shared blockchain-service correlation | Microsoft-Defender-XDR | UNASSESSED |
| [Q004](../../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q004.kql) | Hunt 04 / Loader hashes and suspicious source changes | Microsoft-Defender-XDR | UNASSESSED |
| [Q005](../../detections/Unclassified/polinrider-supply-chain/Q005.kql) | Hunt 05 / Force-push and repository audit | Unclassified | UNASSESSED |
| [Q006](../../detections/Unclassified/polinrider-supply-chain/Q006.kql) | Hunt 06 / Push webhook force flag — payload test | Unclassified | UNASSESSED |
| [Q007](../../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q007.kql) | Hunt 07 / Rare developer-runtime destinations | Microsoft-Defender-XDR | UNASSESSED |
| [Q008](../../detections/Microsoft-Sentinel/polinrider-supply-chain/Q008.kql) | Hunt 08 / Novel Entra user sign-in sources | Microsoft-Sentinel | UNASSESSED |
| [Q009](../../detections/Microsoft-Sentinel/polinrider-supply-chain/Q009.kql) | Hunt 09 / Rare service principal sources and credentials | Microsoft-Sentinel | UNASSESSED |
| [Q010](../../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q010.kql) | Hunt 10 / Potential credential-access command lines | Microsoft-Defender-XDR | UNASSESSED |
| [Q011](../../detections/Microsoft-Sentinel/polinrider-supply-chain/Q011.kql) | Hunt 11 / Identity persistence and privilege changes | Microsoft-Sentinel | UNASSESSED |
| [Q012](../../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q012.kql) | Hunt 12 / Remote logons from developer context | Microsoft-Defender-XDR | UNASSESSED |
| [Q013](../../detections/Microsoft-Sentinel/polinrider-supply-chain/Q013.kql) | Hunt 13 / Cloud administrative actions | Microsoft-Sentinel | UNASSESSED |
| [Q014](../../detections/Microsoft-Sentinel/polinrider-supply-chain/Q014.kql) | Hunt 14 / Key Vault access and changes | Microsoft-Sentinel | UNASSESSED |
| [Q015](../../detections/Microsoft-Sentinel/polinrider-supply-chain/Q015.kql) | Hunt 15 / Blob downloads and potential exfiltration | Microsoft-Sentinel | UNASSESSED |
| [Q016](../../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q016.kql) | Hunt 16 / Post-remediation recurrence | Microsoft-Defender-XDR | UNASSESSED |
| [Q017](../../detections/Microsoft-Sentinel/polinrider-supply-chain/Q017.kql) | POL-H17 / Historical campaign IP matching at the network boundary | Microsoft-Sentinel | UNASSESSED |

## Outstanding gates

- Full independent source and indicator-category reconciliation not performed in repository migration.
- Legacy headings not certified against 24-section master template; content-preserving migration and review required.
- Evidence/Scenario/Hunt/Indicator referential integrity and scenario denominator require analyst mapping.
- Individual maturity, parser/schema verification, executed synthetic tests, Mermaid rendering and authorized tenant backtesting not performed.
- Source-row extracts are not normalized IOC/IOA feeds; final schema validation and cross-artifact synchronization pending.
