# Completed assessment case file — payment platform

Fictional enterprise scenario. All evidence below is authored for training. No scanner, cloud platform or customer's systems were used.

## Engagement boundary
Sponsor: fictional payments security manager. In scope: test account 111111111111 and synthetic resource descriptions E01–E08. Out of scope: real accounts, customer records, credential retrieval, destructive validation. Test method: offline configuration and telemetry interpretation. Time reference: 2026-12-11 UTC (illustrative only).

## Evidence pack

| ID | Record | Interpretation |
|---|---|---|
| E01 | Internet-facing load balancer, TLS listener 443 | Intended entry point; exposure alone is not a finding |
| E02 | Private workload subnet; inbound application port restricted to load-balancer security group | Direct public workload access not established |
| E03 | Workload role policy contains broad object-read grant | Policy configuration observation; effective authorization unresolved |
| E04 | Applicable permissions boundary allows read only for synthetic reports prefix | Limits the identity-policy grant in the stated model |
| E05 | Bucket policy grants no direct session access; account/bucket public block enabled | No public object access established by fixture |
| E06 | Separate sensitive dataset classified restricted; KMS policy not available | Missing additional authorization evidence |
| E07 | CloudTrail management event collection enabled; relevant S3 data events not selected | Object-level historical access cannot be concluded |
| E08 | Asset inventory shows package finding, deployed image digest unavailable | Software issue needs deployed-artifact verification |

## Finding PAY-001 · Excessively broad identity-policy definition
Severity: Medium (training judgment); confidence: high in configuration, low in material impact. E03 confirms broad grant text, E04 and E05 indicate narrower effective scope in this simplified context. No unauthorized object read proven. E06 means the complete sensitive-resource authorization chain cannot be evaluated. Avoid calling this a critical data breach.

Risk: future boundary removal, identity reuse or policy drift may expose unintended resources. Current apparent control is a compensating boundary, not justification for unrestricted grant design.
Owner: platform IAM. Proposed fix: narrow role policy to required approved resource/action; keep boundary guardrails. Dependency: determine legitimate reports prefixes and periodic workload requirements.
Retest: compare policy diff, evaluate exact read request in supported simulation, confirm approved synthetic object read remains possible and disallowed synthetic resource remains denied through approved test identity; verify business functionality. Record any unsupported context.

## Finding PAY-002 · Object-level telemetry gap
Severity: High (training judgment for restricted-data environment); confidence: high in fixture. E07 indicates no relevant object data collection. Management events alone cannot reconstruct historical object reads. No evidence of theft is claimed.

Owner: cloud logging team. Fix: review applicable requirements, cost and storage retention; select appropriate data events and central protected delivery. Verify events using authorized benign operations and confirm search/retention/alerting. This does not recover missing historical data.

## Observation PAY-003 · Unresolved workload vulnerability
Status: needs evidence, no verified severity assignment. E08 does not prove the affected component is deployed. Request image digest, scan timestamp, package/version, runtime deployment mapping, advisory applicability and fix availability. Retest after rebuild and rollout. Public LB exposure should not be copied onto the private workload without network evidence.

## Closure review

| Ticket | Closure evidence | If the change fails |
|---|---|---|
| PAY-001 · [CV-002](../industrial/ENCYCLOPEDIA.md) | The scoped role permits the approved reports job, the out-of-scope read is denied in the model and the owner signs the change | Restore the last approved role policy under change control and preserve the boundary. Reopen the ticket. |
| PAY-002 · CV-007 | A benign object read inside the protected prefix reaches the required destination with the expected principal, key and time | Preserve working collectors, compare selector revisions and report the start of the gap. Repeat the [object-read investigation](06-object-read-evidence.md). |
| PAY-003 · CV-036 | The runtime owner supplies the deployed digest, the scanner links its package finding to that artifact and a second observation verifies rollout | If the old artifact still runs, keep the deployment task open. If the digest remains unknown, report a verification gap. |

## Executive summary
One identity-design issue, one logging gap and one unresolved vulnerability observation. No direct customer data exposure or confirmed exploitation shown by this case. Prioritize logging coverage and privilege design; do not report an invented breach. Risk status is specific to the supplied fictional evidence.

## Acceptance checklist
- Scope and evidence IDs in each finding.
- Severity reasoning separates verified and hypothetical impact.
- Named owner, dependency, rollback and retest.
- Explicit missing evidence; no fabricated scanner results.
- Report reviewed by an independent practitioner before any real client use.

References: [AWS authorization](01-aws-authorization.md), [CNAPP validation](03-cnapp-investigation.md), [existing finding template](../templates/finding.md).
