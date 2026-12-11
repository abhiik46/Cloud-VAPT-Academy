# Research handbook
Version 0.3 | Source review: 2026-12-11 | Independent educational project

The original roadmap is a syllabus, not a technical reference. This handbook supplies the missing reasoning and evidence. Read each chapter with the underlying documentation, reproduce the offline exercises, and record where the simplified model differs from actual provider behavior.

| Chapter | Research question | Practical output |
|---|---|---|
| [01 — AWS authorization](01-aws-authorization.md) | Why can a request be allowed even when a familiar policy appears not to grant it? | Decision worksheet and read-only evidence pack |
| [02 — Entra and GCP identity](02-entra-gcp-identity.md) | Which identity, permission plane and boundary actually govern a request? | Cross-cloud identity review and telemetry plan |
| [03 — CNAPP investigation](03-cnapp-investigation.md) | How do you distinguish connector, policy, evidence and runtime failures? | Triage report and acceptance test |
| [04 — Cloud incident research](04-incident-research.md) | Which claims are documented and which controls would have changed the outcome? | Detection design and control assessment |
| [05 — Evidence case file](05-assessment-casefile.md) | How does a consultant turn contradictory observations into an actionable finding? | Completed example with retest criteria |
| [Interactive decision lab](../docs/decision-lab.html) | Can you reason through evidence rather than guess severity? | Offline case decisions with explanations |

## Research rules
- Every provider-specific claim must link to an authoritative reference. Record scope and dates rather than treating a web crawl as a software release date.
- Illustrative evidence is explicitly fictional. Do not claim live assessment or reproduced exploitation.
- Code, logs and policy records must not contain real client data or credentials.
- Distinguish preventive controls, detective controls, and evidence collection.
- Do not confuse vendor feature naming with product-specific entitlement or coverage. Confirm licensed tenant versions.
- Assessments are authorized and read-only by default; any live validation requires explicit scope.
