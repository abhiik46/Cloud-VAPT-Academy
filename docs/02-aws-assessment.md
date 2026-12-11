# AWS VAPT playbook
Prerequisites: dedicated account, approved regions, temporary read-only assessment role, logging and spend alert. Check the [AWS testing policy](https://aws.amazon.com/security/penetration-testing/).

## Service-by-service checks
| Surface | Inspect | Evidence and fix |
|---|---|---|
| Organizations | SCP coverage, separate accounts, delegated admins | Policy hierarchy; restrict high-risk operations |
| IAM | unused credentials, MFA, trust, resource grants, policy conditions | Access Analyzer findings and role ownership; least privilege |
| EC2 | public IP, SG/route, patching, metadata options | Instance/SG and route evidence; private access, IMDSv2, patch |
| S3 | block public access, bucket policies, ACL, encryption, logging | Access Analyzer and effective policies; restrict grants |
| RDS | public accessibility, SGs, encryption, backups | Config and owner; isolate and rotate secrets |
| Lambda | execution role, env secret handling, resource policies | Role and config; narrowly scope actions |
| KMS/Secrets | key policies, rotation, principal scope | Metadata only; restrict access and separate duties |
| EKS | endpoint access, IAM access entries, pod identity, audit logs | Cluster settings, roles and RBAC; isolate namespaces |
| Logging | trail coverage, delivery, integrity, retention | Trail status; central protected log store |

## Read-only inventory examples
Use AWS CLI with a dedicated lab profile; repeat approved regions and record UTC timestamps. These do not prove exploitation.
```bash
aws sts get-caller-identity --profile lab
aws ec2 describe-instances --region us-east-1 --profile lab
aws ec2 describe-security-groups --region us-east-1 --profile lab
aws s3api list-buckets --profile lab
aws iam get-account-summary --profile lab
aws cloudtrail describe-trails --profile lab
```
Redact account IDs and configuration details before sharing. Pagination and AccessDenied are coverage limitations, not proof of safety. Inspect effective access using IAM Access Analyzer, policy simulator (limitations apply), and manual policy review; do not assume an Allow overrides an explicit Deny.
## Practical scenario
An inventory flags a public IP and broad ingress on a web server. Verify routes and service purpose, distinguish intended 443 from unnecessary admin ports, check workload role and data access policies. Use a benign connection check only when in scope. Record source, destination, authentication requirements and actual response; propose private admin access, narrowed rules and least privilege. Retest and record expected denied access from the test source.

## Release-gate exercise: reachable target, failed health check

**Offline fixture.** An internet-facing ALB terminates HTTPS on port 443 and forwards to two private targets over HTTP on port 8080. Both targets use the approved security group, which allows port 8080 only from the ALB security group. The data tier accepts traffic only from the application tier. No AWS account or paid resources are needed.

| ID | Recorded evidence |
|---|---|
| E1 | User-facing HTTPS smoke test: 200. Target A, AZ-a: healthy. Target B, AZ-b: unhealthy with `Target.ResponseCodeMismatch` and HTTP 404. |
| E2 | Target-group check: HTTP 8080, path `/healthz`, matcher 200. Configuration analysis reports an ALB-to-B path on TCP 8080. |
| E3 | Synthetic application logs from B show `/healthz` returning 404 immediately after deployment. On B, `/readyz` returns 200; on A, `/healthz` still returns 200. |
| E4 | Change record: the new application build renamed the endpoint. Both versions may coexist during a rolling deployment. No security-group or route changes were recorded. |

**Make the call before opening the answer:** Approve or hold the rollout? What does each of the two 200s prove? Which team owns the smallest safe fix, and what evidence would let you resume?

<details>
<summary>Review the release decision</summary>

- **Hold the rollout.** The public HTTP response only establishes that one request succeeded. The 200 from B's new path shows that path works in the fixture; it does not make the currently configured check pass. E1 and E3 show that the check reached an HTTP responder and got the wrong status. E2 corroborates network configuration, not application readiness.
- **Restore a common health-check contract.** Have the application owner roll B back to the known-good build or restore a backward-compatible `/healthz` endpoint on B that reflects actual readiness. Don't change the matcher to accept 404, widen ingress, or switch the shared target-group path while A still needs the old one.
- **Retest before resuming.** Record timestamped per-target health after the configured recovery threshold, then verify an HTTPS user journey through the ALB. Confirm the target rules still allow only the ALB source on 8080 and the database accepts only the app tier. If B stays unhealthy or the user journey fails, leave the rollout paused and use the approved rollback. Keep actual runtime observations separate from modeled reachability.

</details>

**Primary references:** [Target health settings and reason codes](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/target-group-health-checks.html) · [ALB target security groups](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-update-security-groups.html) · [Reachability Analyzer scope](https://docs.aws.amazon.com/vpc/latest/reachability/what-is-reachability-analyzer.html)

## References
[AWS security documentation](https://docs.aws.amazon.com/security/) · [IAM Access Analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html) · [CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html)
