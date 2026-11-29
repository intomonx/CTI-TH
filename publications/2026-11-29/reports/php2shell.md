# PHP runtime (PHP2Shell) — CVE-2026-109618 / CVE-2026-109619

**Edition notes · 29 November 2026**

[Read the full published report](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/publications/2026-11-29/reports/php2shell.md) · [Current report](../../../reports/PHP2Shell_CVE-2026-109618_28%20NOV%202026.md) · [Edition catalog](../README.md)

## Source and query checks

| Cited identifier | Primary record | CISA KEV addition | CISA due date |
|---|---|---|---|
| CVE-2026-109618 | [Published](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/109xxx/CVE-2026-109618.json) | 2026-10-26 | 2026-10-29 |
| CVE-2026-109619 | [Published](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/109xxx/CVE-2026-109619.json) | 2026-10-26 | 2026-10-29 |

[CISA catalog 2026.11.27](https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json). Dates apply to the catalog entry. EPSS values use the observation dates in the published report.

All 24 report sections and the source revision were checked. The KQL block passed syntax parsing. Offline semantic analysis returned no diagnostics for 1 of 1 exports.

## Scenario coverage

| Scenario | Microsoft Sentinel | Defender XDR |
|---|---|---|
| S1 · Unauthorized product or downstream activity may be visible in local records; not an observed IOC | Visibility gap; native php2shell-H1 | Query php2shell-Q101 |
| S2 · Unauthorized product or downstream activity may be visible in local records; not an observed IOC | Visibility gap; native php2shell-H1 | Visibility gap; native php2shell-H1 |

[Platform assessment at publication](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/validation/php2shell/coverage-assessment.json)
