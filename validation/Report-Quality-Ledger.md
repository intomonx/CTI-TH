# Report quality ledger — v2.0

> [!NOTE]
> Historical checkpoint (v2.0 ledger, original 14 reports). Counts and blockers here are out of date. Current status: [report inventory](report-inventory.json), [verification state](../state/verification.json) and the [29 Nov repair record](repair-2026-11-29.md).

28 November 2026 IST. All 14 existing reports migrated in place to 24 canonical sections; original query code, diagrams, links and explicit anchors retained. Structural migration is complete; independent evidence review is not.

| Report | Sections | KQL blocks | Mermaid | Source rows | Candidate scenarios | Quality status |
|---|---:|---:|---:|---:|---:|---|
| [azure-apim-classic-mzk9-gh0](../reports/Azure_APIM_Classic_MZK9-GH0_25%20NOV%202026.md) · [review](azure-apim-classic-mzk9-gh0/README.md) | 24/24 | 11 | 7 | 4 | 3 | PARTIAL |
| [cisco-expressway-cve-2026-76466](../reports/Cisco_Expressway_CVE-2026-76466_28%20NOV%202026.md) · [review](cisco-expressway-cve-2026-76466/README.md) | 24/24 | 4 | 3 | 4 | 3 | PARTIAL |
| [danfoss-ak-sm-800a-cve-2023-25915](../reports/Danfoss_AK-SM_800A_CVE-2023-25915_28%20NOV%202026.md) · [review](danfoss-ak-sm-800a-cve-2023-25915/README.md) | 24/24 | 4 | 3 | 4 | 3 | PARTIAL |
| [drupal-core-cve-2026-136716](../reports/Drupal_Core_CVE-2026-136716_28%20NOV%202026.md) · [review](drupal-core-cve-2026-136716/README.md) | 24/24 | 6 | 3 | 4 | 3 | PARTIAL |
| [idunno-anticsrf-cve-2026-131914](../reports/Idunno_AntiCsrf_CVE-2026-131914_28%20NOV%202026.md) · [review](idunno-anticsrf-cve-2026-131914/README.md) | 24/24 | 6 | 2 | 8 | 3 | PARTIAL |
| [juniper-session-smart-cve-2026-103406](../reports/Juniper_Session_Smart_CVE-2026-103406_28%20NOV%202026.md) · [review](juniper-session-smart-cve-2026-103406/README.md) | 24/24 | 4 | 3 | 4 | 3 | PARTIAL |
| [monai-label-cve-2026-133968](../reports/MONAI_Label_CVE-2026-133968_28%20NOV%202026.md) · [review](monai-label-cve-2026-133968/README.md) | 24/24 | 5 | 3 | 4 | 3 | PARTIAL |
| [mitel-micollab-cve-2026-133323](../reports/Mitel_MiCollab_CVE-2026-133323_27%20NOV%202026.md) · [review](mitel-micollab-cve-2026-133323/README.md) | 24/24 | 25 | 9 | 9 | 4 | PARTIAL |
| [n-able-mailassure-cve-2026-134624](../reports/N-able_MailAssure_CVE-2026-134624_28%20NOV%202026.md) · [review](n-able-mailassure-cve-2026-134624/README.md) | 24/24 | 4 | 3 | 4 | 3 | PARTIAL |
| [optimizely-web-experimentation-cve-2026-132224](../reports/Optimizely_Web_Experimentation_CVE-2026-132224_28%20NOV%202026.md) · [review](optimizely-web-experimentation-cve-2026-132224/README.md) | 24/24 | 4 | 2 | 35 | 3 | PARTIAL |
| [polinrider-supply-chain](../reports/PolinRider_Supply-Chain_27%20NOV%202026.md) · [review](polinrider-supply-chain/README.md) | 24/24 | 17 | 9 | 15 | 4 | PARTIAL |
| [sap-netweaver-cve-2025-42884](../reports/SAP_NetWeaver_Enterprise_Portal_CVE-2025-42884_28%20NOV%202026.md) · [review](sap-netweaver-cve-2025-42884/README.md) | 24/24 | 5 | 3 | 4 | 3 | PARTIAL |
| [vmware-vcenter-cve-2026-123890](../reports/VMware_vCenter_CVE-2026-123890_28%20NOV%202026.md) · [review](vmware-vcenter-cve-2026-123890/README.md) | 24/24 | 6 | 3 | 19 | 3 | PARTIAL |
| [xen-orchestra-cve-2026-133469](../reports/Xen_Orchestra_CVE-2026-133469_28%20NOV%202026.md) · [review](xen-orchestra-cve-2026-133469/README.md) | 24/24 | 7 | 2 | 15 | 3 | PARTIAL |

## Outstanding quality gates

- Independently reconcile authoritative sources, campaign attribution, versions and metrics; verify all IOC categories and normalized exports with exact provenance and validity. Source rows are not a verified indicator count.
- Review complete source-supported scenario denominator, evidence IDs, ATT&CK, native investigations and every hunt's 27 required fields. Candidate coverage is not detection coverage.
- Execute available official schema/parser, benign fixtures, Mermaid rendering and authorized backtesting; preserve genuine NOT EXECUTED states. Never certify production readiness from format alone.

## Manual run — 28 November 2026 IST (source reconciliation checkpoint)

- Baseline main commit: `c9ec4bec4777897ddc5476e5dc268db137848f7d`. Read all 14 canonical report bodies, inspected the tree, recent commits and open PRs (none returned). All 14 contain the 24 numbered sections and retain PARTIAL publication-review status. No root-level threat report was present. This was a structural and targeted source review, not full content certification.
- vCenter CVE-2026-123890: [Broadcom VMSA-2026-0009](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39495), [CISA 20 Nov bulletin](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/43398db) and [GTIG/Mandiant 19 Nov investigation](https://cloud.google.com/blog/topics/threat-intelligence/armory-castle-exploits-vsphere) retrieved. The latter supports source-reported ARMORY CASTLE activity in early September, including directory and SSO trust compromise; no inference of compromise in any local environment. Compared the two original public indicator tables with the report and staged source rows: 17/17 exact normalized values present (11 suspected obfuscation IPv4 addresses, 6 file/path artifacts). Two additional staged rows are behavioral IOAs, not malicious IOC values. Shared infrastructure and generic paths require corroboration. The source's registered-user collection, narrative artifacts and rule-derived indicators were not comprehensively reconciled; no full category completeness or time validity claim. The original report still carries a legacy validation summary describing one query and two diagrams, inconsistent with six Kusto blocks and three Mermaid blocks now present. Preserve old results as historical only; synchronize corrected summary, actor section, source register, indicator export, scenario denominator, validation manifest and inventory before certifying the report. Current classification remains PARTIAL; parser, synthetic, rendering and environment validation NOT EXECUTED.
- New candidate: SoftwareOK Q-Dir/DesktopOK installer tampering (secondary reporting dated 27 Nov: [The Hacker News](https://thehackernews.com/2026/11/hackers-trojanize-official-q-dir-and.html?m=1&version=meter+at+null%3Futm_medium%3Dsidebar), [SockAnalyst](https://sockanalyst.com/patch-now/softwareok-q-dir-desktopok-supply-chain-attack-trojanized-installers-python-rat)). No exact product-name match in any of 14 report bodies; primary ASEC source/complete hashes, distribution window and vendor recovery status not independently reconciled. DEFERRED, no release.
- New candidate: SAP development-platform security incident, distinct from existing NetWeaver CVE report; [Reuters, 27 Nov](https://www.reuters.com/technology/sap-flags-security-incident-says-no-evidence-unauthorized-access-customer-data-2026-11-27/). Vendor statement via press establishes suspicious activity; code alteration and stolen token claims need separate corroboration. DEFERRED pending scope and supply-chain evidence.
- New report quota NOT MET: priority quality regression review and incomplete evidence/validation; no new report or detection certification. No active probing, remediation or production testing. This checkpoint records findings without changing existing report bodies or their artifact hashes.

## 28 Nov 2026 IST — WP Rocket new report

[Report](../reports/WP_Rocket_CVE-2026-125812_28%20NOV%202026.md) · [Review](wp-rocket-cve-2026-125812/README.md). 24 sections; 5 KQL, 5 native, 3 Mermaid; 10 suspicious IPs, 13 other indicator records; 5 scenario pathways, zero execution-validated. Legacy 14-report backlog remains PARTIAL. WP Rocket selected over Barracuda ESG and Traefik for evidence readiness and recent observed targeting. KEV official check blocked. Quota depends on verification on main.

## 28 Nov 2026 IST — Traefik new report

[Report](../reports/Traefik_CVE-2026-137481_28%20NOV%202026.md) · [Review](traefik-cve-2026-137481/README.md). Scoped candidate selected over Mitel OpenScape 4000 (multiple CVEs), Java4Shell (broader runtime and exploitation evidence), and Apache HTTP Server (earlier draft still needs reconciliation); not duplicate in tree, inventory or code search. 24 sections; 2 Sentinel KQL, 6 native, 3 Mermaid; 4 exposure, 2 contextual, 4 behavioral records; no verified campaign IOC recovered. Five mapped pathways: two partial query-assisted, three native; none executed. Original CNA retrieved via GitHub; official KEV 403 and EPSS unavailable. Legacy 14-report backlog remains partial; no legacy report changed. Publication quota requires main verification.

### 2026-11-28 — Apache HTTP Server CVE-2026-119618
- [Report](../reports/Apache_HTTP_Server_CVE-2026-119618_28%20NOV%202026.md); Intelligence Reviewed, 24 sections, six 27-field investigations (2 KQL / 4 native), V1 only. 10 contextual/exposure/behavioral records; no verified malicious literal IOC. CSA-reported exploitation; current KEV not verified. Six scenarios mapped, all partial; parser, Mermaid renderer, fixture and tenant checks not executed. Artifact integrity verification follows publication.

### 2026-11-28 — v3.0 foundation migration
- Two exact duplicate query groups mapped to shared definitions; existing report and query bytes retained. Policy synchronized and navigation simplified. No new report quota credit or intelligence/detection maturity upgrade. See [migration status](../docs/history/v3-migration.md).

### 2026-11-28 — retire redundant query copies
- Nine duplicate files retired; all 117 report query occurrences and existing review statuses preserved via two canonical variants and unchanged unique queries. Historical compatibility mapping retained. No new report quota credit or validation promotion.

## 28 November 2026 — new draft publication

- [hex-pm-security-incident-nov-2026](../drafts/reports/Hex_pm_CVE-2026-129514_28%20NOV%202026.md) — RESEARCH DRAFT; 24 sections, 4 native V0 hunts, 4 contextual/behavioral rows, 4 candidate scenarios, 0 malicious atomic IOCs asserted. Publisher Draft Floor PASS; all five higher-tier gates PARTIAL; independent review pending.

- [1password-backend-incident-nov-2026](../drafts/reports/1Password_Backend_Security_Incident_28%20NOV%202026.md) — RESEARCH DRAFT; 24 sections, 3 native V0 hunts, 1 V0 visibility query, 3 behavioral hypotheses, 4 scenarios. Publisher Draft Floor PASS; five higher-tier gates PARTIAL; independent review pending.

- [ibm-aspera-cve-2026-123218](../drafts/reports/IBM_Aspera_Faspex_CVE-2026-123218_28%20NOV%202026.md) — RESEARCH DRAFT; 24 sections, 5 native V0 hunts, 1 exposure and 4 behavioral hypothesis records, 5 candidate scenarios, no verified malicious atomic IOCs. Publisher Draft Floor PASS; five gates PARTIAL; independent review pending.

- [redcap-cve-2026-90817](../drafts/reports/REDCap_CVE-2026-90817_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](redcap-cve-2026-90817/manifest.json). Independent review pending.

- [apache-axis-cve-2026-90436](../drafts/reports/Apache_Axis_1.x_CVE-2026-90436_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](apache-axis-cve-2026-90436/manifest.json). Independent review pending.

- [puppet-cve-2026-115731](../drafts/reports/Puppet_Enterprise_CVE-2026-115731_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](puppet-cve-2026-115731/manifest.json). Independent review pending.

- [unrealircd-cve-2026-114713](../drafts/reports/UnrealIRCd_CVE-2026-114713_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](unrealircd-cve-2026-114713/manifest.json). Independent review pending.

- [openwave-cve-2026-111793](../drafts/reports/Openwave_Webtop_Media_Transcoder_CVE-2026-111793_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](openwave-cve-2026-111793/manifest.json). Independent review pending.

- [cisco-broadworks-cve-2026-20320](../drafts/reports/Cisco_BroadWorks_CVE-2026-20320_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](cisco-broadworks-cve-2026-20320/manifest.json). Independent review pending.

- [chromium-cve-2026-125350](../drafts/reports/Google_Chrome_desktop_CVE-2026-125350_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](chromium-cve-2026-125350/manifest.json). Independent review pending.

- [freeswitch-cve-2026-116779](../drafts/reports/FreeSWITCH_CVE-2026-116779_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](freeswitch-cve-2026-116779/manifest.json). Independent review pending.

- [sonicwall-cve-2026-19868](../drafts/reports/SonicWall_SonicOS_SSLVPN_CVE-2026-19868_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](sonicwall-cve-2026-19868/manifest.json). Independent review pending.

- [apple-platform-pointer-authentication-cve-2024-27834](../drafts/reports/Apple_platform_pointer_authentication_CVE-2024-27834_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](apple-platform-pointer-authentication-cve-2024-27834/manifest.json). Independent review pending.

- [wordpress-cve-2026-119977](../drafts/reports/WordPress_Core_upgrade_integrity_CVE-2026-119977_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](wordpress-cve-2026-119977/manifest.json). Independent review pending.

- [ivanti-connect-secure-file-handling-cve-2026-118527](../drafts/reports/Ivanti_Connect_Secure_file_handling_CVE-2026-118527_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](ivanti-connect-secure-file-handling-cve-2026-118527/manifest.json). Independent review pending.

- [gitlab-ci-configuration-processing-cve-2026-97229](../drafts/reports/GitLab_CI_configuration_processing_CVE-2026-97229_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](gitlab-ci-configuration-processing-cve-2026-97229/manifest.json). Independent review pending.

- [cisco-asa-and-ftd-remote-access-availability-cve-2026-76418](../drafts/reports/Cisco_ASA_and_FTD_remote-access_availability_CVE-2026-76418_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](cisco-asa-and-ftd-remote-access-availability-cve-2026-76418/manifest.json). Independent review pending.

- [vmware-esx-audit-coverage-cve-2026-41709](../drafts/reports/VMware_ESX_audit_coverage_CVE-2026-41709_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](vmware-esx-audit-coverage-cve-2026-41709/manifest.json). Independent review pending.

- [linux-kernel-network-buffer-integrity-cve-2026-46300](../drafts/reports/Linux_kernel_network-buffer_integrity_CVE-2026-46300_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](linux-kernel-network-buffer-integrity-cve-2026-46300/manifest.json). Independent review pending.

- [adobe-commerce-media-handling-cve-2026-48356](../drafts/reports/Adobe_Commerce_media_handling_CVE-2026-48356_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](adobe-commerce-media-handling-cve-2026-48356/manifest.json). Independent review pending.

- [google-brotli-decoder-cve-2026-111497](../drafts/reports/Google_Brotli_decoder_CVE-2026-111497_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](google-brotli-decoder-cve-2026-111497/manifest.json). Independent review pending.

- [arista-velocloud-orchestrator-cve-2026-114625](../drafts/reports/Arista_VeloCloud_Orchestrator_CVE-2026-114625_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](arista-velocloud-orchestrator-cve-2026-114625/manifest.json). Independent review pending.

- [collabora-built-in-code-server-cve-2026-110447](../drafts/reports/Collabora_built-in_CODE_Server_CVE-2026-110447_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](collabora-built-in-code-server-cve-2026-110447/manifest.json). Independent review pending.

- [siteguard-server-edition-cve-2026-106931](../drafts/reports/SiteGuard_Server_Edition_CVE-2026-106931_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](siteguard-server-edition-cve-2026-106931/manifest.json). Independent review pending.

- [plex-media-server-cve-2026-96656](../drafts/reports/Plex_Media_Server_CVE-2026-96656_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](plex-media-server-cve-2026-96656/manifest.json). Independent review pending.

- [siemens-software-center-cve-2026-110936](../drafts/reports/Siemens_Software_Center_CVE-2026-110936_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](siemens-software-center-cve-2026-110936/manifest.json). Independent review pending.

- [beyondtrust-remote-support-cve-2026-102764](../drafts/reports/BeyondTrust_Remote_Support_CVE-2026-102764_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](beyondtrust-remote-support-cve-2026-102764/manifest.json). Independent review pending.

- [fortinet-appliance-file-access-cve-2025-61624](../drafts/reports/Fortinet_appliance_file_access_CVE-2025-61624_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](fortinet-appliance-file-access-cve-2025-61624/manifest.json). Independent review pending.

- [atlassian-data-center-file-exposure-cve-2026-21589](../drafts/reports/Atlassian_Data_Center_file_exposure_CVE-2026-21589_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](atlassian-data-center-file-exposure-cve-2026-21589/manifest.json). Independent review pending.

- [cisco-secure-email-gateway-cve-2026-76519](../drafts/reports/Cisco_Secure_Email_Gateway_CVE-2026-76519_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](cisco-secure-email-gateway-cve-2026-76519/manifest.json). Independent review pending.

- [palo-alto-networks-pan-os-management-cve-2026-0322](../drafts/reports/Palo_Alto_Networks_PAN-OS_management_CVE-2026-0322_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](palo-alto-networks-pan-os-management-cve-2026-0322/manifest.json). Independent review pending.

- [isc-bind-availability-cve-2015-5477](../drafts/reports/ISC_BIND_availability_CVE-2015-5477_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](isc-bind-availability-cve-2015-5477/manifest.json). Independent review pending.

- [apache-struts-legacy-action-processing-cve-2016-3081](../drafts/reports/Apache_Struts_legacy_action_processing_CVE-2016-3081_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](apache-struts-legacy-action-processing-cve-2016-3081/manifest.json). Independent review pending.

- [strapi-user-data-exposure-cve-2023-22894](../drafts/reports/Strapi_user-data_exposure_CVE-2023-22894_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](strapi-user-data-exposure-cve-2023-22894/manifest.json). Independent review pending.

- [onlyoffice-document-server-cve-2021-3199](../drafts/reports/ONLYOFFICE_Document_Server_CVE-2021-3199_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](onlyoffice-document-server-cve-2021-3199/manifest.json). Independent review pending.

- [proftpd-copy-module-access-cve-2015-3306](../drafts/reports/ProFTPD_copy-module_access_CVE-2015-3306_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](proftpd-copy-module-access-cve-2015-3306/manifest.json). Independent review pending.

- [netscaler-adc-and-gateway-memory-safety-cve-2026-88779](../drafts/reports/NetScaler_ADC_and_Gateway_memory_safety_CVE-2026-88779_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](netscaler-adc-and-gateway-memory-safety-cve-2026-88779/manifest.json). Independent review pending.

- [zammad-package-privilege-boundary-cve-2026-102490](../drafts/reports/Zammad_package_privilege_boundary_CVE-2026-102490_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](zammad-package-privilege-boundary-cve-2026-102490/manifest.json). Independent review pending.

- [fortimail-appliance-file-handling-cve-2026-104286](../drafts/reports/FortiMail_appliance_file_handling_CVE-2026-104286_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](fortimail-appliance-file-handling-cve-2026-104286/manifest.json). Independent review pending.

- [cisco-catalyst-sd-wan-manager-session-trust-cve-2026-76504](../drafts/reports/Cisco_Catalyst_SD-WAN_Manager_session_trust_CVE-2026-76504_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](cisco-catalyst-sd-wan-manager-session-trust-cve-2026-76504/manifest.json). Independent review pending.

- [mikrotik-routeros-ssh-authorization-cve-2026-67279](../drafts/reports/MikroTik_RouterOS_SSH_authorization_CVE-2026-67279_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](mikrotik-routeros-ssh-authorization-cve-2026-67279/manifest.json). Independent review pending.

- [microsoft-sharepoint-application-integrity-cve-2026-65660](../drafts/reports/Microsoft_SharePoint_application_integrity_CVE-2026-65660_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](microsoft-sharepoint-application-integrity-cve-2026-65660/manifest.json). Independent review pending.

- [f5-big-ip-apm-oauth-policy-cve-2026-94127](../drafts/reports/F5_BIG-IP_APM_OAuth_policy_CVE-2026-94127_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](f5-big-ip-apm-oauth-policy-cve-2026-94127/manifest.json). Independent review pending.

- [zyxel-gs1900-switch-management-cve-2026-7273](../drafts/reports/Zyxel_GS1900_switch_management_CVE-2026-7273_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](zyxel-gs1900-switch-management-cve-2026-7273/manifest.json). Independent review pending.

- [google-pixel-cellular-modem-cve-2026-58704](../drafts/reports/Google_Pixel_cellular_modem_CVE-2026-58704_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](google-pixel-cellular-modem-cve-2026-58704/manifest.json). Independent review pending.

- [cisco-identity-services-engine-api-authorization-cve-2026-76460](../drafts/reports/Cisco_Identity_Services_Engine_API_authorization_CVE-2026-76460_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](cisco-identity-services-engine-api-authorization-cve-2026-76460/manifest.json). Independent review pending.

- [acronis-backup-hosting-plugins-cve-2026-87886](../drafts/reports/Acronis_Backup_hosting_plugins_CVE-2026-87886_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](acronis-backup-hosting-plugins-cve-2026-87886/manifest.json). Independent review pending.

- [connectwise-screenconnect-client-consent-cve-2026-84869](../drafts/reports/ConnectWise_ScreenConnect_client_consent_CVE-2026-84869_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](connectwise-screenconnect-client-consent-cve-2026-84869/manifest.json). Independent review pending.

- [jfrog-artifactory-token-scope-cve-2026-42016](../drafts/reports/JFrog_Artifactory_token_scope_CVE-2026-42016_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](jfrog-artifactory-token-scope-cve-2026-42016/manifest.json). Independent review pending.

- [cisco-secure-firewall-management-center-web-trust-cve-2026-20079](../drafts/reports/Cisco_Secure_Firewall_Management_Center_web_trust_CVE-2026-20079_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](cisco-secure-firewall-management-center-web-trust-cve-2026-20079/manifest.json). Independent review pending.

- [n-able-n-central-management-service-cve-2026-86218](../drafts/reports/N-able_N-central_management_service_CVE-2026-86218_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](n-able-n-central-management-service-cve-2026-86218/manifest.json). Independent review pending.

- [starlette-request-url-integrity-cve-2026-48710](../drafts/reports/Starlette_request_URL_integrity_CVE-2026-48710_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](starlette-request-url-integrity-cve-2026-48710/manifest.json). Independent review pending.

- [kestra-oss-workflow-authorization-cve-2026-49869](../drafts/reports/Kestra_OSS_workflow_authorization_CVE-2026-49869_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](kestra-oss-workflow-authorization-cve-2026-49869/manifest.json). Independent review pending.

- [sangoma-switchvox-smb-cve-2026-9586](../drafts/reports/Sangoma_Switchvox_SMB_CVE-2026-9586_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](sangoma-switchvox-smb-cve-2026-9586/manifest.json). Independent review pending.

- [sonicwall-sma1000-appliance-requests-cve-2026-83548](../drafts/reports/SonicWall_SMA1000_appliance_requests_CVE-2026-83548_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](sonicwall-sma1000-appliance-requests-cve-2026-83548/manifest.json). Independent review pending.

- [papercut-database-connection-utilities-cve-2026-82078](../drafts/reports/PaperCut_database_connection_utilities_CVE-2026-82078_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](papercut-database-connection-utilities-cve-2026-82078/manifest.json). Independent review pending.

- [owncloud-file-access-authorization-cve-2023-49105](../drafts/reports/ownCloud_file-access_authorization_CVE-2023-49105_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](owncloud-file-access-authorization-cve-2023-49105/manifest.json). Independent review pending.

- [ajax-net-professional-application-services-cve-2021-23758](../drafts/reports/Ajax.NET_Professional_application_services_CVE-2021-23758_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](ajax-net-professional-application-services-cve-2021-23758/manifest.json). Independent review pending.

- [linux-libuser-account-database-integrity-cve-2015-3246](../drafts/reports/Linux_libuser_account_database_integrity_CVE-2015-3246_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](linux-libuser-account-database-integrity-cve-2015-3246/manifest.json). Independent review pending.

- [red-hat-abrt-privileged-crash-handling-cve-2015-5287](../drafts/reports/Red_Hat_ABRT_privileged_crash_handling_CVE-2015-5287_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](red-hat-abrt-privileged-crash-handling-cve-2015-5287/manifest.json). Independent review pending.

- [microsoft-sql-server-internal-processing-cve-2019-1068](../drafts/reports/Microsoft_SQL_Server_internal_processing_CVE-2019-1068_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](microsoft-sql-server-internal-processing-cve-2019-1068/manifest.json). Independent review pending.

- [gitea-repository-hook-integrity-cve-2026-60004](../drafts/reports/Gitea_repository_hook_integrity_CVE-2026-60004_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](gitea-repository-hook-integrity-cve-2026-60004/manifest.json). Independent review pending.

- [oracle-http-and-weblogic-proxy-integration-cve-2026-21962](../drafts/reports/Oracle_HTTP_and_WebLogic_proxy_integration_CVE-2026-21962_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](oracle-http-and-weblogic-proxy-integration-cve-2026-21962/manifest.json). Independent review pending.

- [zimbra-collaboration-snmp-integration-cve-2026-73570](../drafts/reports/Zimbra_Collaboration_SNMP_integration_CVE-2026-73570_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](zimbra-collaboration-snmp-integration-cve-2026-73570/manifest.json). Independent review pending.

- [trueconf-server-communications-service-cve-2026-72530](../drafts/reports/TrueConf_Server_communications_service_CVE-2026-72530_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](trueconf-server-communications-service-cve-2026-72530/manifest.json). Independent review pending.

- [mlflow-webhook-destination-trust-cve-2026-64849](../drafts/reports/MLflow_webhook_destination_trust_CVE-2026-64849_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](mlflow-webhook-destination-trust-cve-2026-64849/manifest.json). Independent review pending.

- [windows-ike-service-extensions-cve-2026-33824](../drafts/reports/Windows_IKE_service_extensions_CVE-2026-33824_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](windows-ike-service-extensions-cve-2026-33824/manifest.json). Independent review pending.

- [ray-developer-dashboard-trust-cve-2025-62593](../drafts/reports/Ray_developer_dashboard_trust_CVE-2025-62593_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](ray-developer-dashboard-trust-cve-2025-62593/manifest.json). Independent review pending.

- [metabase-authentication-and-database-access-cve-2026-72898](../drafts/reports/Metabase_authentication_and_database_access_CVE-2026-72898_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](metabase-authentication-and-database-access-cve-2026-72898/manifest.json). Independent review pending.

- [progress-loadmaster-adc-management-cve-2026-8037](../drafts/reports/Progress_LoadMaster_ADC_management_CVE-2026-8037_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](progress-loadmaster-adc-management-cve-2026-8037/manifest.json). Independent review pending.

- [jetbrains-teamcity-server-and-agent-trust-cve-2026-63077](../drafts/reports/JetBrains_TeamCity_server_and_agent_trust_CVE-2026-63077_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](jetbrains-teamcity-server-and-agent-trust-cve-2026-63077/manifest.json). Independent review pending.

- [apache-tomcat-cluster-encryption-cve-2026-34486](../drafts/reports/Apache_Tomcat_cluster_encryption_CVE-2026-34486_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](apache-tomcat-cluster-encryption-cve-2026-34486/manifest.json). Independent review pending.

- [ibm-langflow-oss-administration-cve-2026-9198](../drafts/reports/IBM_Langflow_OSS_administration_CVE-2026-9198_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](ibm-langflow-oss-administration-cve-2026-9198/manifest.json). Independent review pending.

- [check-point-smartconsole-authentication-cve-2026-16232](../drafts/reports/Check_Point_SmartConsole_authentication_CVE-2026-16232_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](check-point-smartconsole-authentication-cve-2026-16232/manifest.json). Independent review pending.

- [dd-wrt-upnp-service-availability-cve-2021-27137](../drafts/reports/DD-WRT_UPnP_service_availability_CVE-2021-27137_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](dd-wrt-upnp-service-availability-cve-2021-27137/manifest.json). Independent review pending.

- [fortinet-fortisandbox-analysis-host-cve-2026-25089](../drafts/reports/Fortinet_FortiSandbox_analysis_host_CVE-2026-25089_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](fortinet-fortisandbox-analysis-host-cve-2026-25089/manifest.json). Independent review pending.

- [oracle-e-business-suite-payments-transmission-cve-2026-46817](../drafts/reports/Oracle_E-Business_Suite_Payments_transmission_CVE-2026-46817_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](oracle-e-business-suite-payments-transmission-cve-2026-46817/manifest.json). Independent review pending.

- [knx-connection-authorization-lockout-cve-2023-4346](../drafts/reports/KNX_connection_authorization_lockout_CVE-2023-4346_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](knx-connection-authorization-lockout-cve-2023-4346/manifest.json). Independent review pending.

- [active-directory-federation-services-privilege-scope-cve-2026-56155](../drafts/reports/Active_Directory_Federation_Services_privilege_scope_CVE-2026-56155_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](active-directory-federation-services-privilege-scope-cve-2026-56155/manifest.json). Independent review pending.

- [cisco-ios-871-web-administration-cve-2008-4128](../drafts/reports/Cisco_IOS_871_web_administration_CVE-2008-4128_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](cisco-ios-871-web-administration-cve-2008-4128/manifest.json). Independent review pending.

- [balbooa-forms-file-integrity-cve-2026-56291](../drafts/reports/Balbooa_Forms_file_integrity_CVE-2026-56291_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](balbooa-forms-file-integrity-cve-2026-56291/manifest.json). Independent review pending.

- [adobe-coldfusion-file-boundaries-cve-2026-48282](../drafts/reports/Adobe_ColdFusion_file_boundaries_CVE-2026-48282_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](adobe-coldfusion-file-boundaries-cve-2026-48282/manifest.json). Independent review pending.

- [simplehelp-oidc-session-identity-cve-2026-48558](../drafts/reports/SimpleHelp_OIDC_session_identity_CVE-2026-48558_28%20NOV%202026.md) — Research Draft. 24 sections, two partial scenarios, two V0 native investigations, one exposure identifier. [Publisher manifest](simplehelp-oidc-session-identity-cve-2026-48558/manifest.json). Independent review pending.

- [java-cve-2026-114938](../drafts/reports/Java_OpenJDK_CVE-2026-114938_28%20NOV%202026.md) — Research Draft; 24 sections, three partial scenarios, three V0 native investigations. [Publisher manifest](java-cve-2026-114938/manifest.json). Independent review pending.
