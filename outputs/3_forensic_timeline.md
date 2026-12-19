# Forensic Incident Timeline — `web-01`

**Sources Correlated:**
- `inputs/3_system_logs/Linux_2k.log` (authentic Loghub baseline)
- `inputs/3_system_logs/Apache_2k.log` (authentic Loghub baseline)
- `inputs/3_system_logs/synthetic_auth_incident.log` (controlled synthetic incident)

## Investigator Narrative
At `02:12:03Z`, `198.51.100.24` initiated repeated SSH password failures targeting `admin`, `root`, and `ubuntu`, culminating in a 14-event spike at `02:13:02Z`. Just 17 seconds later, the same IP hit `/api/discount`, triggering `SyntaxError in eval`, `ZeroDivisionError`, and a `502` worker restart before firewall rate-limiting engaged at `02:14:02Z`.

Separately, `198.51.100.89` scanned `/.env` and `/wp-login.php` at `02:12:44Z–02:12:45Z`. Because both IPs belong to the `198.51.100.0/24` documentation subnet, coordination is flagged as a **hypothesis (62% confidence)** rather than proven fact.

## Missing Evidence to Collect
- Full request body logs for `/api/discount` (to confirm whether `eval` received malicious payloads)
- Application process crash dump around `02:13:24Z`
- Upstream NAT / ISP mapping confirming whether `.24` and `.89` share an operator

