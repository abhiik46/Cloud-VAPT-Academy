# Lab 03 — Did a new grant lead to mailbox access?

At 09:40 UTC an analyst escalates two failed sign-ins, a successful sign-in and a spike in mailbox activity. The incident commander asks whether the same person authorized the application and accessed the mailbox. Use 60–90 minutes to prepare a decision, a detection test and a handover.

All records are fictional. Names and identifiers are short aliases. The tables combine selected fields from several sources into a teaching format. No tenant access is required.

## First export

| UTC | Actor label | Observation |
|---|---|---|
| 09:00 | test-user | Failed sign-in from an unfamiliar device |
| 09:02 | test-user | Second failed sign-in |
| 09:09 | test-user | Successful sign-in. The summary says MFA was not required |
| 09:15 | app-demo | Broad application consent reported. No ticket appears in the export |
| 09:23 | app-demo | Mailbox activity above the 30-day baseline |
| 09:25 | admin-demo | Scheduled role review with a change record |
| 09:40 | secops | Alert opened |

Before reading the next table, write down three joins you need to make. A display name could identify the target app, an initiating app or an unrelated object with the same name. Decide what the two sign-in failures establish about the population of accounts involved.

## Second export

| ID | Source | Redacted observation |
|---|---|---|
| I1 | Sign-in details | Tenant T1, user U17, session S1 at 09:09. No token identifier accompanies the summary |
| I2 | Directory audit | T1, successful `Consent to application`, 09:15, initiating user U42, target service principal SP9 |
| I3 | Service principal inventory at 09:15 | In T1, SP9 maps to application ID A7 and display name `app-demo`. SP8 maps to A8 and shares that display name |
| I4 | Exchange mailbox audit | T1, 09:23, `MailItemsAccessed`, bind, mailbox MB2, client application ID A7. The export omits user session and token IDs |
| I5 | Exchange mailbox audit | T1, 09:24, bind, mailbox MB2, client application ID A8 |
| I6 | Change register | The 09:25 role review covers a separate group. The application owner has yet to answer |

1. Rebuild the timeline. Label each claim observed, inferred or unknown. Which record, if any, ties the 09:09 session to I4?
2. Identify the actor, target service principal, application ID and resource separately. Request the actual grant, effective access at 09:23 and approval scope. Explain how you would handle a missing client app ID.
3. State the measurement behind the spike. Exchange can aggregate several bind operations in one audit record within a two-minute interval. Counting rows, distinct message IDs and mailboxes answers three different questions. Keep message content out of the investigation worksheet.
4. Compare the evidence with the [Midnight Blizzard case study](../research/04-incident-research.md). Propose a preventive control and a confidence-rated behavior mapping. The case study supplies context only.

## Test a correlation rule

For this exercise, flag a successful consent followed within **15 minutes** by mailbox access matching the tenant and the mapped application ID. Use event time and the interval `[consent, consent + 15 minutes)`. The window is a fictional tuning choice. Carry the source event IDs to the alert. Record approvals as context and route missing mapping data for separate review.

| Replay input | Expected analyst outcome |
|---|---|
| I2 + I3 + I4 | One candidate correlation, eight minutes apart |
| I2 + I3 + I5 | Different app ID, despite identical display names |
| Copy of I4 in tenant T2 | No match to the T1 consent |
| Copy of I4 at 09:30:00 | Outside this window |
| Copy of I4 with client ID omitted | Unresolved attribution. Log the missing field |
| Repeat delivery of I4 with the same source record ID | One result after deduplication |

<details>
<summary>Compare your handover with the incident lead’s decision</summary>

U42 initiated the consent. U17 appears in the earlier sign-in. A7 is common to the consent target and the 09:23 mailbox activity through the time-matched SP9 mapping. The records leave open whether the new grant enabled that request, whether a previously authorized permission applied and which user session was involved. The two sign-in failures concern one account. Neither malicious consent nor password spraying is established.

Preserve the sign-in details and authentication steps, grant history, mailbox audit identifiers and collection coverage. Ask the identity owner to verify U42’s approval and the relevant permission type, principal and resource. Ask the messaging owner to review the mailbox-access population using the same aggregation method as the baseline. If unauthorized activity is confirmed, coordinate scoped session and grant containment with the incident commander. Preserve service dependencies and define how to verify legitimate access after recovery.

</details>

Submit the timeline, three evidence requests, detection fields and test outcomes, and the preventive control decision. Distinguish the service principal’s tenant-local object ID from the application ID. Availability of client and session fields varies by event and export.

[Directory audit fields](https://learn.microsoft.com/en-us/graph/api/resources/directoryaudit?view=graph-rest-1.0) · [Entra audit activities](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/reference-audit-activities) · [Service principal IDs](https://learn.microsoft.com/en-us/graph/api/resources/serviceprincipal?view=graph-rest-1.0) · [Microsoft 365 audit schema](https://learn.microsoft.com/en-us/office/office-365-management-api/office-365-management-activity-api-schema) · [Mailbox access aggregation](https://learn.microsoft.com/en-us/purview/audit-log-investigate-accounts)
