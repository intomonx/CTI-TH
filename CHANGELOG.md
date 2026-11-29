# Changelog

## 2026-11-29 (IST) — every author-side gap closed

- Real no-cost checks on all 111 reports with revision-bound logs (`tools/run_checks.py`, `tools/qa`, `tools/kql/schemas`): 195/195 KQL blocks parse and bind, 158/158 diagrams render, 107 CVE source checks pass, 4 partial with recorded reasons.
- Coverage assessments for all 111 reports; 61 Defender XDR exact-CVE exposure lookups added.
- 14 legacy reports migrated losslessly to v3 records with full companions.
- 78 templated drafts given product-specific analysis, hunting, fix and closure guidance.
- `tools/approve.py` gives the owner a single command to approve (and promote) an exact revision.
- Remaining gaps on every report: owner review and approval only.

## 2026-11-29 (IST) — gap work list

- Added `tools/report_gaps.py`, a read-only list of what each report is missing, with the fix step for each gap in release order. Policy §0.5 step 6 makes running it, and fixing gaps in order, part of every run. No report, status or approval changed.

## 2026-11-29 (IST) — v4.7 repository repair

- Owner-authorized repair. Full write-up: [validation/repair-2026-11-29.md](validation/repair-2026-11-29.md).
- Gate deadlock fixed: in-place editorial revisions of baseline reports now stay in the OPEN backlog instead of failing the repository. Review claims, promotion and new IDs are still enforced. Added `tools/unit_tests/test_legacy_revision.py`.
- Added `tools/sync_report_hashes.py` (live hash pointers only) and `tools/fix_table_citations.py`. Repaired invisible citations in 60 drafts and labelled 78 templated drafts honestly. Regenerated all v3 views.
- Verified against primary data: 320 KEV statements, 62 CVSS statements and 107 CVE record URLs all match. No factual corrections were needed.
- Policy v4.7 §0.5 adds editorial fixes, the owner as approver of record, no audit-only commits, two reports per run, no batch drafts and no policy edits during scheduled runs. Marked the v3.0 scheduled instructions and three stale status pages historical. Added `.gitignore`.
- No approvals, promotions or status upgrades. Repin any scheduled task to the new policy blob.

## 2026-11-29 (IST) — v4.6 attempt-first optional checks

- User requested attempting each component before deciding whether unavailable optional checks may be deferred. Added explicit capability/alternate-method attempts and revision-bound log; retained evidence, safety, independent approval and higher-tier execution requirements. Fixed README two-report target, promotion of baseline drafts approval enforcement and full-detection approval path. Added scoped release command and metadata regression suite.
- Local Python 3.13.5 executed 13 synthetic helper tests, all passed; source and test Git blobs match the executed files. Direct repository clone failed DNS; full checker integration and KQL/Mermaid execution not performed. No report approvals or promotions. Policy blob `78256d551f1f47aa5abcb390de9f786fd8143bf9` replaces `f839ed39fbeb9dc3d6c425bda3d6efdd06650dc4`; repin tasks preserving schedule and pause state.

## 2026-11-28 (IST) — v4.5 tier-specific release

- Separate Intelligence Reviewed publication from Detection Validated and environment/production tiers. Independent current-revision approval, source integrity, all content requirements and honest test evidence remain mandatory. No automatic promotion or approval created.
- Preserve strict full detection closure, no-cost restrictions and two-new-report target. Incremental checker recognizes tier-specific approval without certifying runtime tests. Prior policy blob `c2c99893427f3208c342b7214fbacd333132562c`; new policy blob `f839ed39fbeb9dc3d6c425bda3d6efdd06650dc4`. Repin scheduled tasks without changing paused state.

## 2026-11-28 (IST) — v4.4 no-cost dependency removal

- User permanently disabled GitHub Actions and isolated Kusto emulator prerequisites due to cost constraints. No paid provisioning or automatic CI dispatch authorized. Retired the active structural workflow; original QA scripts remain intact for available no-cost local execution.
- Two-report target, independent verification and all release gates unchanged; missing real test evidence remains NOT EXECUTED. No approval or report publication created.
- Previous policy blob: `be07b987ee6db69929e804b56fee2021a452c9fb`; new policy blob: `c2c99893427f3208c342b7214fbacd333132562c`. Repin both scheduled tasks.

## 2026-11-28 (IST) — v4.3 publication target amendment

- User explicitly reduced the target and ceiling from ten to two fully independently verified new reports per hourly publishing run; success is 2/2, shortfall is X/2.
- All v4.2 quality gates, existing-report remediation priority, independent reviewer approval, actual parser/schema/fixture evidence, safety, deduplication and hourly schedule remain unchanged. No report or approval was created by this amendment.
- Previous policy blob: `96595adf46a14d7e98386fd61d036bf478dbaf8e`; new policy blob: `be07b987ee6db69929e804b56fee2021a452c9fb`. Both retained in Git history; scheduled tasks must be repinned to this approved revision.

## 2026-11-28 — all-report verification check (user request)

- Checked all 111 reports against CISA KEV 2026.11.27, NVD, FIRST EPSS, cited-URL status and repository QA ([register](docs/audits/2026-11-28/All-Report-Verification-2026-11-28.md), [CSV](docs/audits/2026-11-28/All-Report-Verification-2026-11-28.csv)). Result: 0 reports verified; 13 blockers, 5 fact errors, 40 gaps.
- Migrated 8 legacy-shape intelligence records to v3 losslessly so `tools/check_repository.py` passes again; report Markdown unchanged.
- Recorded a current-revision review, errata and next action for every report in `state/verification.json`; earlier assessments kept in `assessment_history`. No approval, promotion or PASS gate recorded; KQL parser, schema and fixture tests NOT EXECUTED.

## 2026-11-28 — v4.2 full verification directive

- User requires full verification and applicable KQL coverage for existing and new reports; no new incomplete main publications. Preserve existing report IDs and independent review.
- Strict closure now requires all five current-blob review gates, full scenario dispositions and revision-bound per-hunt parser/schema/fixture evidence; no claim that these tests have been executed.
- Remediated SharePoint and SQL Server conditional KQL designs; corrected Outlook, SharePoint and SQL Server TVM ingestion limitation for Sentinel. No promotions or certifications.

## 2026-11-28 — detection completeness remediation

- Added mandatory per-scenario Microsoft platform applicability and artifact gate for new and changed reports; froze existing revision backlog without certifying it.
- Integrated incremental coverage metadata checker with repository QA; separate strict backlog-clear check.
- No runtime tests or report promotions claimed.

## 2026-11-28 (IST) — Java runtime research draft

- [Java SE and OpenJDK — CVE-2026-114938 (Java4Shell)](drafts/reports/Java_OpenJDK_CVE-2026-114938_28%20NOV%202026.md) — source-backed exposure and native evidence procedures; independent verification pending.

## 2026-11-28 (IST) — Defensive research drafts

- [Active Directory Federation Services privilege scope — CVE-2026-56155](drafts/reports/Active_Directory_Federation_Services_privilege_scope_CVE-2026-56155_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Cisco IOS 871 web administration — CVE-2008-4128](drafts/reports/Cisco_IOS_871_web_administration_CVE-2008-4128_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Balbooa Forms file integrity — CVE-2026-56291](drafts/reports/Balbooa_Forms_file_integrity_CVE-2026-56291_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Adobe ColdFusion file boundaries — CVE-2026-48282](drafts/reports/Adobe_ColdFusion_file_boundaries_CVE-2026-48282_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [SimpleHelp OIDC session identity — CVE-2026-48558](drafts/reports/SimpleHelp_OIDC_session_identity_CVE-2026-48558_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.

## 2026-11-28 (IST) — Defensive research drafts

- [Check Point SmartConsole authentication — CVE-2026-16232](drafts/reports/Check_Point_SmartConsole_authentication_CVE-2026-16232_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [DD-WRT UPnP service availability — CVE-2021-27137](drafts/reports/DD-WRT_UPnP_service_availability_CVE-2021-27137_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Fortinet FortiSandbox analysis host — CVE-2026-25089](drafts/reports/Fortinet_FortiSandbox_analysis_host_CVE-2026-25089_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Oracle E-Business Suite Payments transmission — CVE-2026-46817](drafts/reports/Oracle_E-Business_Suite_Payments_transmission_CVE-2026-46817_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [KNX connection authorization lockout — CVE-2023-4346](drafts/reports/KNX_connection_authorization_lockout_CVE-2023-4346_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.

## 2026-11-28 (IST) — Defensive research drafts

- [Metabase authentication and database access — CVE-2026-72898](drafts/reports/Metabase_authentication_and_database_access_CVE-2026-72898_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Progress LoadMaster ADC management — CVE-2026-8037](drafts/reports/Progress_LoadMaster_ADC_management_CVE-2026-8037_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [JetBrains TeamCity server and agent trust — CVE-2026-63077](drafts/reports/JetBrains_TeamCity_server_and_agent_trust_CVE-2026-63077_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Apache Tomcat cluster encryption — CVE-2026-34486](drafts/reports/Apache_Tomcat_cluster_encryption_CVE-2026-34486_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [IBM Langflow OSS administration — CVE-2026-9198](drafts/reports/IBM_Langflow_OSS_administration_CVE-2026-9198_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.

## 2026-11-28 (IST) — Defensive research drafts

- [Zimbra Collaboration SNMP integration — CVE-2026-73570](drafts/reports/Zimbra_Collaboration_SNMP_integration_CVE-2026-73570_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [TrueConf Server communications service — CVE-2026-72530](drafts/reports/TrueConf_Server_communications_service_CVE-2026-72530_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [MLflow webhook destination trust — CVE-2026-64849](drafts/reports/MLflow_webhook_destination_trust_CVE-2026-64849_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Windows IKE service extensions — CVE-2026-33824](drafts/reports/Windows_IKE_service_extensions_CVE-2026-33824_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Ray developer dashboard trust — CVE-2025-62593](drafts/reports/Ray_developer_dashboard_trust_CVE-2025-62593_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.

## 2026-11-28 (IST) — Defensive research drafts

- [Linux libuser account database integrity — CVE-2015-3246](drafts/reports/Linux_libuser_account_database_integrity_CVE-2015-3246_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Red Hat ABRT privileged crash handling — CVE-2015-5287](drafts/reports/Red_Hat_ABRT_privileged_crash_handling_CVE-2015-5287_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Microsoft SQL Server internal processing — CVE-2019-1068](drafts/reports/Microsoft_SQL_Server_internal_processing_CVE-2019-1068_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Gitea repository hook integrity — CVE-2026-60004](drafts/reports/Gitea_repository_hook_integrity_CVE-2026-60004_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Oracle HTTP and WebLogic proxy integration — CVE-2026-21962](drafts/reports/Oracle_HTTP_and_WebLogic_proxy_integration_CVE-2026-21962_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.

## 2026-11-28 (IST) — Defensive research drafts

- [Sangoma Switchvox SMB — CVE-2026-9586](drafts/reports/Sangoma_Switchvox_SMB_CVE-2026-9586_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [SonicWall SMA1000 appliance requests — CVE-2026-83548](drafts/reports/SonicWall_SMA1000_appliance_requests_CVE-2026-83548_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [PaperCut database connection utilities — CVE-2026-82078](drafts/reports/PaperCut_database_connection_utilities_CVE-2026-82078_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [ownCloud file-access authorization — CVE-2023-49105](drafts/reports/ownCloud_file-access_authorization_CVE-2023-49105_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Ajax.NET Professional application services — CVE-2021-23758](drafts/reports/Ajax.NET_Professional_application_services_CVE-2021-23758_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.

## 2026-11-28 (IST) — Defensive research drafts

- [JFrog Artifactory token scope — CVE-2026-42016](drafts/reports/JFrog_Artifactory_token_scope_CVE-2026-42016_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Cisco Secure Firewall Management Center web trust — CVE-2026-20079](drafts/reports/Cisco_Secure_Firewall_Management_Center_web_trust_CVE-2026-20079_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [N-able N-central management service — CVE-2026-86218](drafts/reports/N-able_N-central_management_service_CVE-2026-86218_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Starlette request URL integrity — CVE-2026-48710](drafts/reports/Starlette_request_URL_integrity_CVE-2026-48710_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Kestra OSS workflow authorization — CVE-2026-49869](drafts/reports/Kestra_OSS_workflow_authorization_CVE-2026-49869_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.

## 2026-11-28 (IST) — Defensive research drafts

- [Zyxel GS1900 switch management — CVE-2026-7273](drafts/reports/Zyxel_GS1900_switch_management_CVE-2026-7273_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Google Pixel cellular modem — CVE-2026-58704](drafts/reports/Google_Pixel_cellular_modem_CVE-2026-58704_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Cisco Identity Services Engine API authorization — CVE-2026-76460](drafts/reports/Cisco_Identity_Services_Engine_API_authorization_CVE-2026-76460_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Acronis Backup hosting plugins — CVE-2026-87886](drafts/reports/Acronis_Backup_hosting_plugins_CVE-2026-87886_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [ConnectWise ScreenConnect client consent — CVE-2026-84869](drafts/reports/ConnectWise_ScreenConnect_client_consent_CVE-2026-84869_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.

## 2026-11-28 (IST) — Defensive research drafts

- [FortiMail appliance file handling — CVE-2026-104286](drafts/reports/FortiMail_appliance_file_handling_CVE-2026-104286_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Cisco Catalyst SD-WAN Manager session trust — CVE-2026-76504](drafts/reports/Cisco_Catalyst_SD-WAN_Manager_session_trust_CVE-2026-76504_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [MikroTik RouterOS SSH authorization — CVE-2026-67279](drafts/reports/MikroTik_RouterOS_SSH_authorization_CVE-2026-67279_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Microsoft SharePoint application integrity — CVE-2026-65660](drafts/reports/Microsoft_SharePoint_application_integrity_CVE-2026-65660_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [F5 BIG-IP APM OAuth policy — CVE-2026-94127](drafts/reports/F5_BIG-IP_APM_OAuth_policy_CVE-2026-94127_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.

## 2026-11-28 (IST) — Defensive research drafts

- [Strapi user-data exposure — CVE-2023-22894](drafts/reports/Strapi_user-data_exposure_CVE-2023-22894_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [ONLYOFFICE Document Server — CVE-2021-3199](drafts/reports/ONLYOFFICE_Document_Server_CVE-2021-3199_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [ProFTPD copy-module access — CVE-2015-3306](drafts/reports/ProFTPD_copy-module_access_CVE-2015-3306_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [NetScaler ADC and Gateway memory safety — CVE-2026-88779](drafts/reports/NetScaler_ADC_and_Gateway_memory_safety_CVE-2026-88779_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Zammad package privilege boundary — CVE-2026-102490](drafts/reports/Zammad_package_privilege_boundary_CVE-2026-102490_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.

## 2026-11-28 (IST) — Defensive research drafts

- [Atlassian Data Center file exposure — CVE-2026-21589](drafts/reports/Atlassian_Data_Center_file_exposure_CVE-2026-21589_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Cisco Secure Email Gateway — CVE-2026-76519](drafts/reports/Cisco_Secure_Email_Gateway_CVE-2026-76519_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Palo Alto Networks PAN-OS management — CVE-2026-0322](drafts/reports/Palo_Alto_Networks_PAN-OS_management_CVE-2026-0322_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [ISC BIND availability — CVE-2015-5477](drafts/reports/ISC_BIND_availability_CVE-2015-5477_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Apache Struts legacy action processing — CVE-2016-3081](drafts/reports/Apache_Struts_legacy_action_processing_CVE-2016-3081_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.

## 2026-11-28 (IST) — Defensive research drafts

- [SiteGuard Server Edition — CVE-2026-106931](drafts/reports/SiteGuard_Server_Edition_CVE-2026-106931_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Plex Media Server — CVE-2026-96656](drafts/reports/Plex_Media_Server_CVE-2026-96656_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Siemens Software Center — CVE-2026-110936](drafts/reports/Siemens_Software_Center_CVE-2026-110936_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [BeyondTrust Remote Support — CVE-2026-102764](drafts/reports/BeyondTrust_Remote_Support_CVE-2026-102764_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Fortinet appliance file access — CVE-2025-61624](drafts/reports/Fortinet_appliance_file_access_CVE-2025-61624_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.

## 2026-11-28 (IST) — Defensive research drafts

- [Linux kernel network-buffer integrity — CVE-2026-46300](drafts/reports/Linux_kernel_network-buffer_integrity_CVE-2026-46300_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Adobe Commerce media handling — CVE-2026-48356](drafts/reports/Adobe_Commerce_media_handling_CVE-2026-48356_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Google Brotli decoder — CVE-2026-111497](drafts/reports/Google_Brotli_decoder_CVE-2026-111497_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Arista VeloCloud Orchestrator — CVE-2026-114625](drafts/reports/Arista_VeloCloud_Orchestrator_CVE-2026-114625_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Collabora built-in CODE Server — CVE-2026-110447](drafts/reports/Collabora_built-in_CODE_Server_CVE-2026-110447_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.

## 2026-11-28 (IST) — Defensive research drafts

- [WordPress Core upgrade integrity — CVE-2026-119977](drafts/reports/WordPress_Core_upgrade_integrity_CVE-2026-119977_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Ivanti Connect Secure file handling — CVE-2026-118527](drafts/reports/Ivanti_Connect_Secure_file_handling_CVE-2026-118527_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [GitLab CI configuration processing — CVE-2026-97229](drafts/reports/GitLab_CI_configuration_processing_CVE-2026-97229_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Cisco ASA and FTD remote-access availability — CVE-2026-76418](drafts/reports/Cisco_ASA_and_FTD_remote-access_availability_CVE-2026-76418_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [VMware ESX audit coverage — CVE-2026-41709](drafts/reports/VMware_ESX_audit_coverage_CVE-2026-41709_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.

## 2026-11-28 (IST) — Defensive research drafts

- [FreeSWITCH — CVE-2026-116779](drafts/reports/FreeSWITCH_CVE-2026-116779_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [SonicWall SonicOS SSLVPN — CVE-2026-19868](drafts/reports/SonicWall_SonicOS_SSLVPN_CVE-2026-19868_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Apple platform pointer authentication — CVE-2024-27834](drafts/reports/Apple_platform_pointer_authentication_CVE-2024-27834_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.

## 2026-11-28 (IST) — Defensive research drafts

- [UnrealIRCd — CVE-2026-114713](drafts/reports/UnrealIRCd_CVE-2026-114713_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Openwave Webtop Media Transcoder — CVE-2026-111793](drafts/reports/Openwave_Webtop_Media_Transcoder_CVE-2026-111793_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Cisco BroadWorks — CVE-2026-20320](drafts/reports/Cisco_BroadWorks_CVE-2026-20320_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Google Chrome desktop — CVE-2026-125350](drafts/reports/Google_Chrome_desktop_CVE-2026-125350_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.

## 2026-11-28 (IST) — Defensive research drafts

- [REDCap — CVE-2026-90817](drafts/reports/REDCap_CVE-2026-90817_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Apache Axis 1.x — CVE-2026-90436](drafts/reports/Apache_Axis_1.x_CVE-2026-90436_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.
- [Puppet Enterprise — CVE-2026-115731](drafts/reports/Puppet_Enterprise_CVE-2026-115731_28%20NOV%202026.md) — sourced release guidance, local evidence procedures and validation limits.

## 2026-11-28 (IST) — v4.1 ten-report execution target (user-approved)

- User requested ten new reports every run and alignment of the scheduler and repository after any shortfall. Exactly ten distinct eligible reports independently confirmed on main is the success target and ceiling; every shortfall is NOT MET with actual attempted alternatives, blockers and checkpoints. Replaced the fixed 50/40/10 allocation with new-publication-first capacity until the target is met or reasonable alternatives are exhausted or materially blocked, followed by remediation and maintenance.
- Preserved all evidence, deduplication, draft-floor, release, independent approval, maturity and read-back requirements; no padding, fabricated reports, guaranteed results or gate relaxation. Aligned policy §§2, 4, 19, 20.1, 21–23 and README. No report content, approvals, workflow or permissions changed. Scheduler must pin this approved revision before use.

## 2026-11-28 (IST) — IBM Aspera Faspex research draft

- Published ibm-aspera-cve-2026-123218 as Research Draft: 24 sections, five V0 native investigations, one exposure and four behavioral hypotheses, five partially mapped scenarios, generated evidence, indicator, validation, playbook and fixture views. Scoped deterministic and bounded secret checks only; independent review, full integration, fixture execution and environment validation pending. No existing report content or approval modified.

- 2026-11-28 (IST) — Hex.pm generated playbook link normalization: corrected relative links for its own directory; canonical input and generated playbook synchronized, report content, tier and maturity unchanged.

## 2026-11-28 (IST) — 1Password backend incident research draft

- Published 1password-backend-incident-nov-2026 as Research Draft with 24 sections, three native investigations and one scope-disabled Sentinel visibility query, all V0; 3 behavioral hypotheses, 4 scenarios, generated evidence, indicator, validation, playbook and fixture artifacts. Draft Floor publisher review passed; independent review, parser, full-tree QA and environment testing pending. No existing report modified.

## 2026-11-28 (IST) — Hex.pm new research draft

- Published hex-pm-security-incident-nov-2026 (CVE-2026-129514) as Research Draft, with 24 sections, 4 native V0 hunts, source/indicator/coverage/validation exports, playbook and unexecuted fixtures. Draft Floor publisher review passed; independent review, full-tree QA and environment testing remain pending. No status upgrade or existing report modification.

## 2026-11-28 (IST) — publication-first execution priority (user-approved)

- User requested new publication take priority. Replaced the 80% remediation-first allocation with 50% new publication (including QA and read-back), 40% existing-report remediation and 10% maintenance. Aim to complete and publish the first eligible candidate early, then continue up to ten; actively use the two draft tiers when their full floor is satisfied. No guaranteed minimum, padding or gate relaxation.
- Clarified scoped deterministic generation and per-candidate validation when unrelated legacy defects prevent full-tree checks; disclose full-tree failures, preserve branch protections, and block any actual candidate or shared integrity defect. Existing-report all-PASS objective and separate delegated verification remain intact.
- Aligned §§2, 4.8, 19, 20.1, 21 and README. No report, approval, validation result, workflow or permission changed. Publisher must pin this approved revision before use.

## 2026-11-28 (IST) — Verifier: Barracuda rev 2 assessed (not promoted); Mitel §03 metrics added

- CTI-TH Verifier (delegated, policy §3.4) independently re-verified `barracuda-nov-2026` rev 2 against freshly fetched CVE 5 CNA records, NVD API, CISA KEV JSON, FIRST EPSS, MNDT-2026-0041/0042, the vendor advisory and Cyber Centre AV26-1112. No factual error found. Gates: Intelligence PASS; Detection PARTIAL; Validation PARTIAL; Documentation FAIL for Reviewed tier; Operational PARTIAL. Not promoted. The publisher's rev 3 (b9ebc24) landed during the run, so rev 3 is queued for fresh verification and no Barracuda report bytes were changed by the verifier.
- `mitel-micollab-cve-2026-133323` v2.1: added sourced primary metrics to §03 (CNA CVSS 3.1 10.0, NVD 9.8, CWE-78, CNA affected range, KEV added 2026-11-25 / due 2026-11-28, EPSS 2026-11-27) with refs [30]–[33]; recorded local Mermaid render PASS for all nine diagrams. Material change: independent re-verification pending in a later run. Indicator rows unchanged; staging, manifest and inventory hashes synced.
- No approvals recorded.

## 2026-11-28 (IST) — Barracuda canonical migration pilot

- Retained original paths and evidence; converted Barracuda rev 2 canonical record to renderer format with legacy snapshot, complete 27-field native hunts and generated companion artifacts. Rev 3 remains PROVISIONAL, V0, independent review pending. No source recertification, environment test or promotion occurred.
- Structural checks in migration: 24 ordered sections and anchors, 2 complete 27-field hunts, exact Markdown reconstruction, no KQL blocks, 4 scenario rows, 3 behavioral/exposure rows; full Python regeneration and CI not executed. Historical provisional-review manifest retained without altering rev 2 findings.

## 2026-11-28 (IST) — all-report remediation priority and v4 path foundation (user-approved)

- User requested repository and scheduled-task updates to bring all reports to genuine PASS. Expanded verifier coverage and added §20.1: remediation-first allocation, revision-specific independent review, measurable backlog, no artificial PASS or relaxed gates.
- Added draft-aware path and banner helper, local benign unit-test suite, and integrated checks into generator and structural inventory checks. The helper's three unit tests passed locally; full repository integration, canonical schema repair and detection validation remain NOT EXECUTED.
- Added all-report verification coverage (including three previously reviewed reports), draft index and readiness notes. Existing report bytes, historical verifier assessments, maturity, report paths and approvals were preserved. No report was newly certified or promoted.

## 2026-11-28 (IST) — Verifier: Barracuda rev 2 corrections (not verified; re-verify pending)

- CTI-TH Verifier (delegated, policy §3.4) assessed `barracuda-nov-2026` rev 1 against primary sources: Intelligence gate FAIL. Rev 1 described CVE-2026-111560 versions as affected only below ADC 6.4.0, WAF 11.0.1, WSG 16.1.100.100, BMA 5.5.4.0 and WCC 2.2.1; CNA disclosure MNDT-2026-0041 lists those versions as affected (inclusive).
- Rev 2 adds CNA original research (MNDT-2026-0041/0042), NVD, CISA KEV feed (added 2026-11-10, due 2026-11-13, forensic triage flagged), FIRST EPSS (2026-11-27), CSA AL-2026-162 and dated chronology; reconciles CNA CVSS 4.0 (9.3/8.6) with NVD CVSS 3.1 (9.8/7.2); records unresolved NVD/CNA version conflicts; adds scenarios S3–S4 and native hunt H2 (V0). No IOCs added (none published). Tier unchanged: PROVISIONAL.
- Synced review manifest, report inventory blob and candidate state; added `state/verification.json`. Material change, so not marked verified this run. No promotion, no approval recorded.

## 2026-11-28 (IST) — v4.0 §3.4 delegated verifier (user-approved)

- Added §3.4 "Delegated verifier" to `templates/CTI-TH-Master-Policy.md`. The user delegated verification and draft-promotion approval to a separate hourly CTI-TH Verifier scheduled task. Its approvals are recorded in `state/approvals.json` as `CTI-TH Verifier (delegated by user)`, and its results in `state/verification.json`.
- Separation of duties: a report the verifier materially changes in a run is re-verified in a later run before it can be marked verified. The verifier creates no new reports and earns no target credit. The user can revoke the delegation at any time.
- All other v4.0 text is unchanged. No report content, validation results, workflows, permissions or approval records changed. Policy approval: user instruction to set up the verifier and commit.
- Scheduler pin: the publishing task's pinned policy SHA must be updated to this commit before it uses §3.4.

## 2026-11-28 (IST) — v4.0 consolidated operating policy (user-approved)

- Added `templates/CTI-TH-Master-Policy.md` as the consolidated v3.0/v3.1 successor. Retained the previous policy at `templates/Master-Scheduled-Task-Instructions.md` and in Git history.
- Preserved the hourly Asia/Kolkata cadence, 0–10 new-report ceiling, separate draft/reviewed locations, approval-gated promotions, 24 report sections, 27 hunt fields, five quality gates, and V0–V5 maturity.
- Clarified COMPLETE versus actual blockers, gate-level release decisions versus executed validation checks, and fail-closed policy retrieval with a verified commit pin. Policy approval: user instruction to fix and activate v4.0.
- Updated the README policy pointer. No report content, validation results, workflow, permissions or approval records changed.

## 2026-11-28 (IST) — v2.1 execution priority

- Synchronized the user-approved scheduled-task instructions: one evidence-complete new nonduplicate report on `main` per run is the operating target, subject to unchanged release gates.
- Added bounded repository census and rolling backlog review, ranked candidate selection and fallback, source-access handling, research-window expansion, explicit validation limitations and atomic publication/verification preference.
- No report content or detection validation status changed. External source and environment availability remain constraints, not waived gates.

## 2026-11-28 (IST) — canonical report directory

- Moved all 14 full reports from the root into `reports/` with unchanged filenames, report IDs, publication dates, anchors and code blocks; rebased report-local artifact links.
- Updated navigation, playbook references, validation manifests, inventory, indicator CSV/JSON source paths and source hashes. Historical commit-pinned evidence URLs remain unchanged.
- Synchronized master scheduled instructions and strengthened structural QA to reject root-level reports and noncanonical manifest paths. No intelligence or detection validation status was promoted.

## 2026-11-28 (IST) — v2.0 repository foundation

- Saved master instructions synchronized as a repository reference; added 24-section report template, 27-field hunt template and independent publication quality gate.
- Established non-destructive directories, report index, evidence/indicator/validation schemas, playbook and fixture templates, and offline structural QA foundation.
- Existing 14 report paths and content retained. Full report migration, independent source reconciliation and per-hunt validation remain work to be evidenced; no automatic promotion of publication class or maturity.

## 2026-11-28 (IST) — legacy artifact inventory and structural checks

- 14 original report paths and blob hashes preserved; 108 existing KQL blocks exported exactly (72 inferred Sentinel, 33 inferred Defender XDR, 3 unclassified), 55 Mermaid blocks inventoried, 133 source table rows staged in 14 CSV/JSON pairs.
- Created report-specific audit manifests and [remediation ledger](validation/Report-Quality-Ledger.md). All 14 remain PARTIAL against v2.0; no validation maturity was promoted.
- Independent content integrity check: all 108 KQL blob hashes matched source blocks; all 14 report Git hashes matched snapshot. This verifies extraction, not query correctness or deployment.
- Strengthened offline QA to catch stale report hashes, exact query-block drift and source-row synchronization. Added read-only structural workflow; actual CI execution status must be checked separately.

## 2026-11-28 (IST) — v2.0 report migration

- Reorganized all 14 reports in place into the 24 canonical sections with direct navigation, retaining prior anchors and original code blocks (108 KQL, 55 Mermaid).
- Added 14 report-specific SOC playbooks, 14 candidate evidence registers and 14 candidate scenario coverage matrices (44 candidate scenarios), synchronized source record line references and report/query manifests.
- Replaced superseded legacy-only indexes and inventory with the current report index, inventory and quality ledger. Original extraction evidence retained under a current filename; Git history and report URLs preserved.
- Structure migration is complete, content assurance PARTIAL. No source, parser, synthetic or live validation was newly executed by this migration.

## 2026-11-28 (IST) — Drupal forensic evidence correction

- Reconciled vendor guidance about pre-update evidence preservation and installation-state changes. Updated report, evidence register, manifest, staging hash, inventory and playbook; report line count, indicator source rows and fenced code retained. No new report or validation maturity promotion.

## 2026-11-28 (IST) — WP Rocket CVE-2026-125812

- Added a 24-section intelligence-reviewed report, 10 suspicious historical source IPs and 13 contextual/behavior/exposure records, five KQL and five native hunts, coverage, evidence, fixtures and playbook. V1 review only; direct KEV check unavailable; no production readiness.

## 2026-11-28 (IST) — Traefik CVE-2026-137481

- Added a 24-section intelligence-reviewed report, 8 V1 investigation designs, two Sentinel query exports, six native investigations, 10 structured exposure/contextual/behavioral records, evidence and scenario coverage, benign fixture expectations and SOC playbook. No verified malicious campaign IOC recovered. No deployment readiness or execution claim.

### 2026-11-28 — Apache HTTP Server
- Added apache-http-server-cve-2026-119618, with evidence, indicator register, scoped hunts, fixture specifications, validation manifest and playbook. V1 manual review; no executed detections or production readiness.

## 2026-11-28 — v3.0 repository foundation

- Synchronize saved v3 master policy, simplify root navigation, introduce canonical detection registry and persistent identity/candidate state. Preserve all report and compatibility export paths. No new intelligence publication or validation certification.

## 2026-11-28 — remove exact duplicate tracked queries

- Retire nine redundant standalone Sentinel Q001 copies; preserve two exact canonical definitions, report content, IDs, coverage and review status. Update nine manifests and review links. Add external compatibility export and duplicate-prevention QA. Historical paths remain accessible at b5fa09231246f9074b9a55d9649fbce5b57ac89e. No new intelligence or detection validation.

## 2026-11-28 — v3.1 provisional release

- Added 10 provisional source-backed reports, canonical intelligence and review manifests. Native hunts V0; no executed detections, full IOC reconciliation or production readiness. Policy synchronization and full semantic dedup pending.
