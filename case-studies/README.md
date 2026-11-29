# Real cloud incidents: what failed and what to test
These are summaries of public investigations, not exploit recipes. Separate established facts from unknowns and distinguish nation-state activity from criminal incidents.

## APT29 / Midnight Blizzard — Microsoft, 2023–2024
Microsoft disclosed that a legacy test tenant account without MFA was compromised through password spraying. Its permissions contributed to unauthorized access to corporate email. This illustrates that non-production identity environments may have consequential trust relationships.
- Failed controls: legacy identity lifecycle, MFA coverage and application permissions.
- Assess: test tenant inventory, MFA exceptions, application access reviews and trust boundaries.
- Detect: unusual sign-ins, risky authentication, application consent changes and unusual mailbox activity.
- Retest: review a synthetic inactive test account and demonstrate enforcement of MFA and narrowly scoped application rights with an authorized test identity.
- Primary sources: [January disclosure](https://www.microsoft.com/en-us/msrc/blog/2024/01/microsoft-actions-following-attack-by-nation-state-actor-midnight-blizzard/), [responder guidance](https://www.microsoft.com/en-us/security/blog/2024/01/25/midnight-blizzard-guidance-for-responders-on-nation-state-attack/).

## Storm-0558 — Exchange Online, summer 2023
A China-associated espionage actor obtained access to Exchange Online mailboxes through abuse of a Microsoft signing key and authentication validation failures. The Cyber Safety Review Board documented multiple provider security failures. The precise circumstances of how the key was acquired were not established in the report.
- Assess: token issuer/audience validation in applications you own, signing key lifecycle, provider logging coverage and incident notification procedures.
- Detect: unexpected token claims and anomalous mailbox access, where telemetry is available.
- Exercise: manually classify fictional token claims as valid or invalid based on issuer, audience and expiry. Do not generate forged tokens.
- Source: [CISA Cyber Safety Review Board report](https://www.cisa.gov/sites/default/files/2024-04/CSRB_Review_of_the_Summer_2023_MEO_Intrusion_Final_508c.pdf).

## UNC5537 — Snowflake customers, 2024 (financially motivated)
Mandiant linked investigated customer compromises to previously exposed credentials and reported data theft and extortion. This is not evidence of a Snowflake platform vulnerability.
- Assess: MFA enforcement, stale identities, network access policy, access grants and credential lifecycle.
- Detect: unfamiliar authentication context, anomalous data access and unusual query volume.
- Exercise: inspect synthetic sign-in and query audit records; determine what evidence supports account misuse.
- Source: [Mandiant investigation](https://cloud.google.com/blog/topics/threat-intelligence/unc5537-snowflake-data-theft-extortion).

## Codecov — software supply chain, 2021
Codecov reported unauthorized changes to its Bash Uploader and potential exposure of CI environment information. Build systems can become a cloud identity risk when they have access to long-lived credentials.
- Assess: pinned dependencies, artifact provenance, runner permissions and secret scope.
- Detect: unexpected artifact digest changes and unusual runner network behavior.
- Exercise: compare two benign local text files and their SHA-256 digests; document provenance and rotation decisions.
- Sources: [security update](https://about.codecov.io/security-update/), [root cause analysis](https://about.codecov.io/apr-2021-post-mortem/).

## Capital One — 2019 (criminal incident, not APT)
Capital One disclosed unauthorized access to personal information. Use this case to study layered cloud control design rather than treating a single vulnerability as the entire root cause. The company described the incident as involving a configuration vulnerability.
- Assess: application request validation, workload identity scope, data access policies, encryption key access and logs.
- Detect: unexpected storage access and unusual workload identity activity.
- Exercise: draw a fictional app-to-storage trust boundary and identify independent controls that reduce potential impact.
- Source: [Capital One disclosure](https://www.investor.capitalone.com/news-releases/news-release-details/capital-one-announces-data-security-incident).

## ATT&CK mapping exercise
Use [MITRE ATT&CK Cloud](https://attack.mitre.org/matrices/enterprise/cloud/) to map observed behaviors to Valid Accounts (T1078), Cloud Accounts (T1078.004), Password Spraying (T1110.003), and Data from Cloud Storage (T1530) only when supported by evidence. Mapping is an analyst interpretation, not proof of attribution. Never infer that every technique was used in every incident.
