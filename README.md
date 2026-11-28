# CTI & Threat Hunting

Evidence-backed defensive intelligence, SOC hunting, DFIR and detection engineering. [Master instructions v2.1](templates/Master-Scheduled-Task-Instructions.md) govern this repository. All 17 reports now follow the 24-section v2.0 structure under the dedicated `reports/` directory. Content assurance is tracked separately.

## Report index

[Browse all reports](reports/index.md). Original root URLs have moved; historical versions remain in Git history.

| Report | v2.0 status |
|---|---|
| [Azure APIM Classic MZK9-GH0](reports/Azure_APIM_Classic_MZK9-GH0_25%20NOV%202026.md) | 24/24 sections; evidence and detection review PARTIAL |
| [Cisco Expressway CVE-2026-76466](reports/Cisco_Expressway_CVE-2026-76466_28%20NOV%202026.md) | 24/24 sections; evidence and detection review PARTIAL |
| [Danfoss AK-SM 800A CVE-2023-25915](reports/Danfoss_AK-SM_800A_CVE-2023-25915_28%20NOV%202026.md) | 24/24 sections; evidence and detection review PARTIAL |
| [Drupal Core CVE-2026-136716](reports/Drupal_Core_CVE-2026-136716_28%20NOV%202026.md) | 24/24 sections; evidence and detection review PARTIAL |
| [Idunno AntiCsrf CVE-2026-131914](reports/Idunno_AntiCsrf_CVE-2026-131914_28%20NOV%202026.md) | 24/24 sections; evidence and detection review PARTIAL |
| [Juniper Session Smart CVE-2026-103406](reports/Juniper_Session_Smart_CVE-2026-103406_28%20NOV%202026.md) | 24/24 sections; evidence and detection review PARTIAL |
| [MONAI Label CVE-2026-133968](reports/MONAI_Label_CVE-2026-133968_28%20NOV%202026.md) | 24/24 sections; evidence and detection review PARTIAL |
| [Mitel MiCollab CVE-2026-133323](reports/Mitel_MiCollab_CVE-2026-133323_27%20NOV%202026.md) | 24/24 sections; evidence and detection review PARTIAL |
| [N-able MailAssure CVE-2026-134624](reports/N-able_MailAssure_CVE-2026-134624_28%20NOV%202026.md) | 24/24 sections; evidence and detection review PARTIAL |
| [Optimizely Web Experimentation CVE-2026-132224](reports/Optimizely_Web_Experimentation_CVE-2026-132224_28%20NOV%202026.md) | 24/24 sections; evidence and detection review PARTIAL |
| [PolinRider Supply-Chain](reports/PolinRider_Supply-Chain_27%20NOV%202026.md) | 24/24 sections; evidence and detection review PARTIAL |
| [SAP NetWeaver Enterprise Portal CVE-2025-42884](reports/SAP_NetWeaver_Enterprise_Portal_CVE-2025-42884_28%20NOV%202026.md) | 24/24 sections; evidence and detection review PARTIAL |
| [VMware vCenter CVE-2026-123890](reports/VMware_vCenter_CVE-2026-123890_28%20NOV%202026.md) | 24/24 sections; evidence and detection review PARTIAL |
| [Xen Orchestra CVE-2026-133469](reports/Xen_Orchestra_CVE-2026-133469_28%20NOV%202026.md) | 24/24 sections; evidence and detection review PARTIAL |

| [WP Rocket CVE-2026-125812](reports/WP_Rocket_CVE-2026-125812_28%20NOV%202026.md) | INTELLIGENCE REVIEWED; V1, not deployment-ready |
| [Traefik CVE-2026-137481](reports/Traefik_CVE-2026-137481_28%20NOV%202026.md) | INTELLIGENCE REVIEWED; V1, not deployment-ready |
| [Apache HTTP Server CVE-2026-119618](reports/Apache_HTTP_Server_CVE-2026-119618_28%20NOV%202026.md) | Intelligence Reviewed — V1 |

## Repository navigation

Only repository-level documentation and configuration belong in the root. Reports use `reports/<original-filename>.md`; supporting artifacts remain in their existing category folders.

- [Report template (24 sections)](templates/CTI-TH-Master-Template.md)
- [Hunt template (27 requirements)](templates/Threat-Hunt-Template.md)
- [Quality gate](templates/Publication-Quality-Gate.md)
- [Report organization](reports/README.md), [indicators](indicators/README.md), [Sentinel detections](detections/Microsoft-Sentinel/README.md), [Defender XDR detections](detections/Microsoft-Defender-XDR/README.md), [unclassified query inventory](detections/Unclassified/README.md)
- [Playbooks](playbooks/README.md), [tests](tests/README.md), [schemas](schemas/README.md), [validation](validation/README.md), [quality tooling](tools/README.md), [changelog](CHANGELOG.md)

## Quality status

All 17 reports have the 24 canonical v2.0 sections, direct navigation, preserved original anchors, source references and original code blocks. See the [report quality ledger](validation/Report-Quality-Ledger.md) and [machine-readable inventory](validation/report-inventory.json).

The 108 legacy KQL blocks and 55 legacy Mermaid blocks were preserved. WP Rocket adds five KQL blocks and three Mermaid diagrams. Traefik adds two KQL blocks and three Mermaid diagrams. The 133 source-table rows are staging evidence, not a count of unique verified indicators. Each report now has a candidate scenario matrix, evidence candidate register, per-report SOC playbook and review manifest. These link existing investigations to 44 candidate scenarios; the full source-supported scenario denominator is not certified.

Full content assurance remains **PARTIAL**: independent source and IOC-category reconciliation, normalized verified IOC/IOA feeds, complete scenario mapping, per-hunt 27-field review, ATT&CK confirmation, parser/schema/synthetic and environment validation are outstanding. Query exports are historical investigation artifacts, not deployment-ready rules.

Run `python3 tools/check_repository.py` for offline structural checks. [GitHub Actions](.github/workflows/cti-structural-qa.yml) runs those checks on pushes and pull requests; review actual results separately. Do not treat a successful structural check as intelligence or detection validation. Do not use public reports to probe targets or expose confidential telemetry.
