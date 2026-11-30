# Cyber threat intelligence and threat hunting

Find a product or incident below. Each report opens with a short summary. The analysis below it covers affected versions, evidence, telemetry, investigation procedures and recovery. Expand the diagrams and hunt details as needed. Findings reflect the sources reviewed through 29 November 2026.

- [Reports](reports/) contains one editable Markdown file per topic.
- [Detections](detections/) contains KQL for Microsoft Sentinel and Defender XDR. Each report links its queries. The queries have not been tested against a live tenant.
- [Indicators](indicators/) contains the original nonempty registers, including behavioral observations, product exposure, hashes, addresses and their handling notes. Contextual or unassessed values need corroboration before use.

The [previous repository edition](https://github.com/intomonx/CTI-TH/tree/3fc45d362a254448a102dc375eaadfb9bdb40be4) preserves the full reports, diagrams, evidence tables and review history.

When using the reports, preserve the source, custodian and UTC time for evidence. Gaps in retention or clock alignment limit what a search can establish. Version tables retain the advisory’s range conventions. A missing upper bound requires vendor or distributor confirmation for the installed branch.

## Report index

### 0–C

- [1Password backend and source-control security incident — November 2026](reports/1password-backend-incident-nov-2026.md)
- [Acronis Backup hosting plugins — CVE-2026-87886](reports/acronis-backup-hosting-plugins-cve-2026-87886.md)
- [Active Directory Federation Services privilege scope — CVE-2026-56155](reports/active-directory-federation-services-privilege-scope-cve-2026-56155.md)
- [Adobe ColdFusion file boundaries — CVE-2026-48282](reports/adobe-coldfusion-file-boundaries-cve-2026-48282.md)
- [Adobe Commerce media handling — CVE-2026-48356](reports/adobe-commerce-media-handling-cve-2026-48356.md)
- [Ajax.NET Professional application services — CVE-2021-23758](reports/ajax-net-professional-application-services-cve-2021-23758.md)
- [Apache Axis 1.x — CVE-2026-90436](reports/apache-axis-cve-2026-90436.md)
- [Apache HTTP Server HTTP/2 — CVE-2026-119618](reports/apache-http-server-cve-2026-119618.md)
- [Apache Roller — CVE-2026-129448 / CVE-2026-82384](reports/apache-roller-cve-2026-129448.md)
- [Apache Struts legacy action processing — CVE-2016-3081](reports/apache-struts-legacy-action-processing-cve-2016-3081.md)
- [Apache Tomcat cluster encryption — CVE-2026-34486](reports/apache-tomcat-cluster-encryption-cve-2026-34486.md)
- [Apple platform pointer authentication — CVE-2024-27834](reports/apple-platform-pointer-authentication-cve-2024-27834.md)
- [Arista VeloCloud Orchestrator — CVE-2026-114625](reports/arista-velocloud-orchestrator-cve-2026-114625.md)
- [Atlassian Data Center file exposure — CVE-2026-21589](reports/atlassian-data-center-file-exposure-cve-2026-21589.md)
- [Azure API Management Classic](reports/azure-apim-classic-mzk9-gh0.md)
- [Balbooa Forms file integrity — CVE-2026-56291](reports/balbooa-forms-file-integrity-cve-2026-56291.md)
- [Barracuda ESG and appliances — CVE-2026-116606 / CVE-2026-111560](reports/barracuda-nov-2026.md)
- [BeyondTrust Remote Support — CVE-2026-102764](reports/beyondtrust-remote-support-cve-2026-102764.md)
- [Broadcom VMware vCenter Directory Service — CVE-2026-123890](reports/vmware-vcenter-cve-2026-123890.md)
- [Check Point Gaia DynamicCLI — CVE-2026-123039](reports/checkpoint-cve-2026-123039.md)
- [Check Point SmartConsole authentication — CVE-2026-16232](reports/check-point-smartconsole-authentication-cve-2026-16232.md)
- [Cisco ASA and FTD remote-access availability — CVE-2026-76418](reports/cisco-asa-and-ftd-remote-access-availability-cve-2026-76418.md)
- [Cisco BroadWorks — CVE-2026-20320](reports/cisco-broadworks-cve-2026-20320.md)
- [Cisco Catalyst SD-WAN Manager session trust — CVE-2026-76504](reports/cisco-catalyst-sd-wan-manager-session-trust-cve-2026-76504.md)
- [Cisco Expressway Series — CVE-2026-76466](reports/cisco-expressway-cve-2026-76466.md)
- [Cisco Identity Services Engine API authorization — CVE-2026-76460](reports/cisco-identity-services-engine-api-authorization-cve-2026-76460.md)
- [Cisco IOS 871 web administration — CVE-2008-4128](reports/cisco-ios-871-web-administration-cve-2008-4128.md)
- [Cisco Secure Email Gateway — CVE-2026-76519](reports/cisco-secure-email-gateway-cve-2026-76519.md)
- [Cisco Secure Firewall Management Center web trust — CVE-2026-20079](reports/cisco-secure-firewall-management-center-web-trust-cve-2026-20079.md)
- [Collabora built-in CODE Server — CVE-2026-110447](reports/collabora-built-in-code-server-cve-2026-110447.md)
- [ConnectWise ScreenConnect client consent — CVE-2026-84869](reports/connectwise-screenconnect-client-consent-cve-2026-84869.md)

### D–I

- [Danfoss AK-SM 800A refrigeration controllers — CVE-2023-25915](reports/danfoss-ak-sm-800a-cve-2023-25915.md)
- [DD-WRT UPnP service availability — CVE-2021-27137](reports/dd-wrt-upnp-service-availability-cve-2021-27137.md)
- [Drupal Core — CVE-2026-136716 and CVE-2026-132165](reports/drupal-core-cve-2026-136716.md)
- [F5 BIG-IP APM OAuth policy — CVE-2026-94127](reports/f5-big-ip-apm-oauth-policy-cve-2026-94127.md)
- [FortiMail appliance file handling — CVE-2026-104286](reports/fortimail-appliance-file-handling-cve-2026-104286.md)
- [Fortinet appliance file access — CVE-2025-61624](reports/fortinet-appliance-file-access-cve-2025-61624.md)
- [Fortinet FortiSandbox analysis host — CVE-2026-25089](reports/fortinet-fortisandbox-analysis-host-cve-2026-25089.md)
- [FreeSWITCH — CVE-2026-116779](reports/freeswitch-cve-2026-116779.md)
- [GeoServer — CVE-2026-129243 / CVE-2026-120705 / CVE-2026-129244 / CVE-2026-129245 / CVE-2026-129242](reports/geoserver-nov-2026.md)
- [Gitea repository hook integrity — CVE-2026-60004](reports/gitea-repository-hook-integrity-cve-2026-60004.md)
- [GitLab CI configuration processing — CVE-2026-97229](reports/gitlab-ci-configuration-processing-cve-2026-97229.md)
- [Google Brotli decoder — CVE-2026-111497](reports/google-brotli-decoder-cve-2026-111497.md)
- [Google Chrome desktop — CVE-2026-125350](reports/chromium-cve-2026-125350.md)
- [Google Pixel cellular modem — CVE-2026-58704](reports/google-pixel-cellular-modem-cve-2026-58704.md)
- [GPUStack — CVE-2026-102895](reports/gpustack-cve-2026-102895.md)
- [Hex.pm registry security incident — CVE-2026-129514](reports/hex-pm-security-incident-nov-2026.md)
- [IBM Aspera Faspex — CVE-2026-123218 authorization bypass](reports/ibm-aspera-cve-2026-123218.md)
- [IBM Langflow OSS administration — CVE-2026-9198](reports/ibm-langflow-oss-administration-cve-2026-9198.md)
- [Idunno.AntiCsrf legacy ASP.NET module — CVE-2026-131914](reports/idunno-anticsrf-cve-2026-131914.md)
- [ISC BIND availability — CVE-2015-5477](reports/isc-bind-availability-cve-2015-5477.md)
- [Ivanti Connect Secure file handling — CVE-2026-118527](reports/ivanti-connect-secure-file-handling-cve-2026-118527.md)

### J–N

- [Java SE and OpenJDK — CVE-2026-114938 (Java4Shell)](reports/java-cve-2026-114938.md)
- [JetBrains TeamCity server and agent trust — CVE-2026-63077](reports/jetbrains-teamcity-server-and-agent-trust-cve-2026-63077.md)
- [JFrog Artifactory token scope — CVE-2026-42016](reports/jfrog-artifactory-token-scope-cve-2026-42016.md)
- [Juniper Session Smart Conductor and Router — CVE-2026-103406](reports/juniper-session-smart-cve-2026-103406.md)
- [Kestra OSS workflow authorization — CVE-2026-49869](reports/kestra-oss-workflow-authorization-cve-2026-49869.md)
- [KNX connection authorization lockout — CVE-2023-4346](reports/knx-connection-authorization-lockout-cve-2023-4346.md)
- [Linux kernel network-buffer integrity — CVE-2026-46300](reports/linux-kernel-network-buffer-integrity-cve-2026-46300.md)
- [Linux libuser account database integrity — CVE-2015-3246](reports/linux-libuser-account-database-integrity-cve-2015-3246.md)
- [LiteLLM proxy — CVE-2026-40217](reports/litellm-cve-2026-40217.md)
- [Metabase authentication and database access — CVE-2026-72898](reports/metabase-authentication-and-database-access-cve-2026-72898.md)
- [Microsoft Outlook — CVE-2026-124194](reports/outlook-cve-2026-124194.md)
- [Microsoft SharePoint application integrity — CVE-2026-65660](reports/microsoft-sharepoint-application-integrity-cve-2026-65660.md)
- [Microsoft SQL Server internal processing — CVE-2019-1068](reports/microsoft-sql-server-internal-processing-cve-2019-1068.md)
- [MikroTik RouterOS SSH authorization — CVE-2026-67279](reports/mikrotik-routeros-ssh-authorization-cve-2026-67279.md)
- [Mitel MiCollab — CVE-2026-133323](reports/mitel-micollab-cve-2026-133323.md)
- [MLflow webhook destination trust — CVE-2026-64849](reports/mlflow-webhook-destination-trust-cve-2026-64849.md)
- [N-able MailAssure / SpamExperts — CVE-2026-134624](reports/n-able-mailassure-cve-2026-134624.md)
- [N-able N-central management service — CVE-2026-86218](reports/n-able-n-central-management-service-cve-2026-86218.md)
- [NetScaler ADC and Gateway memory safety — CVE-2026-88779](reports/netscaler-adc-and-gateway-memory-safety-cve-2026-88779.md)

### O–S

- [ONLYOFFICE Document Server — CVE-2021-3199](reports/onlyoffice-document-server-cve-2021-3199.md)
- [OpenSSH on Alpine Linux — CVE-2026-123158](reports/openssh-cve-2026-123158.md)
- [Openwave Webtop Media Transcoder — CVE-2026-111793](reports/openwave-cve-2026-111793.md)
- [Optimizely Web Experimentation supply-chain compromise — CVE-2026-132224](reports/optimizely-web-experimentation-cve-2026-132224.md)
- [Oracle E-Business Suite Payments transmission — CVE-2026-46817](reports/oracle-e-business-suite-payments-transmission-cve-2026-46817.md)
- [Oracle HTTP and WebLogic proxy integration — CVE-2026-21962](reports/oracle-http-and-weblogic-proxy-integration-cve-2026-21962.md)
- [ownCloud file-access authorization — CVE-2023-49105](reports/owncloud-file-access-authorization-cve-2023-49105.md)
- [Palo Alto Networks PAN-OS management — CVE-2026-0322](reports/palo-alto-networks-pan-os-management-cve-2026-0322.md)
- [PaperCut database connection utilities — CVE-2026-82078](reports/papercut-database-connection-utilities-cve-2026-82078.md)
- [PHP runtime (PHP2Shell) — CVE-2026-109618 / CVE-2026-109619](reports/php2shell.md)
- [Plex Media Server — CVE-2026-96656](reports/plex-media-server-cve-2026-96656.md)
- [PolinRider — Global Software Supply-Chain Attack](reports/polinrider-supply-chain.md)
- [ProFTPD copy-module access — CVE-2015-3306](reports/proftpd-copy-module-access-cve-2015-3306.md)
- [Progress LoadMaster ADC management — CVE-2026-8037](reports/progress-loadmaster-adc-management-cve-2026-8037.md)
- [Project MONAI Label — CVE-2026-133968](reports/monai-label-cve-2026-133968.md)
- [Puppet Enterprise — CVE-2026-115731](reports/puppet-cve-2026-115731.md)
- [Ray developer dashboard trust — CVE-2025-62593](reports/ray-developer-dashboard-trust-cve-2025-62593.md)
- [Red Hat ABRT privileged crash handling — CVE-2015-5287](reports/red-hat-abrt-privileged-crash-handling-cve-2015-5287.md)
- [REDCap — CVE-2026-90817](reports/redcap-cve-2026-90817.md)
- [Sangoma Switchvox SMB — CVE-2026-9586](reports/sangoma-switchvox-smb-cve-2026-9586.md)
- [SAP NetWeaver Enterprise Portal — CVE-2025-42884](reports/sap-netweaver-cve-2025-42884.md)
- [Siemens Software Center — CVE-2026-110936](reports/siemens-software-center-cve-2026-110936.md)
- [SimpleHelp OIDC session identity — CVE-2026-48558](reports/simplehelp-oidc-session-identity-cve-2026-48558.md)
- [SiteGuard Server Edition — CVE-2026-106931](reports/siteguard-server-edition-cve-2026-106931.md)
- [SonicWall SMA1000 appliance requests — CVE-2026-83548](reports/sonicwall-sma1000-appliance-requests-cve-2026-83548.md)
- [SonicWall SonicOS SSLVPN — CVE-2026-19868](reports/sonicwall-cve-2026-19868.md)
- [Starlette request URL integrity — CVE-2026-48710](reports/starlette-request-url-integrity-cve-2026-48710.md)
- [Strapi user-data exposure — CVE-2023-22894](reports/strapi-user-data-exposure-cve-2023-22894.md)
- [Synology DSM and BeeStation — CVE-2024-10441](reports/synology-cve-2024-10441.md)

### T–Z

- [Traefik Proxy — CVE-2026-137481](reports/traefik-cve-2026-137481.md)
- [TrueConf Server communications service — CVE-2026-72530](reports/trueconf-server-communications-service-cve-2026-72530.md)
- [UnrealIRCd — CVE-2026-114713](reports/unrealircd-cve-2026-114713.md)
- [Vates Xen Orchestra — CVE-2026-133469](reports/xen-orchestra-cve-2026-133469.md)
- [VMware ESX audit coverage — CVE-2026-41709](reports/vmware-esx-audit-coverage-cve-2026-41709.md)
- [Windows IKE service extensions — CVE-2026-33824](reports/windows-ike-service-extensions-cve-2026-33824.md)
- [WordPress Core upgrade integrity — CVE-2026-119977](reports/wordpress-cve-2026-119977.md)
- [WP Rocket — CVE-2026-125812](reports/wp-rocket-cve-2026-125812.md)
- [Zammad package privilege boundary — CVE-2026-102490](reports/zammad-package-privilege-boundary-cve-2026-102490.md)
- [Zimbra Collaboration SNMP integration — CVE-2026-73570](reports/zimbra-collaboration-snmp-integration-cve-2026-73570.md)
- [Zyxel GS1900 switch management — CVE-2026-7273](reports/zyxel-gs1900-switch-management-cve-2026-7273.md)
