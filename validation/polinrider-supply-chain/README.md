# polinrider-supply-chain — v2.0 report review

[Report](../../reports/PolinRider_Supply-Chain_27%20NOV%202026.md) · [Manifest](manifest.json) · [Scenario coverage](scenario-coverage.csv) · [Candidate evidence](source-evidence.csv) · [Indicator source records](../../indicators/polinrider-supply-chain/source-rows.json) · [SOC playbook](../../playbooks/polinrider-supply-chain.md)

24/24 sections present; original code bodies and anchors preserved. **PARTIAL content assurance**; no detection validation or intelligence promotion.

| Query | Original heading | Inferred platform | Maturity |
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

- Primary source and indicator-category reconciliation not performed in this migration.
- Evidence IDs and scenario matrix are candidates derived from existing report; independent source evidence and full denominator review required.
- Normalize and validate source IOC/IOA rows, stable individual indicator IDs and exact historical validity.
- Per-hunt 27-field review, ATT&CK verification, parser/schema/synthetic, Mermaid rendering and authorized environment tests pending.
