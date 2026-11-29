# 1Password backend and source-control security incident — November 2026

**Edition notes · 29 November 2026**

[Read the full published report](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/publications/2026-11-29/reports/1password-backend-incident-nov-2026.md) · [Current report](../../../drafts/reports/1Password_Backend_Security_Incident_28%20NOV%202026.md) · [Edition catalog](../README.md)

## Source and query checks

1Password reported that an attacker copied some customer account metadata. The operator reported that customers’ vault contents and the keys protecting them remained secure. [Primary source](https://1password.com/blog/update-on-nov-2026-security-incident)

All 24 report sections and the source revision were checked. The KQL block passed syntax parsing. Offline semantic analysis returned no diagnostics for 1 of 1 exports.

## Scenario coverage

| Scenario | Microsoft Sentinel | Defender XDR |
|---|---|---|
| S01 · Unexpected recovery or invitation requests | Visibility gap; native H03 | Visibility gap; native H03 |
| S02 · Account and privileged access changes | Visibility gap; native H03 | Visibility gap; native H03 |
| S03 · Source-control and release provenance review | Visibility gap; native H03 | Visibility gap; native H03 |
| S04 · Sentinel event coverage for investigation | Query Q01 | Visibility gap; native H03 |

[Platform assessment at publication](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/validation/1password-backend-incident-nov-2026/coverage-assessment.json)
