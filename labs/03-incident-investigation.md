# Lab 03 — APT-inspired identity incident investigation
All events below are invented, not records from a real victim. No credentials or cloud access required. Time: 60–90 minutes.
| UTC | Actor | Event | Result/context |
|---|---|---|---|
| 09:00 | test-user | Sign-in | Failed, unfamiliar device |
| 09:02 | test-user | Sign-in | Failed, unfamiliar device |
| 09:09 | test-user | Sign-in | Success, MFA not required |
| 09:15 | app-demo | Application consent changed | New broad grant, ticket absent |
| 09:23 | app-demo | Mailbox access | Count above 30-day baseline |
| 09:25 | admin-demo | Role review | Authorized scheduled review |
| 09:40 | secops | Alert created | Investigation opened |

## Tasks
1. Build timeline; label each event observed, inferred, or unknown. Is a credential attack proven? What additional evidence would establish that?
2. Identify which events are suspicious and which may have a legitimate explanation. Correlate identity, application audit and resource access logs.
3. Define a detection: correlate unexpected application permission changes with subsequent sensitive resource access; include historical baselines, allowlisted approved changes and human review.
4. Write containment steps for an incident commander: preserve evidence, verify business impact, review/revoke affected sessions and inappropriate grants through approved incident processes, rotate affected credentials where warranted, validate recovery.
5. Map relevant behaviors to MITRE ATT&CK and state confidence. Do not infer attribution from these events alone.
6. Compare with Midnight Blizzard case study. What preventive controls would have reduced risk?
## Expected output
One-page incident timeline, three evidence requests, a detection specification (data source, fields, logic, tuning and test), and a preventive control matrix. Missing MFA and broad access deserve attention; the table does not prove password spraying or malicious consent by itself.
