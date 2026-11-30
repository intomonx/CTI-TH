# 1Password backend and source-control security incident — November 2026

1Password reported that an intruder copied some customer account metadata after gaining access to backend services. The operator said vault contents and their protecting keys were unaffected.

## Investigate

Review unexpected invitation, provisioning or recovery messages with the account owner. Correlate a suspicious message with sign-in and account-audit events before declaring account compromise.

## Respond

Use trusted 1Password channels to verify account requests. The operator did not require a blanket vault reset. Handle evidence of an individual account takeover through the usual identity-response process.

**Hunting queries**  [Q01](../detections/Microsoft-Sentinel/1password-backend-incident-nov-2026/Q01.kql) (Sentinel)

**Sources**  [1password.com](https://1password.com/blog/update-on-nov-2026-security-incident)
