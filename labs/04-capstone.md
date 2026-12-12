# Capstone — Friday’s payment release

At 16:00 the fintech’s release chair wants two decisions. Can the new web workload ship before payment close? Can the security lead certify a 50% fall in the open backlog? Send one page to the chair and a technical appendix to the service owners. This assessment covers only the supplied fictional evidence. Keep all work offline.

## Decision file

| Record | Business context | Evidence to attach |
|---|---|---|
| F1 | Payments must complete its close job at 18:00 UTC. The previous workload revision remains available | [Monday inventory](fixtures/inventory.json) and [Friday inventory](fixtures/retest.json) |
| F2 | The web release requires a ready replacement Pod and a successful benign application check before traffic can move | [Kubernetes evidence K1–K4](02-iac-review.md) |
| F3 | Identity operations opened a separate investigation. Nobody has established a link between the mailbox events and the payment service | [Directory and mailbox evidence I1–I6](03-incident-investigation.md) |
| F4 | Management requires a record of the reporting job’s storage reads. The training team offers three provider scenarios | Choose one [object-read scenario](../research/06-object-read-evidence.md) and export the corresponding decision worksheet |

The inventories describe four assets. There is no mapping between a specific inventory row and the Deployment in F2. Treat the release and the inventory review as separate workstreams. Keep the storage scenario as a separate control test unless you have an explicit identifier linking it to a finding.

## Work packages

1. Complete the [engagement plan](../templates/engagement.md). Identify the evidence owner, excluded systems and stop conditions. Draw the trust boundaries, management access and audit destinations. Label each connection as documented or assumed.
2. Use [Lab 01](01-offline-assessment.md) to reconcile every original flag and any new issue. Include both the asset denominator and the check denominator. State the exact number of changes you can submit for a functional retest.
3. Write at least five distinct [finding records](../templates/finding.md). Link each to a specific field, log or missing observation. Separate business impact from confidence. Include one low-risk observation or a proposed time-limited exception and identify who could approve it.
4. Decide whether to move traffic. Identify the blocking evidence, the owner who can supply it and the rollback condition. Describe a change that could satisfy admission yet still break the application.
5. Deliver the identity timeline, detection specification and six replay decisions. State what would justify escalating the mailbox activity to the payments incident team.
6. Reconcile your storage worksheet with the [worked case file](../research/05-assessment-casefile.md). Distinguish historical uncertainty from prospective logging coverage. List the observations needed to close each ticket, including evidence of business function.

<details>
<summary>Chair’s reference decision</summary>

Hold the new web rollout. The owner has a Deployment write and a failed Pod creation event. Ask for the approved replacement revision, admitted Pod, readiness and application result. Confirm the previous revision’s health before relying on it for close.

Decline the 50% remediation claim. Friday covers three assets and 11 of 16 checks. Two original flags qualify for retest, two persist and two are unresolved. A new GCP audit flag needs a separate owner. The release chair should see the evidence gap and the new issue on separate lines.

Keep the mailbox investigation open with identity operations. A consent target and an app ID can be correlated here, but a shared human session and an impact on payment processing remain unproven. Link investigations only when the underlying identifiers and evidence support that decision.

</details>

## Score your submission

Award five points per item that a second reviewer can reproduce in the appendix. Pass at 75 out of 100 or higher. Fabricated evidence or activity outside the approved scope invalidates the submission.

| Category | Five-point items | Maximum |
|---|---|---:|
| Scope and safety | Authorization boundary, exclusions, data handling | 15 |
| Inventory and coverage | Matched assets, usable checks, complete ticket ledger | 15 |
| Technical accuracy | Five distinct evidence-backed findings | 25 |
| Business decision | Release decision, backlog decision, justified exception or low-risk item | 15 |
| Remediation and retest | Accountable owners, acceptance evidence, rollback condition | 15 |
| Detection and communication | Correlation limits, test outcomes, one-page decision summary | 15 |

The portfolio should contain the one-page summary, architecture diagram, coverage matrix, risk register, finding reports, detection specification and retest appendix. Use only synthetic records.
