# Barracuda ESG and appliances — CVE-2026-116606 / CVE-2026-111560

**Edition notes · 29 November 2026**

[Read the full published report](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/publications/2026-11-29/reports/barracuda-nov-2026.md) · [Current report](../../../reports/Barracuda_CVE-2026-116606_28%20NOV%202026.md) · [Edition catalog](../README.md)

## Source and query checks

| Cited identifier | Primary record | CISA KEV addition | CISA due date |
|---|---|---|---|
| CVE-2026-116606 | [Published](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/116xxx/CVE-2026-116606.json) | 2026-11-10 | 2026-11-13 |
| CVE-2026-111560 | [Published](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/111xxx/CVE-2026-111560.json) | 2026-11-10 | 2026-11-13 |
| CVE-2023-2868 | [Published](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2023/2xxx/CVE-2023-2868.json) | 2023-05-26 | 2023-06-16 |
| CVE-2023-7102 | [Published](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2023/7xxx/CVE-2023-7102.json) | Absent from snapshot | — |

[CISA catalog 2026.11.27](https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json). Dates apply to the catalog entry. EPSS values use the observation dates in the published report.

All 24 report sections and the source revision were checked. This revision contains no KQL exports.

## Scenario coverage

| Scenario | Microsoft Sentinel | Defender XDR |
|---|---|---|
| S1 · Unapproved ESG configuration import/restore | Visibility gap; native barracuda-nov-2026-H1 | Visibility gap; native barracuda-nov-2026-H1 |
| S2 · Unexplained timezone configuration change on ESG | Visibility gap; native barracuda-nov-2026-H1 | Visibility gap; native barracuda-nov-2026-H1 |
| S3 · Unapproved administrative timezone change on other listed appliances | Visibility gap; native barracuda-nov-2026-H1 | Visibility gap; native barracuda-nov-2026-H1 |
| S4 · Hypothesized downstream mail relay, rule or account changes | Visibility gap; native barracuda-nov-2026-H1 | Visibility gap; native barracuda-nov-2026-H1 |

[Platform assessment at publication](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/validation/barracuda-nov-2026/coverage-assessment.json)
