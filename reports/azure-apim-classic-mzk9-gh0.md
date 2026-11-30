# Azure API Management Classic

Norway's NSM reported that access tokens, secrets and named values in Azure API Management Classic were targeted. Patching the management service does not invalidate credentials already obtained.

## Investigate

Identify affected Classic instances, including retired gateways. Compare management activity with vault access and downstream use of each exposed identity. Retain the issuer, consumer and last-use time for each credential.

## Respond

Rotate exposed credentials at their issuers, update dependent services, verify traffic uses the replacement, and revoke the old credential. Coordinate earlier revocation if records show active misuse.

<details>
<summary>Hunting queries (11)</summary>

- [Inventory and coverage](../detections/Unclassified/azure-apim-classic-mzk9-gh0/Q001.kql) (Unclassified)
- [Q002](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q002.kql) (Sentinel)
- [Q003](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q003.kql) (Sentinel)
- [Q004](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q004.kql) (Sentinel)
- [Administrative bursts](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q005.kql) (Sentinel)
- [Novel callers and sources](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q006.kql) (Sentinel)
- [Secret access and changes](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q007.kql) (Sentinel)
- [Q008](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q008.kql) (Sentinel)
- [Q009](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q009.kql) (Sentinel)
- [Q010](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q010.kql) (Sentinel)
- [Q011](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q011.kql) (Sentinel)

</details>

**Sources**  [nsm.no](https://nsm.no/fagomrader/digital-sikkerhet/digital-hendelseshandtering/varsler-fra-nsm/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management)
