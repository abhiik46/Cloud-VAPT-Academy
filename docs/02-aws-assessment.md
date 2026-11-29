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
## References
[AWS security documentation](https://docs.aws.amazon.com/security/) · [IAM Access Analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html) · [CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html)
