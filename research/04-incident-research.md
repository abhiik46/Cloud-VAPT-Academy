# Incident research: cloud trust failures
Source review: 2026-12-11. This chapter examines public evidence, control failures, telemetry and recovery decisions. No live compromise reproduction, credential collection or victim data is included. The older five-case index remains available at [case studies](../case-studies/README.md).

## Case 1 — Midnight Blizzard / Microsoft (2023–2024)
Primary evidence: Microsoft's January 19, 2024 disclosure and January 25 responder guidance. The investigation attributes the incident to a nation-state actor. Microsoft identified weak authentication on a legacy non-production identity and excessive application access spanning an environment boundary. Corporate email was accessed without authorization. The initial disclosure did not establish that every corporate asset was affected. The later March update should be read separately rather than retroactively attributed to the original disclosure.

### Control analysis
| Trust boundary | Evidence to request in your own tenant | Preventive control | Detective control |
|---|---|---|---|
| Test vs production identity | Tenant inventory and access relationships | Retire stale identities, separate environments | Monitor dormant identity activity |
| Authentication | Sign-in policy evaluation, MFA exceptions | Appropriate phishing-resistant authentication | Review anomalous sign-in patterns |
| Application authorization | Enterprise app grants, owners, resource API | Least-privilege grant and controlled consent | Alert on unexpected high-impact grant changes |
| Sensitive resource | Mailbox audit coverage and access metadata | Narrow resource authorization | Baseline unusual application access |

The defensive insight is that human-account security does not exhaust application identity risk. Changing a human password alone may not remediate unrelated application grants. Investigate both and coordinate containment across the affected identity and resource planes. Relevant ATT&CK concepts include cloud valid accounts and permission changes; map only where the underlying behavior is established.

### Synthetic analyst exercise

Use [Lab 03](../labs/03-incident-investigation.md) for the full timeline, service principal mapping and six correlation tests.
Audit fixture:
- a legacy identity has no enforced MFA;
- an approved app has a newly recorded permission assignment;
- mailbox access volume exceeds its historical baseline;
- the change-management reference is missing.

What is proven? A control weakness, recorded change and unusual volume (in the invented data). What is not proven? Credential compromise, malicious grant, data theft or actor attribution. Request identity sign-in records, app grant initiator and approval, application access logs and resource owners. Define a detection hypothesis that correlates sensitive app-grant changes with unusual subsequent resource use, with exceptions for approved deployments. Test against synthetic positive/negative records and review false positives with IAM and SOC.

Sources: [19 January disclosure](https://www.microsoft.com/en-us/msrc/blog/2024/01/microsoft-actions-following-attack-by-nation-state-actor-midnight-blizzard), [25 January responder guidance](https://www.microsoft.com/en-us/security/blog/2024/01/25/midnight-blizzard-guidance-for-responders-on-nation-state-attack/), [March update](https://www.microsoft.com/en-us/msrc/blog/2024/03/update-on-microsoft-actions-following-attack-by-nation-state-actor-midnight-blizzard), [Microsoft application security monitoring](https://learn.microsoft.com/en-us/entra/architecture/security-operations-applications).

## Case 2 — UNC5537 / Snowflake customers (2024)
Mandiant's June 2024 investigation describes financially motivated access using previously compromised customer credentials, leading to data theft and extortion. It does not establish a flaw in the Snowflake platform as the initial cause. The reported exposure patterns make long-lived identities, authentication policy and credential lifecycle relevant to SaaS as well as IaaS.

### Review questions
1. Which human and nonhuman identities are permitted to access sensitive warehouses?
2. Which authentication mechanisms are enforced, and which accounts are exempt?
3. Are network restrictions appropriate to the service and approved access paths?
4. Are historical login and query audit records retained long enough for an investigation?
5. Can owners identify legitimate high-volume exports and distinguish them from unexplained deviations?

A new source network plus atypical read volume can be a detection candidate. Neither alone proves malicious activity. Use identity, role, session, object category, query volume and approved change context. Investigate and preserve evidence under the incident response process; coordinate affected credential revocation and recovery.

Source: [Mandiant UNC5537 investigation](https://cloud.google.com/blog/topics/threat-intelligence/unc5537-snowflake-data-theft-extortion).

## Case 3 — LLMjacking research (2026)
Google Threat Intelligence's November 2026 research describes financially motivated abuse of cloud and model resources, including cases involving exposed credentials and misuse of model services. The report discusses UNC6993 among multiple investigations; do not equate these financially motivated clusters with state-sponsored APT activity.

### Why traditional CSPM alone is insufficient
A model service can be correctly encrypted yet have inappropriate entitlement. A usage spike can be expensive without proving theft of training data. Build an inventory that links model endpoints, serving identities, allowed callers, data sources, billing owner, usage telemetry and network policy. Review credential exposure, unexpected authorization changes and anomalous model consumption. Enforce scoped access and quotas where appropriate; verify service-specific cost controls, since billing alerts are not necessarily spending caps.

### Industrial exercise
Given fictional usage records (baseline 100 requests/day; observation 1,200), a recent role change, and no evidence of data retrieval, write a triage ticket. Separate service consumption, financial impact and confidentiality impact. Request owner confirmation, identity audit, usage records and policy history. Design an alert that includes known workload growth and planned batch jobs as possible explanations.

Source: [Google Threat Intelligence — The Rise of LLMJacking](https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models).

## Research matrix
| Case | Main control domain | Evidence confidence | Do not infer |
|---|---|---|---|
| Midnight Blizzard | Human + application identity | Victim disclosure and responder guidance | Every tenant or mailbox affected |
| UNC5537 | SaaS account security | Incident response investigation | Platform zero-day |
| LLMjacking | AI workload identity and usage | Multi-case threat research | Every usage spike is compromise |

For every new incident, store source publication date separately from incident date, identify attribution confidence, document known and unknown facts, and construct defensive exercises with invented records. Do not promote unverified social-media claims to established facts.
