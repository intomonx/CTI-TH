# Hex.pm registry security incident — CVE-2026-129514

**Edition notes · 29 November 2026**

[Read the full published report](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/publications/2026-11-29/reports/hex-pm-security-incident-nov-2026.md) · [Current report](../../../drafts/reports/Hex_pm_CVE-2026-129514_28%20NOV%202026.md) · [Edition catalog](../README.md)

## Source and query checks

| Cited identifier | Primary record | CISA KEV addition | CISA due date |
|---|---|---|---|
| CVE-2026-129514 | [Published](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/129xxx/CVE-2026-129514.json) | Absent from snapshot | — |

[CISA catalog 2026.11.27](https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json). Dates apply to the catalog entry. EPSS values use the observation dates in the published report.

All 24 report sections and the source revision were checked. This revision contains no KQL exports.

## Scenario coverage

| Scenario | Microsoft Sentinel | Defender XDR |
|---|---|---|
| S01 · Self-hosted registry integrity | Visibility gap; native H02 | Visibility gap; native H02 |
| S02 · Package provenance and build integrity | Visibility gap; native H02 | Visibility gap; native H02 |
| S03 · Registry account and publishing activity | Visibility gap; native H02 | Visibility gap; native H02 |
| S04 · Phishing and downstream identity review | Visibility gap; native H02 | Visibility gap; native H02 |

[Platform assessment at publication](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/validation/hex-pm-security-incident-nov-2026/coverage-assessment.json)
