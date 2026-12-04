# Cyber threat intelligence and threat hunting

Find a product or incident below. Each report opens with a short summary. The analysis below it covers affected versions, evidence, telemetry, investigation procedures and recovery. Expand the diagrams and hunt details as needed. The 30 November 2026 edition adds primary-record checks, runnable KQL, ATT&CK mapping decisions, and numbered diagrams. Source snapshots and telemetry limitations are dated in each report.

- [Reports](reports/) contains one editable Markdown file per topic.
- [Detections](detections/) contains KQL for Microsoft Sentinel and Defender XDR. Each report links its queries. The queries have not been tested against a live tenant.
- [Indicators](indicators/) contains the original nonempty registers, including behavioral observations, product exposure, hashes, addresses and their handling notes. Contextual or unassessed values need corroboration before use.

The [previous repository edition](https://github.com/intomonx/CTI-TH/tree/3fc45d362a254448a102dc375eaadfb9bdb40be4) preserves the full reports, diagrams, evidence tables and review history.

When using the reports, preserve the source, custodian and UTC time for evidence. Gaps in retention or clock alignment limit what a search can establish. Version tables retain the advisory’s range conventions. A missing upper bound requires vendor or distributor confirmation for the installed branch.

## Report index

### 0–C

- [1Password backend and source-control security incident — November 2026](reports/1password-backend-incident-nov-2026.md) — 1 KQL · 2 figures · 6 source URLs
- [Acronis Backup hosting plugins — CVE-2026-87886](reports/acronis-backup-hosting-plugins-cve-2026-87886.md) — 2 KQL · 3 figures · 9 source URLs
- [Active Directory Federation Services privilege scope — CVE-2026-56155](reports/active-directory-federation-services-privilege-scope-cve-2026-56155.md) — 2 KQL · 3 figures · 9 source URLs
- [Adobe ColdFusion file boundaries — CVE-2026-48282](reports/adobe-coldfusion-file-boundaries-cve-2026-48282.md) — 2 KQL · 3 figures · 9 source URLs
- [Adobe Commerce media handling — CVE-2026-48356](reports/adobe-commerce-media-handling-cve-2026-48356.md) — 2 KQL · 3 figures · 10 source URLs
- [Adobe Experience Manager code execution — CVE-2026-123266](reports/Adobe_Experience_Manager_CVE-2026-123266_02%20Dec%202026.md) — 4 KQL · 4 figures · 9 source URLs
- [AhsayCBS replication receiver command injection — CVE-2026-105134](reports/AhsayCBS_Replication_Receiver_CVE-2026-105134_02%20Dec%202026.md) — 4 KQL · 5 figures · 10 source URLs
- [aiohttp pure-Python request header parsing — CVE-2025-69224](reports/aiohttp_Python_Parser_CVE-2025-69224_04%20Dec%202026.md) — 4 KQL · 4 figures · 6 source URLs
- [Ajax.NET Professional application services — CVE-2021-23758](reports/ajax-net-professional-application-services-cve-2021-23758.md) — 1 KQL · 3 figures · 7 source URLs
- [Akamai Ghost edge-to-origin request framing — CVE-2026-26365](reports/Akamai_Ghost_CVE-2026-26365_04%20Dec%202026.md) — 4 KQL · 5 figures · 7 source URLs
- [Apache Axis 1.x — CVE-2026-90436](reports/apache-axis-cve-2026-90436.md) — 1 KQL · 3 figures · 9 source URLs
- [Apache HTTP Server HTTP/2 — CVE-2026-119618](reports/apache-http-server-cve-2026-119618.md) — 3 KQL · 3 figures · 19 source URLs
- [Apache Roller — CVE-2026-129448 / CVE-2026-82384](reports/apache-roller-cve-2026-129448.md) — 1 KQL · 2 figures · 9 source URLs
- [Apache Struts legacy action processing — CVE-2016-3081](reports/apache-struts-legacy-action-processing-cve-2016-3081.md) — 2 KQL · 3 figures · 10 source URLs
- [Apache Tomcat cluster encryption — CVE-2026-34486](reports/apache-tomcat-cluster-encryption-cve-2026-34486.md) — 2 KQL · 3 figures · 10 source URLs
- [Apache Tomcat cluster peer authentication — CVE-2026-133325](reports/Apache_Tomcat_Cluster_CVE-2026-133325_02%20Dec%202026.md) — 5 KQL · 4 figures · 8 source URLs
- [Apple CoreGraphics targeted file-processing vulnerability — CVE-2026-86950](reports/Apple_CoreGraphics_CVE-2026-86950_03%20Dec%202026.md) — 4 KQL · 4 figures · 14 source URLs
- [Apple platform pointer authentication — CVE-2024-27834](reports/apple-platform-pointer-authentication-cve-2024-27834.md) — 1 KQL · 3 figures · 9 source URLs
- [Arista VeloCloud Orchestrator privileged functionality exposure — CVE-2026-93952](reports/Arista_VeloCloud_Orchestrator_CVE-2026-93952_03%20Dec%202026.md) — 6 KQL · 4 figures · 10 source URLs
- [Arista VeloCloud Orchestrator — CVE-2026-114625](reports/arista-velocloud-orchestrator-cve-2026-114625.md) — 1 KQL · 3 figures · 8 source URLs
- [ASP.NET Core Kestrel HTTP request smuggling — CVE-2025-55315](reports/ASP_NET_Core_Kestrel_CVE-2025-55315_04%20Dec%202026.md) — 6 KQL · 4 figures · 12 source URLs
- [Atlassian Data Center file exposure — CVE-2026-21589](reports/atlassian-data-center-file-exposure-cve-2026-21589.md) — 1 KQL · 3 figures · 8 source URLs
- [Azure API Management Classic](reports/azure-apim-classic-mzk9-gh0.md) — 12 KQL · 7 figures · 21 source URLs
- [Balbooa Forms file integrity — CVE-2026-56291](reports/balbooa-forms-file-integrity-cve-2026-56291.md) — 1 KQL · 3 figures · 8 source URLs
- [Barracuda ESG and appliances — CVE-2026-116606 / CVE-2026-111560](reports/barracuda-nov-2026.md) — 1 KQL · 2 figures · 20 source URLs
- [BeyondTrust Remote Support — CVE-2026-102764](reports/beyondtrust-remote-support-cve-2026-102764.md) — 1 KQL · 3 figures · 9 source URLs
- [Broadcom VMware vCenter Directory Service — CVE-2026-123890](reports/vmware-vcenter-cve-2026-123890.md) — 6 KQL · 4 figures · 22 source URLs
- [Check Point Gaia DynamicCLI — CVE-2026-123039](reports/checkpoint-cve-2026-123039.md) — 1 KQL · 3 figures · 7 source URLs
- [Check Point Security Management pre-authentication code execution — CVE-2026-93616](reports/Check_Point_Security_Management_CVE-2026-93616_03%20Dec%202026.md) — 5 KQL · 5 figures · 12 source URLs
- [Check Point SmartConsole authentication — CVE-2026-16232](reports/check-point-smartconsole-authentication-cve-2026-16232.md) — 1 KQL · 3 figures · 9 source URLs
- [Cisco ASA and FTD remote-access availability — CVE-2026-76418](reports/cisco-asa-and-ftd-remote-access-availability-cve-2026-76418.md) — 1 KQL · 3 figures · 8 source URLs
- [Cisco BroadWorks — CVE-2026-20320](reports/cisco-broadworks-cve-2026-20320.md) — 1 KQL · 3 figures · 9 source URLs
- [Cisco Catalyst SD-WAN Manager session trust — CVE-2026-76504](reports/cisco-catalyst-sd-wan-manager-session-trust-cve-2026-76504.md) — 1 KQL · 3 figures · 8 source URLs
- [Cisco Expressway Series — CVE-2026-76466](reports/cisco-expressway-cve-2026-76466.md) — 4 KQL · 4 figures · 13 source URLs
- [Cisco Identity Services Engine API authorization — CVE-2026-76460](reports/cisco-identity-services-engine-api-authorization-cve-2026-76460.md) — 1 KQL · 3 figures · 8 source URLs
- [Cisco IOS 871 web administration — CVE-2008-4128](reports/cisco-ios-871-web-administration-cve-2008-4128.md) — 1 KQL · 3 figures · 7 source URLs
- [Cisco Secure Email Gateway mail-parser command execution — CVE-2026-76461](reports/Cisco_Secure_Email_Gateway_CVE-2026-76461_02%20Dec%202026.md) — 4 KQL · 5 figures · 7 source URLs
- [Cisco Secure Email Gateway — CVE-2026-76519](reports/cisco-secure-email-gateway-cve-2026-76519.md) — 1 KQL · 3 figures · 8 source URLs
- [Cisco Secure Firewall Management Center web trust — CVE-2026-20079](reports/cisco-secure-firewall-management-center-web-trust-cve-2026-20079.md) — 1 KQL · 3 figures · 8 source URLs
- [Collabora built-in CODE Server — CVE-2026-110447](reports/collabora-built-in-code-server-cve-2026-110447.md) — 1 KQL · 3 figures · 8 source URLs
- [ConnectWise ScreenConnect client consent — CVE-2026-84869](reports/connectwise-screenconnect-client-consent-cve-2026-84869.md) — 1 KQL · 3 figures · 8 source URLs
- [CRuby string case-conversion heap overflow — CVE-2026-132825](reports/CRuby_String_Case_Conversion_CVE-2026-132825_03%20Dec%202026.md) — 3 KQL · 4 figures · 9 source URLs

### D–I

- [Danfoss AK-SM 800A refrigeration controllers — CVE-2023-25915](reports/danfoss-ak-sm-800a-cve-2023-25915.md) — 4 KQL · 4 figures · 21 source URLs
- [DD-WRT UPnP service availability — CVE-2021-27137](reports/dd-wrt-upnp-service-availability-cve-2021-27137.md) — 1 KQL · 3 figures · 7 source URLs
- [Drupal Core — CVE-2026-136716 and CVE-2026-132165](reports/drupal-core-cve-2026-136716.md) — 7 KQL · 3 figures · 28 source URLs
- [F5 BIG-IP APM OAuth policy — CVE-2026-94127](reports/f5-big-ip-apm-oauth-policy-cve-2026-94127.md) — 1 KQL · 3 figures · 8 source URLs
- [FortiMail appliance file handling — CVE-2026-104286](reports/fortimail-appliance-file-handling-cve-2026-104286.md) — 1 KQL · 3 figures · 8 source URLs
- [Fortinet appliance file access — CVE-2025-61624](reports/fortinet-appliance-file-access-cve-2025-61624.md) — 1 KQL · 3 figures · 9 source URLs
- [Fortinet FortiSandbox analysis host — CVE-2026-25089](reports/fortinet-fortisandbox-analysis-host-cve-2026-25089.md) — 1 KQL · 3 figures · 9 source URLs
- [FreeSWITCH — CVE-2026-116779](reports/freeswitch-cve-2026-116779.md) — 1 KQL · 3 figures · 8 source URLs
- [GeoServer — CVE-2026-129243 / CVE-2026-120705 / CVE-2026-129244 / CVE-2026-129245 / CVE-2026-129242](reports/geoserver-nov-2026.md) — 1 KQL · 2 figures · 10 source URLs
- [Gitea repository hook integrity — CVE-2026-60004](reports/gitea-repository-hook-integrity-cve-2026-60004.md) — 2 KQL · 3 figures · 9 source URLs
- [Ghost Bits in Java — Cast Attack](reports/Java_Ghost_Bits_Cast_Attack_04%20Dec%202026.md) — 7 KQL · 3 figures · 17 source URLs
- [GitLab CI configuration processing — CVE-2026-97229](reports/gitlab-ci-configuration-processing-cve-2026-97229.md) — 2 KQL · 3 figures · 9 source URLs
- [GitLab repository commits API unauthenticated file read — CVE-2026-85706](reports/GitLab_Repository_Commits_API_CVE-2026-85706_03%20Dec%202026.md) — 6 KQL · 5 figures · 12 source URLs
- [Google Brotli decoder — CVE-2026-111497](reports/google-brotli-decoder-cve-2026-111497.md) — 1 KQL · 3 figures · 6 source URLs
- [Google Chrome desktop — CVE-2026-125350](reports/chromium-cve-2026-125350.md) — 1 KQL · 3 figures · 8 source URLs
- [Google Pixel cellular modem — CVE-2026-58704](reports/google-pixel-cellular-modem-cve-2026-58704.md) — 1 KQL · 3 figures · 7 source URLs
- [GPUStack — CVE-2026-102895](reports/gpustack-cve-2026-102895.md) — 1 KQL · 3 figures · 8 source URLs
- [Hex.pm registry security incident — CVE-2026-129514](reports/hex-pm-security-incident-nov-2026.md) — 1 KQL · 2 figures · 11 source URLs
- [IBM Aspera Faspex — CVE-2026-123218 authorization bypass](reports/ibm-aspera-cve-2026-123218.md) — 1 KQL · 3 figures · 12 source URLs
- [IBM Langflow OSS administration — CVE-2026-9198](reports/ibm-langflow-oss-administration-cve-2026-9198.md) — 1 KQL · 3 figures · 8 source URLs
- [Idunno.AntiCsrf legacy ASP.NET module — CVE-2026-131914](reports/idunno-anticsrf-cve-2026-131914.md) — 7 KQL · 3 figures · 20 source URLs
- [ISC BIND availability — CVE-2015-5477](reports/isc-bind-availability-cve-2015-5477.md) — 1 KQL · 3 figures · 9 source URLs
- [Ivanti Connect Secure broker privilege escalation — CVE-2026-111357](reports/Ivanti_Connect_Secure_CVE-2026-111357_02%20Dec%202026.md) — 4 KQL · 5 figures · 11 source URLs
- [Ivanti Connect Secure file handling — CVE-2026-118527](reports/ivanti-connect-secure-file-handling-cve-2026-118527.md) — 1 KQL · 3 figures · 8 source URLs

### J–N

- [Java SE and OpenJDK — CVE-2026-114938 (Java4Shell)](reports/java-cve-2026-114938.md) — 1 KQL · 2 figures · 9 source URLs
- [Jenkins Gradle Plugin controller-side XML disclosure — CVE-2026-136836](reports/Jenkins_Gradle_Plugin_CVE-2026-136836_03%20Dec%202026.md) — 5 KQL · 4 figures · 9 source URLs
- [Jenkins Pipeline Groovy sandbox escape — CVE-2026-136834](reports/Jenkins_Pipeline_Groovy_CVE-2026-136834_02%20Dec%202026.md) — 5 KQL · 4 figures · 8 source URLs
- [JetBrains TeamCity server and agent trust — CVE-2026-63077](reports/jetbrains-teamcity-server-and-agent-trust-cve-2026-63077.md) — 2 KQL · 3 figures · 9 source URLs
- [JFrog Artifactory anonymous-token exposure — CVE-2026-42018](reports/JFrog_Artifactory_CVE-2026-42018_02%20Dec%202026.md) — 5 KQL · 5 figures · 12 source URLs
- [JFrog Artifactory token scope — CVE-2026-42016](reports/jfrog-artifactory-token-scope-cve-2026-42016.md) — 1 KQL · 3 figures · 8 source URLs
- [Juniper Session Smart Conductor and Router — CVE-2026-103406](reports/juniper-session-smart-cve-2026-103406.md) — 4 KQL · 4 figures · 16 source URLs
- [Kestra OSS workflow authorization — CVE-2026-49869](reports/kestra-oss-workflow-authorization-cve-2026-49869.md) — 1 KQL · 3 figures · 8 source URLs
- [KNX connection authorization lockout — CVE-2023-4346](reports/knx-connection-authorization-lockout-cve-2023-4346.md) — 1 KQL · 3 figures · 7 source URLs
- [Linux kernel network-buffer integrity — CVE-2026-46300](reports/linux-kernel-network-buffer-integrity-cve-2026-46300.md) — 1 KQL · 3 figures · 7 source URLs
- [Linux libuser account database integrity — CVE-2015-3246](reports/linux-libuser-account-database-integrity-cve-2015-3246.md) — 1 KQL · 3 figures · 9 source URLs
- [LiteLLM proxy — CVE-2026-40217](reports/litellm-cve-2026-40217.md) — 1 KQL · 3 figures · 7 source URLs
- [Metabase authentication and database access — CVE-2026-72898](reports/metabase-authentication-and-database-access-cve-2026-72898.md) — 1 KQL · 3 figures · 8 source URLs
- [Microsoft IIS response tampering — CVE-2020-0645](reports/Microsoft_IIS_CVE-2020-0645_04%20Dec%202026.md) — 4 KQL · 4 figures · 9 source URLs
- [Microsoft Outlook — CVE-2026-124194](reports/outlook-cve-2026-124194.md) — 5 KQL · 3 figures · 15 source URLs
- [Microsoft SharePoint application integrity — CVE-2026-65660](reports/microsoft-sharepoint-application-integrity-cve-2026-65660.md) — 6 KQL · 3 figures · 14 source URLs
- [Microsoft SQL Server internal processing — CVE-2019-1068](reports/microsoft-sql-server-internal-processing-cve-2019-1068.md) — 5 KQL · 3 figures · 14 source URLs
- [MikroTik RouterOS bandwidth-test memory disclosure and restart — CVE-2026-67277](reports/MikroTik_RouterOS_Bandwidth_Test_CVE-2026-67277_03%20Dec%202026.md) — 4 KQL · 4 figures · 6 source URLs
- [MikroTik RouterOS SSH authorization — CVE-2026-67279](reports/mikrotik-routeros-ssh-authorization-cve-2026-67279.md) — 1 KQL · 3 figures · 9 source URLs
- [Mitel MiCollab — CVE-2026-133323](reports/mitel-micollab-cve-2026-133323.md) — 25 KQL · 10 figures · 77 source URLs
- [MLflow webhook destination trust — CVE-2026-64849](reports/mlflow-webhook-destination-trust-cve-2026-64849.md) — 1 KQL · 3 figures · 8 source URLs
- [N-able MailAssure / SpamExperts — CVE-2026-134624](reports/n-able-mailassure-cve-2026-134624.md) — 4 KQL · 4 figures · 14 source URLs
- [N-able N-central management service — CVE-2026-86218](reports/n-able-n-central-management-service-cve-2026-86218.md) — 1 KQL · 3 figures · 9 source URLs
- [NetScaler ADC and Gateway memory safety — CVE-2026-88779](reports/netscaler-adc-and-gateway-memory-safety-cve-2026-88779.md) — 1 KQL · 3 figures · 9 source URLs
- [NetScaler ADC and Gateway unauthenticated command execution — CVE-2026-88771](reports/NetScaler_ADC_Gateway_CVE-2026-88771_02%20Dec%202026.md) — 4 KQL · 3 figures · 7 source URLs
- [Node.js websocket-driver message duplication and process crash — CVE-2026-140004](reports/Node_WebSocket_Driver_CVE-2026-140004_03%20Dec%202026.md) — 3 KQL · 3 figures · 6 source URLs

### O–S

- [ONLYOFFICE Document Server — CVE-2021-3199](reports/onlyoffice-document-server-cve-2021-3199.md) — 1 KQL · 3 figures · 7 source URLs
- [OpenSSH on Alpine Linux — CVE-2026-123158](reports/openssh-cve-2026-123158.md) — 1 KQL · 3 figures · 7 source URLs
- [Openwave Webtop Media Transcoder — CVE-2026-111793](reports/openwave-cve-2026-111793.md) — 1 KQL · 3 figures · 8 source URLs
- [Optimizely Web Experimentation supply-chain compromise — CVE-2026-132224](reports/optimizely-web-experimentation-cve-2026-132224.md) — 4 KQL · 3 figures · 19 source URLs
- [Oracle E-Business Suite Payments transmission — CVE-2026-46817](reports/oracle-e-business-suite-payments-transmission-cve-2026-46817.md) — 1 KQL · 3 figures · 8 source URLs
- [Oracle HTTP and WebLogic proxy integration — CVE-2026-21962](reports/oracle-http-and-weblogic-proxy-integration-cve-2026-21962.md) — 1 KQL · 3 figures · 8 source URLs
- [ownCloud file-access authorization — CVE-2023-49105](reports/owncloud-file-access-authorization-cve-2023-49105.md) — 1 KQL · 3 figures · 8 source URLs
- [Palo Alto Networks PAN-OS management — CVE-2026-0322](reports/palo-alto-networks-pan-os-management-cve-2026-0322.md) — 1 KQL · 3 figures · 8 source URLs
- [PaperCut database connection utilities — CVE-2026-82078](reports/papercut-database-connection-utilities-cve-2026-82078.md) — 1 KQL · 3 figures · 9 source URLs
- [PaperCut NG and MF administrative configuration access — CVE-2026-81578](reports/PaperCut_NG_MF_Management_CVE-2026-81578_03%20Dec%202026.md) — 4 KQL · 5 figures · 10 source URLs
- [PHP legacy CGI query argument handling — CVE-2012-1823](reports/PHP_CGI_Legacy_CVE-2012-1823_04%20Dec%202026.md) — 4 KQL · 6 figures · 11 source URLs
- [PHP runtime (PHP2Shell) — CVE-2026-109618 / CVE-2026-109619](reports/php2shell.md) — 1 KQL · 2 figures · 9 source URLs
- [PHP-CGI on Windows argument injection — CVE-2024-4577](reports/PHP_CGI_Windows_CVE-2024-4577_04%20Dec%202026.md) — 7 KQL · 6 figures · 18 source URLs
- [Plex Media Server transcode request forgery — CVE-2026-96655](reports/Plex_Media_Server_Transcoder_CVE-2026-96655_02%20Dec%202026.md) — 3 KQL · 4 figures · 7 source URLs
- [Plex Media Server — CVE-2026-96656](reports/plex-media-server-cve-2026-96656.md) — 2 KQL · 3 figures · 10 source URLs
- [PolinRider — Global Software Supply-Chain Attack](reports/polinrider-supply-chain.md) — 17 KQL · 9 figures · 42 source URLs
- [ProFTPD copy-module access — CVE-2015-3306](reports/proftpd-copy-module-access-cve-2015-3306.md) — 1 KQL · 3 figures · 7 source URLs
- [Progress LoadMaster ADC management — CVE-2026-8037](reports/progress-loadmaster-adc-management-cve-2026-8037.md) — 1 KQL · 3 figures · 8 source URLs
- [Project MONAI Label — CVE-2026-133968](reports/monai-label-cve-2026-133968.md) — 6 KQL · 4 figures · 23 source URLs
- [Puppet Enterprise — CVE-2026-115731](reports/puppet-cve-2026-115731.md) — 2 KQL · 3 figures · 12 source URLs
- [Ray developer dashboard trust — CVE-2025-62593](reports/ray-developer-dashboard-trust-cve-2025-62593.md) — 1 KQL · 3 figures · 8 source URLs
- [Red Hat ABRT privileged crash handling — CVE-2015-5287](reports/red-hat-abrt-privileged-crash-handling-cve-2015-5287.md) — 1 KQL · 3 figures · 7 source URLs
- [REDCap — CVE-2026-90817](reports/redcap-cve-2026-90817.md) — 1 KQL · 3 figures · 9 source URLs
- [Rejetto HFS administrator session forgery — CVE-2026-61500](reports/Rejetto_HFS_CVE-2026-61500_02%20Dec%202026.md) — 4 KQL · 5 figures · 8 source URLs
- [Ruby Rack host allowlist and generated URL integrity — CVE-2026-34835](reports/Ruby_Rack_Host_CVE-2026-34835_04%20Dec%202026.md) — 4 KQL · 5 figures · 8 source URLs
- [Sangoma Switchvox SMB — CVE-2026-9586](reports/sangoma-switchvox-smb-cve-2026-9586.md) — 1 KQL · 3 figures · 8 source URLs
- [SAP ABAP SAML service-provider impersonation — CVE-2026-120017](reports/SAP_ABAP_SAML_CVE-2026-120017_02%20Dec%202026.md) — 4 KQL · 3 figures · 9 source URLs
- [SAP Cloud SDK for Python tenant identity — CVE-2026-109799](reports/SAP_Cloud_SDK_Python_CVE-2026-109799_02%20Dec%202026.md) — 3 KQL · 3 figures · 7 source URLs
- [SAP NetWeaver Enterprise Portal — CVE-2025-42884](reports/sap-netweaver-cve-2025-42884.md) — 6 KQL · 4 figures · 21 source URLs
- [SAP NetWeaver Knowledge Management XML Forms code injection — CVE-2026-109803](reports/SAP_NetWeaver_XML_Forms_CVE-2026-109803_03%20Dec%202026.md) — 4 KQL · 3 figures · 11 source URLs
- [SAP Web Intelligence OLAP connection requests — CVE-2026-109798](reports/SAP_Web_Intelligence_CVE-2026-109798_02%20Dec%202026.md) — 4 KQL · 4 figures · 9 source URLs
- [Siemens Software Center — CVE-2026-110936](reports/siemens-software-center-cve-2026-110936.md) — 1 KQL · 3 figures · 9 source URLs
- [SimpleHelp OIDC session identity — CVE-2026-48558](reports/simplehelp-oidc-session-identity-cve-2026-48558.md) — 1 KQL · 3 figures · 8 source URLs
- [SiteGuard Server Edition — CVE-2026-106931](reports/siteguard-server-edition-cve-2026-106931.md) — 1 KQL · 3 figures · 8 source URLs
- [SonicWall SMA1000 appliance requests — CVE-2026-83548](reports/sonicwall-sma1000-appliance-requests-cve-2026-83548.md) — 1 KQL · 3 figures · 8 source URLs
- [SonicWall SonicOS SSLVPN — CVE-2026-19868](reports/sonicwall-cve-2026-19868.md) — 1 KQL · 3 figures · 9 source URLs
- [Starlette request URL integrity — CVE-2026-48710](reports/starlette-request-url-integrity-cve-2026-48710.md) — 5 KQL · 4 figures · 18 source URLs
- [Strapi user-data exposure — CVE-2023-22894](reports/strapi-user-data-exposure-cve-2023-22894.md) — 1 KQL · 3 figures · 8 source URLs
- [Synology DSM and BeeStation OAuth Service — CVE-2026-120382](reports/Synology_OAuth_Service_CVE-2026-120382_02%20Dec%202026.md) — 5 KQL · 5 figures · 7 source URLs
- [Synology DSM and BeeStation — CVE-2024-10441](reports/synology-cve-2024-10441.md) — 1 KQL · 3 figures · 8 source URLs

### T–Z

- [Thunderbird forwarded-attachment disclosure — CVE-2026-126132](reports/Mozilla_Thunderbird_CVE-2026-126132_02%20Dec%202026.md) — 3 KQL · 3 figures · 9 source URLs
- [Traefik Proxy — CVE-2026-137481](reports/traefik-cve-2026-137481.md) — 2 KQL · 3 figures · 20 source URLs
- [TrueConf Server communications service — CVE-2026-72530](reports/trueconf-server-communications-service-cve-2026-72530.md) — 1 KQL · 3 figures · 8 source URLs
- [TYPO3 form upload path disclosure — CVE-2026-125160](reports/TYPO3_Form_Framework_CVE-2026-125160_02%20Dec%202026.md) — 3 KQL · 4 figures · 6 source URLs
- [UniFi Access controller privilege escalation — CVE-2026-132802](reports/UniFi_Access_CVE-2026-132802_02%20Dec%202026.md) — 5 KQL · 4 figures · 7 source URLs
- [UnrealIRCd — CVE-2026-114713](reports/unrealircd-cve-2026-114713.md) — 1 KQL · 3 figures · 8 source URLs
- [Vates Xen Orchestra — CVE-2026-133469](reports/xen-orchestra-cve-2026-133469.md) — 7 KQL · 3 figures · 23 source URLs
- [VMware ESX audit coverage — CVE-2026-41709](reports/vmware-esx-audit-coverage-cve-2026-41709.md) — 1 KQL · 3 figures · 7 source URLs
- [Windows HTTP.sys resource exhaustion — CVE-2026-49787](reports/Windows_HTTPsys_CVE-2026-49787_04%20Dec%202026.md) — 4 KQL · 4 figures · 9 source URLs
- [Windows IKE service extensions — CVE-2026-33824](reports/windows-ike-service-extensions-cve-2026-33824.md) — 1 KQL · 3 figures · 8 source URLs
- [Windows Shell security-feature bypass — CVE-2026-96951](reports/Windows_Shell_CVE-2026-96951_02%20Dec%202026.md) — 4 KQL · 3 figures · 10 source URLs
- [Windows Update Stack local privilege escalation — CVE-2026-81963](reports/Windows_Update_Stack_CVE-2026-81963_02%20Dec%202026.md) — 4 KQL · 5 figures · 11 source URLs
- [WordPress Core upgrade integrity — CVE-2026-119977](reports/wordpress-cve-2026-119977.md) — 1 KQL · 3 figures · 8 source URLs
- [WordPress page-template file inclusion — CVE-2026-87902](reports/WordPress_Page_Templates_CVE-2026-87902_02%20Dec%202026.md) — 4 KQL · 4 figures · 9 source URLs
- [WP Rocket — CVE-2026-125812](reports/wp-rocket-cve-2026-125812.md) — 5 KQL · 3 figures · 26 source URLs
- [Zammad package privilege boundary — CVE-2026-102490](reports/zammad-package-privilege-boundary-cve-2026-102490.md) — 1 KQL · 3 figures · 9 source URLs
- [Zimbra Collaboration SNMP integration — CVE-2026-73570](reports/zimbra-collaboration-snmp-integration-cve-2026-73570.md) — 2 KQL · 3 figures · 9 source URLs
- [Zyxel GS1900 switch management — CVE-2026-7273](reports/zyxel-gs1900-switch-management-cve-2026-7273.md) — 1 KQL · 3 figures · 8 source URLs
