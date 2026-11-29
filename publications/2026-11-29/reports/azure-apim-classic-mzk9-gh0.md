# Azure API Management Classic

**Edition notes · 29 November 2026**

[Read the full published report](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/publications/2026-11-29/reports/azure-apim-classic-mzk9-gh0.md) · [Current report](../../../reports/Azure_APIM_Classic_MZK9-GH0_25%20NOV%202026.md) · [Edition catalog](../README.md)

## Source and query checks

NSM documented targeting of credentials held in Azure API Management and recommended credential rotation. [Primary source](https://nsm.no/fagomrader/digital-sikkerhet/digital-hendelseshandtering/varsler-fra-nsm/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management)

All 24 report sections and the source revision were checked. All 11 KQL blocks passed syntax parsing. Offline semantic analysis returned no diagnostics for 5 of 11 exports.

- [Q002](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q002.kql) bound successfully on a second offline check using a declared schema for this dependency: APIMClassicAssets watchlist exposing the configured SearchKey. Confirm the actual workspace or service configuration before use. [Platform reference](https://learn.microsoft.com/en-us/azure/sentinel/watchlists-queries)
- [Q005](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q005.kql) bound successfully on a second offline check using a declared schema for this dependency: APIMClassicAssets watchlist exposing the configured SearchKey. Confirm the actual workspace or service configuration before use. [Platform reference](https://learn.microsoft.com/en-us/azure/sentinel/watchlists-queries)
- [Q006](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q006.kql) bound successfully on a second offline check using a declared schema for this dependency: APIMClassicAssets watchlist exposing the configured SearchKey. Confirm the actual workspace or service configuration before use. [Platform reference](https://learn.microsoft.com/en-us/azure/sentinel/watchlists-queries)
- [Q007](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q007.kql) bound successfully on a second offline check using a declared schema for this dependency: APIMClassicAssets watchlist exposing the configured SearchKey. Confirm the actual workspace or service configuration before use. [Platform reference](https://learn.microsoft.com/en-us/azure/sentinel/watchlists-queries)
- [Q010](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q010.kql) bound successfully on a second offline check using a declared schema for this dependency: APIMClassicAssets watchlist exposing the configured SearchKey. Confirm the actual workspace or service configuration before use. [Platform reference](https://learn.microsoft.com/en-us/azure/sentinel/watchlists-queries)
- [Q001](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/detections/Unclassified/azure-apim-classic-mzk9-gh0/Q001.kql) bound successfully on a second offline check using a declared schema for this dependency: Azure Resource Graph Resources table with the resource fields used in the export. Confirm the actual workspace or service configuration before use. [Platform reference](https://learn.microsoft.com/en-us/azure/governance/resource-graph/concepts/query-language)

## Scenario coverage

| Scenario | Microsoft Sentinel | Defender XDR |
|---|---|---|
| AZURE-APIM-CLASSIC-MZK9-GH0-S01 · Unexpected management-plane activity | Query Q002, Q003, Q004, Q005, Q006 | Query Q001 |
| AZURE-APIM-CLASSIC-MZK9-GH0-S02 · Potential exposed secret access or change | Query Q007, Q008 | Visibility gap; see native evidence |
| AZURE-APIM-CLASSIC-MZK9-GH0-S03 · Potential use of downstream service identity or key | Query Q009, Q010, Q011 | Visibility gap; see native evidence |

[Platform assessment at publication](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/validation/azure-apim-classic-mzk9-gh0/coverage-assessment.json)
