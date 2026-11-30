# GeoServer — CVE-2026-129243 / CVE-2026-120705 / CVE-2026-129244 / CVE-2026-129245 / CVE-2026-129242

GeoServer disclosed five related issues affecting service authorization, data exposure and administrative trust. Their applicability varies with enabled services and configuration.

## Investigate

Compare workspace and layer-access rules with approved snapshots. Match unusual service activity to changes in GIS configuration and underlying data stores.

## Respond

The project identifies 3.0.2, 2.28.6 and 2.27.7 as corrected releases on their respective branches. Deploy the appropriate supported update and retest layer permissions with the GIS owner.

**Hunting queries**  [Vulnerable device inventory](../detections/Microsoft-Defender-XDR/geoserver-nov-2026/Q101.kql) (Defender XDR)

**Sources**  [geoserver.org](https://geoserver.org/vulnerability/2026/11/23/cve-update.html) · [CVE-2026-129243](https://www.cve.org/CVERecord?id=CVE-2026-129243) · [CVE-2026-120705](https://www.cve.org/CVERecord?id=CVE-2026-120705) · [CVE-2026-129244](https://www.cve.org/CVERecord?id=CVE-2026-129244) · [CVE-2026-129245](https://www.cve.org/CVERecord?id=CVE-2026-129245) · [CVE-2026-129242](https://www.cve.org/CVERecord?id=CVE-2026-129242)
