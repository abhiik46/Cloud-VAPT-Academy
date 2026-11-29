# Capstone — Fictional fintech cloud assessment
Scenario: A fintech operates an AWS public web tier, Azure identity and payment services, GCP analytics and a Kubernetes CI/CD platform. You have authorization for read-only review of synthetic data only. No production access.
## Work packages
1. Create scope and exclusions: asset identifiers, owner, data classes, access levels and test limits.
2. Use the inventory fixture and Kubernetes manifest. Identify misconfigurations and evidence gaps; run offline analyzer and optional static scanning.
3. Produce architecture diagram with trust boundaries, admin paths and audit sinks. For each risk relationship, label observed vs assumed.
4. Use incident exercise to identify logging and monitoring gaps. Propose detection criteria and escalation ownership.
5. Write at least five findings with severity and confidence justified independently. Include one intentionally accepted or low-risk condition (e.g., authenticated public API) and explain why.
6. Define fixes with owners, dependencies and rollback. Simulate corrected fixtures and rerun analysis; label results synthetic.
## Scoring rubric (100 points)
| Category | Points |
|---|---:|
| Scope and safety | 15 |
| Inventory and coverage | 15 |
| Technical accuracy and evidence | 25 |
| Business impact and prioritization | 15 |
| Actionable remediation and retest | 15 |
| Detection and communication | 15 |
Pass: 75+ and no fabricated evidence or unauthorized testing.
## Portfolio deliverables
Executive summary, risk register, architecture diagram, finding reports, coverage matrix, detection specification, retest appendix. Use synthetic data only in a public portfolio.
