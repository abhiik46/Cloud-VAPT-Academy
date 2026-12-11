# Cloud incident encyclopedia

12 documented cases/campaigns. Incident period is distinct from publication/review date. This is a defensive research library, not an attribution engine or attack reproduction guide. For each case, document observed facts separately from gaps, evaluate control ownership and build a fictional analyst exercise.

## IR-01 — Microsoft Midnight Blizzard (2023–2024)
**Attribution:** Nation-state; Microsoft attribution.

**Documented:** Legacy test identity authentication weakness and excessive application access contributed to unauthorized corporate email access.

**Control analysis:** MFA coverage, test-to-production trust, app consent and mailbox auditing.

**Unknowns/limits:** Full scope cannot be inferred from initial disclosure.

**Analyst exercise:** Use invented evidence to define a timeline, distinguish facts from hypotheses, identify missing logs, assign preventive/detective control owners and specify a benign retest.

[Original disclosure or investigation](https://www.microsoft.com/en-us/msrc/blog/2024/01/microsoft-actions-following-attack-by-nation-state-actor-midnight-blizzard/) · reviewed 2026-12-11.

## IR-02 — Storm-0558 (2023)
**Attribution:** Espionage; Microsoft attribution.

**Documented:** Consumer signing key and token validation failures affected Exchange Online.

**Control analysis:** Signing trust, token validation, provider audit availability, notification.

**Unknowns/limits:** How the key was acquired remains unresolved in the public investigation.

**Analyst exercise:** Use invented evidence to define a timeline, distinguish facts from hypotheses, identify missing logs, assign preventive/detective control owners and specify a benign retest.

[Original disclosure or investigation](https://www.microsoft.com/en-us/msrc/blog/2023/09/results-of-major-technical-investigations-for-storm-0558-key-acquisition/) · reviewed 2026-12-11.

## IR-03 — UNC5537 Snowflake (2024)
**Attribution:** Financially motivated; Mandiant.

**Documented:** Compromised customer credentials contributed to customer data theft; no evidence of Snowflake enterprise breach in investigated cases.

**Control analysis:** MFA, identity lifecycle, access policy and query auditing.

**Unknowns/limits:** Do not assume every customer was affected.

**Analyst exercise:** Use invented evidence to define a timeline, distinguish facts from hypotheses, identify missing logs, assign preventive/detective control owners and specify a benign retest.

[Original disclosure or investigation](https://cloud.google.com/blog/topics/threat-intelligence/unc5537-snowflake-data-theft-extortion) · reviewed 2026-12-11.

## IR-04 — CircleCI (2023)
**Attribution:** Actor attribution not asserted.

**Documented:** CircleCI reported an incident affecting customer secrets stored in the platform.

**Control analysis:** CI identity isolation, credential rotation, token scoping, audit review.

**Unknowns/limits:** Customer impact depends on specific credentials and logs.

**Analyst exercise:** Use invented evidence to define a timeline, distinguish facts from hypotheses, identify missing logs, assign preventive/detective control owners and specify a benign retest.

[Original disclosure or investigation](https://circleci.com/blog/jan-4-2023-incident-report/) · reviewed 2026-12-11.

## IR-05 — Okta support system (2023)
**Attribution:** Actor attribution not asserted.

**Documented:** Unauthorized access to support case files created customer identity security risk.

**Control analysis:** Support data redaction, session management, access review, customer notification.

**Unknowns/limits:** Impact differs by customer and file contents.

**Analyst exercise:** Use invented evidence to define a timeline, distinguish facts from hypotheses, identify missing logs, assign preventive/detective control owners and specify a benign retest.

[Original disclosure or investigation](https://sec.okta.com/articles/2023/11/unauthorized-access-oktas-support-case-management-system-root-cause/) · reviewed 2026-12-11.

## IR-06 — GitHub OAuth integrators (2022)
**Attribution:** Actor attribution not asserted.

**Documented:** Stolen third-party OAuth tokens were used to access organization data.

**Control analysis:** App authorization, token lifecycle, least privilege, OAuth audit.

**Unknowns/limits:** Not proof of compromise of all integrations.

**Analyst exercise:** Use invented evidence to define a timeline, distinguish facts from hypotheses, identify missing logs, assign preventive/detective control owners and specify a benign retest.

[Original disclosure or investigation](https://github.blog/news-insights/company-news/security-alert-stolen-oauth-user-tokens/) · reviewed 2026-12-11.

## IR-07 — Codecov (2021)
**Attribution:** Supply-chain compromise.

**Documented:** Unauthorized changes to uploader exposed CI environment information.

**Control analysis:** Artifact integrity, build isolation, scoped credentials and rotation.

**Unknowns/limits:** Each downstream environment needs its own impact assessment.

**Analyst exercise:** Use invented evidence to define a timeline, distinguish facts from hypotheses, identify missing logs, assign preventive/detective control owners and specify a benign retest.

[Original disclosure or investigation](https://about.codecov.io/security-update/) · reviewed 2026-12-11.

## IR-08 — Capital One (2019)
**Attribution:** Criminal incident.

**Documented:** Capital One disclosed unauthorized personal information access involving a configuration vulnerability.

**Control analysis:** Layered workload authorization, application boundary, data protection and audit.

**Unknowns/limits:** Do not infer every AWS service or deployment shares the weakness.

**Analyst exercise:** Use invented evidence to define a timeline, distinguish facts from hypotheses, identify missing logs, assign preventive/detective control owners and specify a benign retest.

[Original disclosure or investigation](https://www.investor.capitalone.com/news-releases/news-release-details/capital-one-announces-data-security-incident) · reviewed 2026-12-11.

## IR-09 — UNC4899 cloud cases (2024–2025)
**Attribution:** North Korean state-aligned; GTIG high confidence for H2 2025 cases.

**Documented:** Google reported separate cloud compromises involving cloud credentials and identity risk.

**Control analysis:** Endpoint-to-cloud identity correlation, keyless workload access, session controls and telemetry.

**Unknowns/limits:** Separate cases; no universal attack chain.

**Analyst exercise:** Use invented evidence to define a timeline, distinguish facts from hypotheses, identify missing logs, assign preventive/detective control owners and specify a benign retest.

[Original disclosure or investigation](https://cloud.google.com/security/report/resources/cloud-threat-horizons-report-h2-2025) · reviewed 2026-12-11.

## IR-10 — LLMjacking research (2026)
**Attribution:** Financially motivated clusters; GTIG.

**Documented:** Google reported abuse of compromised cloud/model resources for unauthorized consumption.

**Control analysis:** Model entitlement, usage baselines, billing ownership, identity and audit.

**Unknowns/limits:** Usage spikes are not proof of data theft or attribution.

**Analyst exercise:** Use invented evidence to define a timeline, distinguish facts from hypotheses, identify missing logs, assign preventive/detective control owners and specify a benign retest.

[Original disclosure or investigation](https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models) · reviewed 2026-12-11.

## IR-11 — BlackFile UNC6671 (2026)
**Attribution:** Extortion campaign; GTIG.

**Documented:** Google documented social-engineering-driven identity compromise affecting cloud environments.

**Control analysis:** Phishing-resistant auth, session controls, SaaS audit and incident response.

**Unknowns/limits:** A suspicious login alone does not establish actor attribution.

**Analyst exercise:** Use invented evidence to define a timeline, distinguish facts from hypotheses, identify missing logs, assign preventive/detective control owners and specify a benign retest.

[Original disclosure or investigation](https://cloud.google.com/blog/topics/threat-intelligence/blackfile-vishing-extortion-operation) · reviewed 2026-12-11.

## IR-12 — ShinyHunters-branded SaaS theft (2026)
**Attribution:** Multiple financially motivated operations; GTIG.

**Documented:** Google described identity-focused compromises followed by SaaS data theft.

**Control analysis:** SSO application review, session governance, resource-level auditing and containment.

**Unknowns/limits:** Branding is not proof that all incidents share one operator.

**Analyst exercise:** Use invented evidence to define a timeline, distinguish facts from hypotheses, identify missing logs, assign preventive/detective control owners and specify a benign retest.

[Original disclosure or investigation](https://cloud.google.com/blog/topics/threat-intelligence/expansion-shinyhunters-saas-data-theft) · reviewed 2026-12-11.
