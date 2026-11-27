# CTI & Threat Hunting

Evidence-backed defensive intelligence, SOC hunting, DFIR and detection engineering. [Master instructions v2.0](templates/Master-Scheduled-Task-Instructions.md) govern this repository. Published legacy report URLs remain unchanged.

## Report index

| Report | Migration status |
|---|---|
| [Azure APIM Classic MZK9-GH0](Azure_APIM_Classic_MZK9-GH0_25%20NOV%202026.md) | Legacy URL retained; v2.0 content audit pending |
| [Cisco Expressway CVE-2026-76466](Cisco_Expressway_CVE-2026-76466_28%20NOV%202026.md) | Legacy URL retained; v2.0 content audit pending |
| [Danfoss AK-SM 800A CVE-2023-25915](Danfoss_AK-SM_800A_CVE-2023-25915_28%20NOV%202026.md) | Legacy URL retained; v2.0 content audit pending |
| [Drupal Core CVE-2026-136716](Drupal_Core_CVE-2026-136716_28%20NOV%202026.md) | Legacy URL retained; v2.0 content audit pending |
| [Idunno AntiCsrf CVE-2026-131914](Idunno_AntiCsrf_CVE-2026-131914_28%20NOV%202026.md) | Legacy URL retained; v2.0 content audit pending |
| [Juniper Session Smart CVE-2026-103406](Juniper_Session_Smart_CVE-2026-103406_28%20NOV%202026.md) | Legacy URL retained; v2.0 content audit pending |
| [MONAI Label CVE-2026-133968](MONAI_Label_CVE-2026-133968_28%20NOV%202026.md) | Legacy URL retained; v2.0 content audit pending |
| [Mitel MiCollab CVE-2026-133323](Mitel_MiCollab_CVE-2026-133323_27%20NOV%202026.md) | Legacy URL retained; v2.0 content audit pending |
| [N-able MailAssure CVE-2026-134624](N-able_MailAssure_CVE-2026-134624_28%20NOV%202026.md) | Legacy URL retained; v2.0 content audit pending |
| [Optimizely Web Experimentation CVE-2026-132224](Optimizely_Web_Experimentation_CVE-2026-132224_28%20NOV%202026.md) | Legacy URL retained; v2.0 content audit pending |
| [PolinRider Supply-Chain](PolinRider_Supply-Chain_27%20NOV%202026.md) | Legacy URL retained; v2.0 content audit pending |
| [SAP NetWeaver Enterprise Portal CVE-2025-42884](SAP_NetWeaver_Enterprise_Portal_CVE-2025-42884_28%20NOV%202026.md) | Legacy URL retained; v2.0 content audit pending |
| [VMware vCenter CVE-2026-123890](VMware_vCenter_CVE-2026-123890_28%20NOV%202026.md) | Legacy URL retained; v2.0 content audit pending |
| [Xen Orchestra CVE-2026-133469](Xen_Orchestra_CVE-2026-133469_28%20NOV%202026.md) | Legacy URL retained; v2.0 content audit pending |

## Repository navigation

- [Report template (24 sections)](templates/CTI-TH-Master-Template.md)
- [Hunt template (27 requirements)](templates/Threat-Hunt-Template.md)
- [Quality gate](templates/Publication-Quality-Gate.md)
- [Report organization](reports/README.md), [indicators](indicators/README.md), [Sentinel detections](detections/Microsoft-Sentinel/README.md), [Defender XDR detections](detections/Microsoft-Defender-XDR/README.md), [unclassified query inventory](detections/Unclassified/README.md)
- [Playbooks](playbooks/README.md), [tests](tests/README.md), [schemas](schemas/README.md), [validation](validation/README.md), [quality tooling](tools/README.md), [changelog](CHANGELOG.md)

## Quality status

The v2.0 foundation does not certify previously published reports. See the [14-report migration ledger](validation/Legacy-Report-Migration-Ledger.md) and [machine-readable inventory](validation/legacy-inventory.json). **108 KQL blocks** were exported; all 108 Git blob hashes matched their exact source code blocks, and all 14 legacy report blobs were unchanged at inventory commit `ee86a71d587c603636225b860a236672cd8170e0`. The 133 staged source rows are not an IOC count. Existing reports require substantive source reconciliation, evidence/scenario/hunt ID mapping, complete IOC/IOA exports and per-hunt validation review. Query inventory exports are historical investigation artifacts, not production-ready rules. Run structural QA with `python3 tools/check_repository.py`; the [GitHub Actions workflow](.github/workflows/cti-structural-qa.yml) requests this same offline check on pushes and PRs (actual workflow execution must be verified separately); parser, source, render and environment tests are separate. Do not use public reports to probe targets or expose confidential telemetry.
