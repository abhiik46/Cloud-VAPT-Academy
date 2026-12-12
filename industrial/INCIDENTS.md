# Cloud incident encyclopedia

The disclosure describes the real case. Each exercise introduces invented records for an analyst to interpret independently.

## IR-01 — Microsoft Midnight Blizzard (2023–2024)

**Attribution** — Nation-state; Microsoft attribution.

Legacy test identity authentication weakness and excessive application access contributed to unauthorized corporate email access.

**Controls** — MFA coverage, test-to-production trust, app consent and mailbox auditing.

**Evidence limits** — Full scope cannot be inferred from initial disclosure.

**Synthetic exercise** — A test account's sign-in is followed by an application permission change and two mailbox reads. Which actor ID approved the grant, which app ID made the reads, and which mailbox audit window is complete? Write down the join that is still missing.

[Disclosure or investigation](https://www.microsoft.com/en-us/msrc/blog/2024/01/microsoft-actions-following-attack-by-nation-state-actor-midnight-blizzard/) · reviewed 2026-12-11.

## IR-02 — Storm-0558 (2023)

**Attribution** — Espionage; Microsoft attribution.

Consumer signing key and token validation failures affected Exchange Online.

**Controls** — Signing trust, token validation, provider audit availability, notification.

**Evidence limits** — How the key was acquired remains unresolved in the public investigation.

**Synthetic exercise** — A tenant has a mailbox audit record and a provider notification about token validation. Mark what each source establishes. Identify the signing-key questions only the provider can answer before briefing the incident commander.

[Disclosure or investigation](https://www.microsoft.com/en-us/msrc/blog/2023/09/results-of-major-technical-investigations-for-storm-0558-key-acquisition/) · reviewed 2026-12-11.

## IR-03 — UNC5537 Snowflake (2024)

**Attribution** — Financially motivated; Mandiant.

Compromised customer credentials contributed to customer data theft; no evidence of Snowflake enterprise breach in investigated cases.

**Controls** — MFA, identity lifecycle, access policy and query auditing.

**Evidence limits** — Do not assume every customer was affected.

**Synthetic exercise** — A warehouse account authenticated from a new network, then executed a scheduled export. Match the session to query history, export destination owner and job calendar. Decide whether the record supports account misuse, approved processing or an open investigation.

[Disclosure or investigation](https://cloud.google.com/blog/topics/threat-intelligence/unc5537-snowflake-data-theft-extortion) · reviewed 2026-12-11.

## IR-04 — CircleCI (2023)

**Attribution** — Actor attribution not asserted.

CircleCI reported an incident affecting customer secrets stored in the platform.

**Controls** — CI identity isolation, credential rotation, token scoping, audit review.

**Evidence limits** — Customer impact depends on specific credentials and logs.

**Synthetic exercise** — Two pipeline secrets were rotated after a CI provider disclosure. One downstream deploy still uses its old key ID. Reconcile issuer revocation, pipeline references and the first successful post-rotation deployment before marking recovery complete.

[Disclosure or investigation](https://circleci.com/blog/jan-4-2023-incident-report/) · reviewed 2026-12-11.

## IR-05 — Okta support system (2023)

**Attribution** — Actor attribution not asserted.

Unauthorized access to support case files created customer identity security risk.

**Controls** — Support data redaction, session management, access review, customer notification.

**Evidence limits** — Impact differs by customer and file contents.

**Synthetic exercise** — A support attachment might contain session material. Given the case ID, attachment access timestamps and session termination records, identify who can establish exposure and how to verify invalidation without opening the attachment.

[Disclosure or investigation](https://sec.okta.com/articles/2023/11/unauthorized-access-oktas-support-case-management-system-root-cause/) · reviewed 2026-12-11.

## IR-06 — GitHub OAuth integrators (2022)

**Attribution** — Actor attribution not asserted.

Stolen third-party OAuth tokens were used to access organization data.

**Controls** — App authorization, token lifecycle, least privilege, OAuth audit.

**Evidence limits** — Not proof of compromise of all integrations.

**Synthetic exercise** — A third-party integration has a revoked OAuth grant and three previously accessible private repositories. Reconcile the grant's scope with organization audit records to distinguish accessible repositories from repositories actually read.

[Disclosure or investigation](https://github.blog/news-insights/company-news/security-alert-stolen-oauth-user-tokens/) · reviewed 2026-12-11.

## IR-07 — Codecov (2021)

**Attribution** — Supply-chain compromise.

Unauthorized changes to uploader exposed CI environment information.

**Controls** — Artifact integrity, build isolation, scoped credentials and rotation.

**Evidence limits** — Each downstream environment needs its own impact assessment.

**Synthetic exercise** — A CI job ran during an uploader integrity incident. Its release log contains the uploader digest and names of three environment variables. Use digest and run time to determine investigation scope, then assign credential rotation by issuer without copying variable values.

[Disclosure or investigation](https://about.codecov.io/security-update/) · reviewed 2026-12-11.

## IR-08 — Capital One (2019)

**Attribution** — Criminal incident.

Capital One disclosed unauthorized personal information access involving a configuration vulnerability.

**Controls** — Layered workload authorization, application boundary, data protection and audit.

**Evidence limits** — Do not infer every AWS service or deployment shares the weakness.

**Synthetic exercise** — A mock incident register lists two readable datasets but delivery evidence for only one. Draft the confirmed-impact sentence, the outstanding evidence request and the owner responsible for revising the affected-record estimate.

[Disclosure or investigation](https://www.investor.capitalone.com/news-releases/news-release-details/capital-one-announces-data-security-incident) · reviewed 2026-12-11.

## IR-09 — UNC4899 cloud cases (2024–2025)

**Attribution** — North Korean state-aligned; GTIG high confidence for H2 2025 cases.

Google reported separate cloud compromises involving cloud credentials and identity risk.

**Controls** — Endpoint-to-cloud identity correlation, keyless workload access, session controls and telemetry.

**Evidence limits** — Separate cases; no universal attack chain.

**Synthetic exercise** — Two cloud sessions share a username string across different projects. Resolve immutable principal identifiers, token times and workload ownership before deciding whether endpoint and cloud alerts describe one event or two.

[Disclosure or investigation](https://cloud.google.com/security/report/resources/cloud-threat-horizons-report-h2-2025) · reviewed 2026-12-11.

## IR-10 — LLMjacking research (2026)

**Attribution** — Financially motivated clusters; GTIG.

Google reported abuse of compromised cloud/model resources for unauthorized consumption.

**Controls** — Model entitlement, usage baselines, billing ownership, identity and audit.

**Evidence limits** — Usage spikes are not proof of data theft or attribution.

**Synthetic exercise** — A model endpoint's invoice increased during a planned evaluation. Compare request counts, model, caller and approved job window. Report the unexplained usage separately from estimated cost and any evidence of data access.

[Disclosure or investigation](https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models) · reviewed 2026-12-11.

## IR-11 — BlackFile UNC6671 (2026)

**Attribution** — Extortion campaign; GTIG.

Google documented social-engineering-driven identity compromise affecting cloud environments.

**Controls** — Phishing-resistant auth, session controls, SaaS audit and incident response.

**Evidence limits** — A suspicious login alone does not establish actor attribution.

**Synthetic exercise** — A support ticket authorized an identity reset, followed by an unfamiliar SaaS session. Match ticket approval, verification procedure and session timestamps. State what supports a process failure and what evidence would be needed to connect the events.

[Disclosure or investigation](https://cloud.google.com/blog/topics/threat-intelligence/blackfile-vishing-extortion-operation) · reviewed 2026-12-11.

## IR-12 — ShinyHunters-branded SaaS theft (2026)

**Attribution** — Multiple financially motivated operations; GTIG.

Google described identity-focused compromises followed by SaaS data theft.

**Controls** — SSO application review, session governance, resource-level auditing and containment.

**Evidence limits** — Branding is not proof that all incidents share one operator.

**Synthetic exercise** — An extortion note names a SaaS tenant where audit exports show a large read by an approved integration. Check session identity, resource scope and scheduled job history. Record the data-access conclusion separately from the confidence of any attribution.

[Disclosure or investigation](https://cloud.google.com/blog/topics/threat-intelligence/expansion-shinyhunters-saas-data-theft) · reviewed 2026-12-11.
