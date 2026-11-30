# Hex.pm registry security incident — CVE-2026-129514

Hex reported unauthorized execution on its registry servers on 23 November. The operator found no unexpected package modifications. Gaps in read logging left some confidentiality questions open.

## Investigate

For a dependent build, compare package identity and checksums with trusted release records. For registry accounts, review publishing activity and sessions separately from package integrity.

## Respond

Follow the operator's password, two-factor and client-update guidance. Use the official package service and verify the registry-signing transition before relying on a mirror.

**Sources**  [hex.pm](https://hex.pm/blog/security-incident-on-hexpm) · [CVE-2026-129514](https://www.cve.org/CVERecord?id=CVE-2026-129514)
