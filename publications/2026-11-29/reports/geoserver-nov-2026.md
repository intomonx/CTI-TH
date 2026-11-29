# GeoServer — CVE-2026-129243 / CVE-2026-120705 / CVE-2026-129244 / CVE-2026-129245 / CVE-2026-129242

**Edition notes · 29 November 2026**

[Read the full published report](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/publications/2026-11-29/reports/geoserver-nov-2026.md) · [Current report](../../../reports/GeoServer_CVE-2026-129243_28%20NOV%202026.md) · [Edition catalog](../README.md)

## Source and query checks

| Cited identifier | Primary record | CISA KEV addition | CISA due date |
|---|---|---|---|
| CVE-2026-129243 | [GeoServer advisory](https://geoserver.org/vulnerability/2026/11/23/cve-update.html) | 2026-11-27 | 2026-11-30 |
| CVE-2026-120705 | [GeoServer advisory](https://geoserver.org/vulnerability/2026/11/23/cve-update.html) | 2026-11-27 | 2026-11-30 |
| CVE-2026-129244 | [GeoServer advisory](https://geoserver.org/vulnerability/2026/11/23/cve-update.html) | Absent from snapshot | — |
| CVE-2026-129245 | [GeoServer advisory](https://geoserver.org/vulnerability/2026/11/23/cve-update.html) | Absent from snapshot | — |
| CVE-2026-129242 | [GeoServer advisory](https://geoserver.org/vulnerability/2026/11/23/cve-update.html) | Absent from snapshot | — |

[CISA catalog 2026.11.27](https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json). Dates apply to the catalog entry. EPSS values use the observation dates in the published report.

All 24 report sections and the source revision were checked. The KQL block passed syntax parsing. Offline semantic analysis returned no diagnostics for 1 of 1 exports.

## Scenario coverage

| Scenario | Microsoft Sentinel | Defender XDR |
|---|---|---|
| S1 · Unauthorized product or downstream activity may be visible in local records; not an observed IOC | Visibility gap; native geoserver-nov-2026-H1 | Query geoserver-nov-2026-Q101 |
| S2 · Unauthorized product or downstream activity may be visible in local records; not an observed IOC | Visibility gap; native geoserver-nov-2026-H1 | Visibility gap; native geoserver-nov-2026-H1 |

[Platform assessment at publication](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/validation/geoserver-nov-2026/coverage-assessment.json)
