# Enterprise cloud VAPT: engagement lifecycle
## 1. Scope and rules of engagement
Document legal authorization, cloud account/project IDs, regions, SaaS tenants, services, testers, approved identities, data rules, test windows, excluded operations, provider restrictions, rate limits, emergency contact and stop conditions. Default to read-only, non-destructive testing. No customer/third-party testing without permission. Agree separately on any live validation.
## 2. Discovery and coverage
Obtain cloud organization inventory and reconcile CMDB/CNAPP and billing/resource inventories. Separate resource plane, identity plane, workloads, CI/CD, SaaS and data. Record account/region coverage, denied calls and unsupported resource types. Capture timestamps and scanner versions. Avoid double-counting findings across tools.
## 3. Vulnerability assessment
Use CSPM for settings, CIEM for permissions, CWPP for workloads, KSPM for clusters, DSPM for sensitive data exposure, and SCA/IaC scans for build-time risks. Use vendor scanners for supported authenticated host assessment. Review agent coverage, reachability, stale inventory and scan limitations.
## 4. Validation and threat modeling
Establish preconditions: network path, service access, identity permission, data sensitivity, business owner and compensating controls. Validate with synthetic objects or scoped test identities, not live secrets or real customer records. Prefer read-only evidence and policy analysis. Use least-impact proof; distinguish observed from inferred findings. Attack graphs are hypotheses until each relevant edge is validated.
## 5. Prioritization
CVSS for software severity, EPSS/KEV for applicable CVEs, business impact and exposure for cloud risks. Never assign EPSS to a misconfiguration. Consider privilege, internet accessibility, data criticality, actual reachability, mitigating controls, and confidence. Example: public endpoint with strong authentication is not equivalent to anonymous sensitive data access. Use organization-approved severity and SLAs.
## 6. Deliverables and retest
Executive summary, coverage matrix, architecture diagram, findings, redacted evidence, mapping to CIS/CSA/MITRE, owner, proposed fix, SLA, and residual risk. Preserve evidence in an access-controlled store. Re-run same scoped check after change; confirm application function and audit visibility. Record closed, partial, open, or risk accepted. Risk acceptance requires accountable owner, rationale and expiry.
## 7. Operational metrics
Track asset coverage, scan freshness, verified critical findings, overdue items, median time to remediation, recurrence and exceptions. Define numerator/denominator. A reduction in scanned assets is not improved security.
### How a missing observation changes the report

In the [payment release exercise](../labs/04-capstone.md), one asset falls out of the export and one remaining control has a null value. A team measuring only visible alerts reports half as many issues. The [inventory reconciliation](../labs/01-offline-assessment.md) gives the reviewer three useful measures.

| Measure | Computation | Decision supported |
|---|---|---|
| Asset coverage | 3 matched IDs / 4 expected | Which service owner must reconcile a missing asset? |
| Check coverage | 11 usable results / 16 expected | Which control decisions need fresh evidence? |
| Retest candidates | 2 newly clear observations / 6 original flags | Which changes should enter functional verification? |

An issue can disappear from a dashboard while the underlying observation remains unresolved. Preserve the last reliable state, the reason the current check failed and an owner for restoring evidence. Track new issues separately from the earlier cohort.

## 8. Assessment vs red team
VAPT identifies and validates scoped risks; red-team exercises test detection and response against a defined objective under additional authorization. This academy uses offline simulations and non-destructive validation instead of reproducing live compromises.
References: [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final), [CSA CCM](https://cloudsecurityalliance.org/research/cloud-controls-matrix), [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks), [MITRE ATT&CK Cloud](https://attack.mitre.org/matrices/enterprise/cloud/), [FIRST EPSS](https://www.first.org/epss/), [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog).
