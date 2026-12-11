# Entra and GCP identity: assess the correct permission plane

Reviewed 2026-12-11 against the provider references below. The purpose is authorization review, not token acquisition or abuse.

## 1. Microsoft Entra: three independent questions

An app registration describes an application; a service principal is its tenant-local identity. A managed identity is a workload identity managed by Azure. In a multi-tenant app, the tenant-local service principal and its grants matter. [E1]

| Plane | What you review | Example |
|---|---|---|
| Directory administration | Entra role assignments, eligible/active status, scope | Application Administrator role |
| API access | Delegated grants vs application role assignments, resource API, consent | Microsoft Graph application permission |
| Azure resources | Azure RBAC role, assignment scope, inheritance and relevant restrictions | Storage Blob Data Reader |

A principal can have subscription management rights without the specific data-plane grant it needs. Conversely, an application with no subscription role may still have sensitive Microsoft Graph permissions. Review API-specific authorization and any relevant alternate access mechanisms rather than treating Azure RBAC as the full picture.

Delegated API access has user context; application permission is app-only and does not require a signed-in user for each request. A service principal may have certificates, secrets or federated credentials; inventory ownership, expiry and credential types without exporting secret values. Prefer managed or federated workload identities where supported.

### Conditional Access is not a generic fix for app-only access
Microsoft documents workload-identity policies scoped to supported service principals. Assignment is direct to the workload identity; do not assume a human-user policy or a group containing a service principal applies to its token request. Confirm license, eligible identity types and coverage. [E2, E3]

### Evidence collection
From a tenant-approved read identity, inventory applications and enterprise applications, role assignments and OAuth grants, workload sign-ins, and audit operations. The following Azure CLI commands use the current authorized context; output is sensitive metadata and must stay in the lab.

```bash
az account show
az role assignment list --all --output json
az ad sp list --display-name AcademyDemo --output json
```

The last command requires directory access and the name filter is not a globally unique identifier. Resolve the object ID, app ID, tenant ID, resource API and grant IDs before comparing records. Do not add a Graph permission just to make inventory complete.

### Investigation exercise (synthetic)
- App A: no Azure RBAC, app-only read permission to a sensitive API.
- App B: Reader at a subscription, no Graph grant.
- App C: a workload identity with a federated credential and narrow data-reader role.
Question: which identities can read specific data? There is insufficient information to answer solely from these labels. For A, check the API permission and resource scope; for B, verify service-specific data authorization; for C, review trust claims and exact role scope. Review source/target identity, tenant, grant event, timestamp and approved change ticket.

Microsoft's application monitoring guide documents audit operations for app role assignment, delegated permission grants, and assignments of directory/resource roles. Treat new powerful grants as candidates for investigation, not automatic proof of compromise. [E4]

## 2. Google Cloud: inheritance, denial and eligibility

A resource belongs to a hierarchy (organization, folder, project and service resources). Grants can be inherited. Service accounts have both a principal aspect (what they may access) and a resource aspect (who can administer them or use them). These are different IAM questions.

### Evaluate the applicable IAM policies
- Allow policies describe grants and conditions.
- Deny policies restrict supported permissions even when an allow exists.
- Principal access boundary (PAB) policies can constrain resource eligibility for covered principals and supported permissions. Eligibility is not a grant. Multiple relevant policies and service support matter. [G1, G2, G3]

| Fictional request | Expected in simplified model |
|---|---|
| Inherited read allow, no deny, eligible resource | Allowed |
| Inherited read allow, applicable deny | Denied |
| Read allow, relevant PAB does not make target eligible, covered permission | Denied |
| Eligible resource, no read grant | Denied |

Use Policy Troubleshooter with the exact principal, resource and permission; check the explanation, conditions, and whether the troubleshooter can read all governing policies. Unknown is not a deny. [G4]

### Service-account review
A workload can use a service account under supported delegation mechanisms. Audit ownership, trust, long-lived key metadata and allowed operations; prefer keyless federation where suitable. In many impersonation scenarios Google audit records contain both caller and service account identity; verify the specific service and event rather than assuming every log has both. [G5, G6]

```bash
gcloud config list
gcloud projects get-iam-policy ACADEMY_PROJECT --format=json
gcloud iam service-accounts list --project=ACADEMY_PROJECT --format=json
```

Only use an authorized project. Project policy alone cannot establish effective permissions inherited from folders or organizations. Do not collect private key values. If parent policies are unavailable, mark the decision incomplete.

## 3. Cross-cloud controls and evidence
| Control | AWS | Entra/Azure | GCP |
|---|---|---|---|
| Workload identity | Roles and temporary sessions | Managed identity/federated credentials | Service account/federation |
| Scope limitations | Boundaries, SCP/RCP, policy conditions | Role scope, API permission, conditional access where supported | Deny policies, PAB, hierarchy |
| Audit question | Which role/session requested which action? | Which service principal and resource/API? | Which principal, service account and resource? |
| Validation | Exact action/resource/context | Exact token audience and permission plane (metadata only) | Exact principal/resource/permission |

The table is a comparison of purpose, not semantic equivalence. Design separate control checks for each provider.

## References
- E1 [Microsoft workload identity authorization](https://learn.microsoft.com/en-us/entra/architecture/authorize-applications-resources-workloads)
- E2 [Workload identity Conditional Access](https://learn.microsoft.com/en-us/entra/identity/conditional-access/workload-identity)
- E3 [Entra RBAC](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/custom-overview)
- E4 [Microsoft application security operations](https://learn.microsoft.com/en-us/entra/architecture/security-operations-applications)
- G1 [Google IAM policy types](https://docs.cloud.google.com/iam/docs/policy-types)
- G2 [Principal access boundaries](https://docs.cloud.google.com/iam/docs/principal-access-boundary-policies)
- G3 [Deny policies](https://docs.cloud.google.com/iam/docs/deny-overview)
- G4 [Policy troubleshooting](https://docs.cloud.google.com/iam/docs/troubleshoot-policies)
- G5 [Service account impersonation](https://docs.cloud.google.com/iam/docs/service-account-impersonation)
- G6 [Service account audit examples](https://docs.cloud.google.com/iam/docs/audit-logging/examples-service-accounts)
