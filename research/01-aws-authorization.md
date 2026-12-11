# AWS authorization: from a finding to an access decision

Source review: 2026-12-11. This chapter covers IAM authorization, not service-specific authentication, network reachability or arbitrary cross-account access. Examples are synthetic and deliberately restricted to ordinary read operations. It is not an exploitation guide.

## 1. Start with the request, not the role name

A finding that says "role has S3 access" is not enough to decide whether a request can succeed. Freeze the exact request tuple:

| Field | Example (fictional) | Why |
|---|---|---|
| Principal | assumed-role/InvoiceReader/lab-session | The active session is not the IAM role ARN |
| Action | s3:GetObject | ListBucket and GetObject are different actions |
| Resource | arn:aws:s3:::academy-fixture/reports/demo.txt | Object ARN is not the bucket ARN |
| Context | region, source network, principal tags, session | Conditions can depend on request context |
| Account | caller 111111111111, owner 111111111111 | Same-account and cross-account logic differ |
| Additional layers | endpoint policy, KMS key authorization | IAM permission alone may not complete the operation |

The identifiers here are placeholders. Do not use them to target a real resource.

### Policy layers
An identity policy attaches grants/denials to a user, group or role. A resource policy addresses principals against the protected resource. A role trust policy governs which principals can obtain a role session; that trust decision is distinct from what the session may do. A permissions boundary caps identity-policy grants; a session policy can further limit a session. Organizational SCPs constrain identities in member accounts; RCPs constrain supported resources. Neither is a grant. Explicit denies override allows. Endpoint policies may introduce a further service access restriction. [S1, S2, S3]

```mermaid
flowchart TD
  A[Request: principal, action, resource, context] --> B[Applicable policies and service restrictions]
  B --> C{Explicit deny?}
  C -->|Yes| D[Denied]
  C -->|No| E{Grant and applicable boundaries?}
  E -->|No| F[Implicit deny]
  E -->|Yes| G[Authorization permits request]
  G --> H[Check remaining service and network prerequisites]
```

This diagram is a teaching abstraction. Real AWS evaluation differs with principal type, resource policy, account context and service.

## 2. The case most introductory guides get wrong

Do not turn the familiar intersection diagram into a universal formula. AWS documents different same-account behavior when a resource-based grant names an IAM role ARN versus a role-session ARN. A direct grant to an active session can bypass certain *implicit* limitations in identity, boundary and session policies; explicit denials remain effective. A grant to the role ARN is subject to boundary and session limits. Cross-account evaluation has its own conditions. [S4]

| Synthetic scenario | Expected decision in stated scope |
|---|---|
| Role identity grants GetObject; boundary permits it; no deny | Allowed at IAM layer |
| Role identity grants GetObject; boundary does not; no resource grant | Implicitly denied |
| Bucket grants GetObject directly to same-account role session; boundary silently omits it; no other restrictions | Allowed by documented direct-session semantics |
| Same direct-session grant with applicable explicit deny | Denied |
| Bucket grants role ARN and boundary omits GetObject | Denied |

For each, distinguish explicit deny from absence of allow. Do not generalize direct-session behavior to every resource policy, KMS key policy, cross-account situation or service. AWS documents further exceptions and special cases; validate with authoritative documentation.

## 3. Read-only collection plan

Use only your approved sandbox profile. Record the timestamp, credential identity, selected region, errors, pagination and assessment scope. Do not download credentials, object contents or KMS material. The following commands collect configuration metadata; permissions vary.

```bash
aws sts get-caller-identity --profile academy
aws iam get-role --role-name InvoiceReader --profile academy
aws iam list-attached-role-policies --role-name InvoiceReader --profile academy
aws iam list-role-policies --role-name InvoiceReader --profile academy
aws s3api get-public-access-block --bucket ACADEMY_OWNED_BUCKET --profile academy
aws s3api get-bucket-policy-status --bucket ACADEMY_OWNED_BUCKET --profile academy
```

Replace placeholders only with explicitly scoped lab resources. Collect the applicable policy versions, resource grants and organizational restrictions through approved access. A missing policy may return an error; distinguish nonexistence from AccessDenied. Do not escalate permissions to silence errors.

IAM Access Analyzer can identify external-access concerns and validate policy configurations. A finding is not proof of an actual data transfer. The policy simulator is useful for supported policy types but cannot replicate every live context. [S5, S6]

## 4. Network and data are separate

A security group with public ingress is not the same as an Internet-reachable service. Correlate address, routing, gateway/load balancer, security groups, ACLs, listener, service authentication and data authorization. VPC Reachability Analyzer models supported network configuration; it does not transmit packets or observe runtime application behavior. [S7]

For S3, review bucket and access-point configuration, effective public-access controls, resource policies and relevant encryption/key restrictions. Confirm the business purpose of every externally granted principal. A public application front end may be intentional, while data storage remains private.

## 5. Audit coverage: the absence-of-evidence trap

CloudTrail event history contains management events, not object data events. Collect the appropriate data-event selectors when the approved assessment calls for object-level audit coverage; confirm retention and delivery. If historical data events were not collected, you cannot retroactively conclude there was no object access. [S8, S9]

AWS documentation currently announces additional S3 event types from **21 December 2026** for trails already collecting S3 data events; that date is in the future relative to this chapter's review. Do not expect those event types before rollout. [S8]

## 6. Worked assessment worksheet

Observation: CSPM reports a public bucket policy status; a separate identity finding reports an excessive grant.
Evidence required: effective policy JSON, public access configuration, relevant identity and boundaries, exact resource ARN, applicable endpoint/key policy, classification metadata, audit selectors.
Decision: report verified configuration separately from unverified anonymous or unauthorized data access. Avoid a blanket critical severity unless business impact and access conditions support it.
Remediation: owner reviews intended access, narrows principals/resources, applies appropriate public-access guardrails, and preserves valid application access.
Retest: repeat metadata and policy evaluation; use a preapproved benign fixture where necessary, confirm intended read remains permitted and unintended read denied, collect timestamps and logs. Never test with customer records.

## References
- S1 [AWS policy evaluation logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html)
- S2 [AWS request context](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-reqcontext.html)
- S3 [AWS policy types](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html)
- S4 [AWS allow/deny enforcement and principal distinctions](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html)
- S5 [IAM Access Analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html)
- S6 [IAM policy simulator](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_testing-policies.html)
- S7 [Reachability Analyzer model](https://docs.aws.amazon.com/vpc/latest/reachability/how-reachability-analyzer-works.html)
- S8 [CloudTrail event categories](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-events.html)
- S9 [CloudTrail event history limitations](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html)
