# Google Cloud VAPT playbook
GCP grants can inherit from organization and folder to project. Service accounts are both principals and resources; distinguish permissions granted to a service account from permissions to manage it. Review current provider rules and written scope before any testing.
| Surface | Review | Fix |
|---|---|---|
| Resource hierarchy | organization policy, folders, projects and owners | policy guardrails and distinct environments |
| IAM | broad basic roles, inherited bindings, conditional grants | granular roles, time-limited access |
| Service accounts | long-lived keys, excessive roles, impersonation grants | keyless federation, narrow grants |
| Compute Engine | external IP, firewall targets, metadata configuration | private access, patch and narrow identities |
| Cloud Storage | public principals, uniform access, retention | public access prevention, minimum grants |
| Cloud Run | ingress, unauthenticated access, service identity | private ingress where needed, auth and narrow roles |
| GKE | control plane access, workload identity, RBAC, network policy | least privilege and hardened clusters |
| Cloud KMS | key access, rotation, separation | restrictive IAM and lifecycle controls |
| Audit/SCC | log coverage, sinks, retention and findings | protected sinks and remediation workflow |

## Read-only inventory examples
```bash
gcloud config list
gcloud projects describe LAB_PROJECT_ID
gcloud projects get-iam-policy LAB_PROJECT_ID
gcloud compute instances list --project=LAB_PROJECT_ID
gcloud compute firewall-rules list --project=LAB_PROJECT_ID
gcloud storage buckets list --project=LAB_PROJECT_ID
```
Inspect organization/folder policy where authorized; project-level output alone does not capture all effective access. Confirm Cloud Audit Logs categories and data access logging.
## Scenario
A service account has a broad basic role and a user-managed key. Verify role scope and key metadata without downloading private keys. Identify legitimate workloads, migration to workload identity federation and a narrowly scoped custom/predefined role. Test application functionality and review residual permissions.
## A private bucket still serves a signed download

A fictional analyst observes enforced public access prevention, a denied anonymous read and a successful signed download of the same object. All three observations can coexist. Public access prevention governs grants to public principals. A signed URL delegates a scoped operation using the signer's authority.

Identify the signing service account, approved object scope, expiry and distribution channel from redacted metadata. Keep the URL itself out of the evidence file. Check whether the application still needs the sharing feature. A retest should compare the plain anonymous request, the authorized time-limited download and a request after expiry, using disposable records. Verify the outcome against the application's approved sharing policy. [Cloud Storage access prevention](https://docs.cloud.google.com/storage/docs/public-access-prevention) · [Audit coverage case G2](../research/06-object-read-evidence.md)

## Reading
[Google IAM](https://cloud.google.com/iam/docs) · [Cloud Audit Logs](https://cloud.google.com/logging/docs/audit) · [Security Command Center](https://cloud.google.com/security-command-center/docs)
