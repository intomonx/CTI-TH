# CTI report — unified v2.0 template

> [!IMPORTANT]
> Template only. Publish the completed report in `reports/`, never the root. Use relative links to supporting artifact folders (`../validation/`, `../indicators/`, `../playbooks/`, `../detections/`). Remove instructional text and supply source-backed content. Unknown or not applicable requires rationale. Do not publish placeholders as reviewed intelligence.

## Navigation

- [00. Report metadata](#section-00)
- [01. Executive briefing](#section-01)
- [02. Incident chronology and intelligence confidence](#section-02)
- [03. Vulnerability intelligence](#section-03)
- [04. Threat actor and campaign intelligence](#section-04)
- [05. Technical vulnerability analysis](#section-05)
- [06. Technical architecture and trust boundaries](#section-06)
- [07. Exposure assessment and asset inventory](#section-07)
- [08. Attack scenarios and attack lifecycle](#section-08)
- [09. Business impact and blast radius](#section-09)
- [10. Dedicated IOC and IOA intelligence register](#section-10)
- [11. Telemetry and forensic visibility](#section-11)
- [12. Indicator-based threat hunting](#section-12)
- [13. Behavior-based threat hunting](#section-13)
- [14. Anomaly-based threat hunting](#section-14)
- [15. Identity and downstream resource hunting](#section-15)
- [16. Product-native forensic investigation](#section-16)
- [17. Detection engineering](#section-17)
- [18. SOC triage and investigation playbook](#section-18)
- [19. Containment, remediation and recovery](#section-19)
- [20. Post-remediation threat hunting](#section-20)
- [21. Detection testing and validation](#section-21)
- [22. Incident closure criteria](#section-22)
- [23. References and unresolved intelligence gaps](#section-23)

<a name="section-00"></a>

## 00. Report metadata

Report ID, vendor, product, CVE/advisory IDs, original publication IST, research cutoff UTC, last updated, revision, confidence, publication class, validation status.


<a name="section-01"></a>

## 01. Executive briefing

Severity, exploitation status, business impact, immediate SOC actions and verified findings.


<a name="section-02"></a>

## 02. Incident chronology and intelligence confidence

UTC timeline; evidence IDs, sources, contradictions, confidence and unknowns.

| Evidence ID | Claim | Source URL | Published UTC/date | Accessed UTC | Confidence | Limitations |
|---|---|---|---|---|---|---|


<a name="section-03"></a>

## 03. Vulnerability intelligence

CVE/CWE, CVSS version/score/vector, EPSS probability/percentile/date, KEV, ransomware, prerequisites, affected/fixed versions and mitigations.


<a name="section-04"></a>

## 04. Threat actor and campaign intelligence

Supported actor/campaign aliases, targeting, geography, sectors, objectives and observed tooling; alternative explanations.


<a name="section-05"></a>

## 05. Technical vulnerability analysis

Component, mechanism, prerequisites, authentication, trust-boundary failure and potential impact; defensive only.


<a name="section-06"></a>

## 06. Technical architecture and trust boundaries

Management/data planes, authentication, dependencies, privileged components and Mermaid.


<a name="section-07"></a>

## 07. Exposure assessment and asset inventory

Authorized inventory, running version, historical reachability, vulnerable configurations, owner and coverage.


<a name="section-08"></a>

## 08. Attack scenarios and attack lifecycle

Scenario IDs linked to evidence, observed vs hypothesized lifecycle, ATT&CK and scenario coverage.

| Scenario ID | Evidence ID | Attack behavior | ATT&CK | Telemetry | Hunt ID | Coverage | Validation |
|---|---|---|---|---|---|---|---|


<a name="section-09"></a>

## 09. Business impact and blast radius

Direct/downstream systems, identities, trust, data, backups, dependencies, RTO/RPO and continuity.


<a name="section-10"></a>

## 10. Dedicated IOC and IOA intelligence register

Source-reconciled register; exact indicators, evidence IDs, classifications, first/last seen, scope, confidence, scenario/hunt links and handling.

| Indicator ID | Type | Value | Classification | Evidence ID | Source | First seen | Last seen | Confidence | Campaign | Scenario ID | Hunt ID | Handling | Limitations |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|


<a name="section-11"></a>

## 11. Telemetry and forensic visibility

Connector/table/field/retention inventory, telemetry gaps, alternative evidence, chain of custody.


<a name="section-12"></a>

## 12. Indicator-based threat hunting

Time-bounded exact matching of applicable verified IOCs and separately identified exposure artifacts.


<a name="section-13"></a>

## 13. Behavior-based threat hunting

Scenario-specific observed/hypothetical behavior with documented evidence.


<a name="section-14"></a>

## 14. Anomaly-based threat hunting

Disjoint baseline/current windows, tuning, rare activity and trust crossings.


<a name="section-15"></a>

## 15. Identity and downstream resource hunting

Privileged changes, credentials, service identities, lateral access and resource activity.


<a name="section-16"></a>

## 16. Product-native forensic investigation

Actual native audit, configuration, app/OS/appliance/database/SaaS evidence; no invented schema.


<a name="section-17"></a>

## 17. Detection engineering

Platform, scheduling, severity, entities, tuning, suppression, ingestion delay, deployment prerequisites.


<a name="section-18"></a>

## 18. SOC triage and investigation playbook

Alert correlation, decisions, ownership, severity and escalation.


<a name="section-19"></a>

## 19. Containment, remediation and recovery

Safe patching, evidence preservation, rotation and trust restoration, rollback, continuity.


<a name="section-20"></a>

## 20. Post-remediation threat hunting

Recurrence, persistence, old credentials, patch and drift monitoring.


<a name="section-21"></a>

## 21. Detection testing and validation

V0–V5 per hunt, actual parser/schema and test results or NOT EXECUTED, edge cases.


<a name="section-22"></a>

## 22. Incident closure criteria

Measurable exposure, evidence, service tests, remaining risk, acceptance and monitoring.


<a name="section-23"></a>

## 23. References and unresolved intelligence gaps

Direct URLs, publication/access dates, evidence confidence, gaps and change history.

