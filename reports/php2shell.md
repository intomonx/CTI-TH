# PHP runtime (PHP2Shell) — CVE-2026-109618 / CVE-2026-109619

The PHP2Shell report covers two PHP runtime vulnerabilities in web-serving deployments. Different virtual hosts and worker pools may use different PHP builds.

## Investigate

Inventory the running PHP binary for each serving pool. Compare anomalous worker exits, new executable files and web-service child processes with deployment records.

## Respond

The fixed branch releases were PHP 8.5.12, 8.4.27, 8.3.36 and 8.2.35. Deploy a supported update or verified distribution backport, restart workers and check the running version on every web node.

**Hunting queries**  [Vulnerable device inventory](../detections/Microsoft-Defender-XDR/php2shell/Q101.kql) (Defender XDR)

**Sources**  [Project security advisory](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w) · [CVE-2026-109618](https://www.cve.org/CVERecord?id=CVE-2026-109618) · [CVE-2026-109619](https://www.cve.org/CVERecord?id=CVE-2026-109619)
