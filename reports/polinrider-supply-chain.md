# PolinRider — Global Software Supply-Chain Attack

SafeDep identified the PolinRider Python loader in 375 repositories on 24 November. A later update described a TypeScript variant. A poisoned checkout establishes exposure. Execution requires separate evidence.

## Investigate

Use trusted Git objects to identify affected revisions, then determine which jobs or developers ran them. Correlate process and network events with the credentials available to those specific runners.

## Respond

Quarantine affected checkouts and runners. Rebuild from trusted revisions and revoke exposed credentials from a clean device. Verify downstream artifacts and unauthorized grants before resuming releases.

<details>
<summary>Hunting queries (17)</summary>

- [Developer runtime inventory](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q001.kql) (Defender XDR)
- [Python to Node.js process lineage](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q002.kql) (Defender XDR)
- [Reported C2 and shared blockchain-service correlation](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q003.kql) (Defender XDR)
- [Loader hashes and suspicious source changes](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q004.kql) (Defender XDR)
- [Force-push and repository audit](../detections/Unclassified/polinrider-supply-chain/Q005.kql) (Unclassified)
- [Q006](../detections/Unclassified/polinrider-supply-chain/Q006.kql) (Unclassified)
- [Rare developer-runtime destinations](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q007.kql) (Defender XDR)
- [Novel Entra user sign-in sources](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q008.kql) (Sentinel)
- [Rare service principal sources and credentials](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q009.kql) (Sentinel)
- [Potential credential-access command lines](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q010.kql) (Defender XDR)
- [Identity persistence and privilege changes](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q011.kql) (Sentinel)
- [Remote logons from developer context](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q012.kql) (Defender XDR)
- [Cloud administrative actions](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q013.kql) (Sentinel)
- [Key Vault access and changes](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q014.kql) (Sentinel)
- [Blob downloads and potential exfiltration](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q015.kql) (Sentinel)
- [Post-remediation recurrence](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q016.kql) (Defender XDR)
- [Historical campaign IP matching at the network boundary](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q017.kql) (Sentinel)

</details>

[Indicator values and handling notes](../indicators/polinrider-supply-chain.json)

**Sources**  [safedep.io](https://safedep.io/blog/polinrider-python-loader-ethereum-calldata)
