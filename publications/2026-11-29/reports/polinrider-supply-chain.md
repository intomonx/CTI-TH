# PolinRider — Global Software Supply-Chain Attack

**Edition notes · 29 November 2026**

[Read the full published report](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/publications/2026-11-29/reports/polinrider-supply-chain.md) · [Current report](../../../reports/PolinRider_Supply-Chain_27%20NOV%202026.md) · [Edition catalog](../README.md)

## Source and query checks

SafeDep recorded the Python loader in 375 repositories on 24 November and described a separate TypeScript finding in its 28 November update. [Primary source](https://safedep.io/blog/polinrider-python-loader-ethereum-calldata)

All 24 report sections and the source revision were checked. All 17 KQL blocks passed syntax parsing. Offline semantic analysis returned no diagnostics for 16 of 17 exports.

- [Q005](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/detections/Unclassified/polinrider-supply-chain/Q005.kql) bound successfully on a second offline check using a declared schema for this dependency: GitHub Enterprise Audit Log connector table with TimeGenerated and ingested audit fields. Confirm the actual workspace or service configuration before use. [Platform reference](https://github.com/Azure/Azure-Sentinel/blob/master/Solutions/GitHub/Data%20Connectors/GitHubAuditLogs_AzStorage/ConnectorDefinition.json)

## Scenario coverage

| Scenario | Microsoft Sentinel | Defender XDR |
|---|---|---|
| POLINRIDER-SUPPLY-CHAIN-S01 · Potential poisoned repository or runtime exposure | Visibility gap; see native evidence | Query Q001, Q005, Q006 |
| POLINRIDER-SUPPLY-CHAIN-S02 · Campaign network, loader or runtime behavior | Query Q017 | Query Q002, Q003, Q004, Q007 |
| POLINRIDER-SUPPLY-CHAIN-S03 · Potential credential or privilege misuse | Query Q008, Q009, Q011 | Query Q010, Q012 |
| POLINRIDER-SUPPLY-CHAIN-S04 · Potential downstream cloud access or recurrence | Query Q013, Q014, Q015 | Query Q016 |

[Platform assessment at publication](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/validation/polinrider-supply-chain/coverage-assessment.json)
