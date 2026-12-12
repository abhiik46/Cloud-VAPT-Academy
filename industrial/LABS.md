# Service-by-service practical workbook

Each row of [catalog.json](catalog.json) describes a fictional control. Compare the two values with an empty record in the studio. A missing field leaves the result indeterminate. Run `python3 industrial/check.py` from the repository root to verify the fixtures. Use the [finding template](../templates/finding.md) to record the evidence a real owner would need to close the issue.

## LAB-001 — AWS / IAM

**Persistent workload access key** (CV-001)

Fixture `persistentKey` · review `true` · expected `false` · missing `{}`

- **Evidence** — Key metadata, creation date, last-used coverage and owning workload; never export key material.
- **Impact to consider** — A key can remain usable after a workload moves. An empty last-used field leaves infrequent batch jobs unresolved.
- **Proposed change** — Migrate supported workloads to temporary role credentials; revoke obsolete keys after owner approval.
- **Retest** — Match the workload's next scheduled run to the role session in its audit trail. Confirm the old key ID is inactive and the job completed across a full job cycle.

[Control reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)

## LAB-002 — AWS / IAM

**Excessive role policy** (CV-002)

Fixture `broadRole` · review `true` · expected `false` · missing `{}`

- **Evidence** — Exact principal/action/resource, identity policy, boundary and explicit denies.
- **Impact to consider** — A wildcard in a role policy expands the grant that survives other applicable policy limits. Impact depends on the exact session, resource grant and requested action.
- **Proposed change** — Narrow approved actions/resources and preserve boundaries.
- **Retest** — Compare the old and revised statements for two named fixture resources. Record the policy decision for the required read and the out-of-scope read, including boundary, resource policy and deny context.

[Control reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html)

## LAB-003 — AWS / Organizations

**Missing organizational guardrail** (CV-003)

Fixture `guardrail` · review `false` · expected `true` · missing `{}`

- **Evidence** — Effective SCP/RCP at account hierarchy; applicability and exemptions.
- **Impact to consider** — A missing SCP at one organizational unit matters only if inheritance and the account's membership leave the intended guardrail absent. SCPs limit permissions already granted.
- **Proposed change** — Implement tested organization controls with rollback and exempt required service operations.
- **Retest** — Trace the account through its parent units to the root. Record the effective SCP set, check a representative restricted action in the pilot account and verify the platform's approved maintenance operation still works.

[Control reference](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html)

## LAB-004 — AWS / EC2

**Unnecessary public administrative ingress** (CV-004)

Fixture `publicAdmin` · review `true` · expected `false` · missing `{}`

- **Evidence** — Security groups, subnet routes, listener and approved admin path.
- **Impact to consider** — A management rule covering the internet exposes a listener only where addressing, routing and host controls permit the path. One public load balancer does not establish a public host management path.
- **Proposed change** — Restrict administrative ports to approved private access.
- **Retest** — Compare effective rules on the instance interfaces for IPv4 and IPv6. Trace the modeled path from an unapproved source, then verify the approved administrative path with the owner.

[Control reference](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-rules-reference.html)

## LAB-005 — AWS / EC2

**IMDSv1 permitted** (CV-005)

Fixture `imdsV2Required` · review `false` · expected `true` · missing `{}`

- **Evidence** — Instance metadata options and application compatibility; no credential retrieval.
- **Impact to consider** — With the metadata endpoint enabled and tokens optional, older clients can still use IMDSv1. A launch-template change can leave existing instances in that state.
- **Proposed change** — Require IMDSv2 after compatibility validation.
- **Retest** — Inventory running instance IDs and effective HttpEndpoint and HttpTokens values after rollout. Check application health and metadata compatibility through normal workload telemetry.

[Control reference](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-options.html)

## LAB-006 — AWS / S3

**Public-access guardrails disabled** (CV-006)

Fixture `publicBlock` · review `false` · expected `true` · missing `{}`

- **Evidence** — Account/bucket block public access and applicable policy; intended public purpose.
- **Impact to consider** — A disabled Block Public Access switch leaves room for a public grant. Effective restrictions at other scopes and the actual bucket or access-point policy determine whether that grant works.
- **Proposed change** — Enable appropriate public access prevention and narrow grants.
- **Retest** — Record effective settings and policy status for the bucket and each in-scope access point. Verify the intended private application can still read its fixture object. Compare organization, account and bucket controls. Record anonymous denial and the designated reader’s success against the same disposable object.

[Control reference](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html)

## LAB-007 — AWS / S3

**Missing object access telemetry** (CV-007)

Fixture `dataEvents` · review `false` · expected `true` · missing `{}`

- **Evidence** — Trail data event selectors, bucket scope, retention and protected delivery.
- **Impact to consider** — A trail collecting management events can leave individual reads of restricted objects unobservable. A selector for a neighboring prefix provides no coverage for this one.
- **Proposed change** — Enable appropriate data events and verify benign fixture event.
- **Retest** — Match a canary read's bucket, key prefix and time to a delivered GetObject data event. Keep the selector revision and delivery timestamp with the ticket. Include the principal and UTC timestamp. Earlier uncollected reads remain unresolved.

[Control reference](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html)

## LAB-008 — AWS / RDS

**Public database configuration** (CV-008)

Fixture `publicDb` · review `true` · expected `false` · missing `{}`

- **Evidence** — Public accessibility, subnet group, SG and client requirements.
- **Impact to consider** — A publicly accessible DB instance can resolve to a public address. Subnet routing, security groups and DB authentication still govern the route and the login.
- **Proposed change** — Move administration to approved private path; validate application connectivity.
- **Retest** — Record the instance endpoint, public setting and associated security groups after the change. Verify the application resolves the intended endpoint and completes its normal health query.

[Control reference](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html)

## LAB-009 — AWS / Lambda

**Excessive execution-role scope** (CV-009)

Fixture `broadRole` · review `true` · expected `false` · missing `{}`

- **Evidence** — Execution role policy, dependency/resource inventory and owner.
- **Impact to consider** — Functions sharing one execution role inherit grants intended for other functions. An invocation policy determines who may call the function and answers a separate question.
- **Proposed change** — Use workload-specific roles and exact grants.
- **Retest** — Identify every function still attached to the role. Run an approved fixture job under the narrowed role and match its resource access and successful completion to the execution timestamp.

[Control reference](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html)

## LAB-010 — AWS / KMS

**Key policy review gap** (CV-010)

Fixture `keyReview` · review `false` · expected `true` · missing `{}`

- **Evidence** — Key policy, grants and key administrators; no key material.
- **Impact to consider** — A reviewer who inspects identity policies alone can miss users authorized through the key policy or a grant. Broad administration also affects who can change authorization later.
- **Proposed change** — Separate key administration/use and narrow grants.
- **Retest** — For the named key and region, reconcile administrators, permitted users and active grants. Have the owner verify an approved fixture operation and archive the reviewed policy revision.

[Control reference](https://docs.aws.amazon.com/kms/latest/developerguide/key-policies.html)

## LAB-011 — AWS / EKS

**Unrestricted public cluster API endpoint** (CV-011)

Fixture `apiRestricted` · review `false` · expected `true` · missing `{}`

- **Evidence** — Endpoint configuration, public CIDRs and RBAC; public does not imply anonymous.
- **Impact to consider** — Public endpoint CIDRs determine who can reach the cluster API over its public interface. Kubernetes authorization still governs API operations.
- **Proposed change** — Restrict authorized API sources; maintain approved admin path.
- **Retest** — Check the EKS endpoint flags and public CIDR list on the specific cluster. Verify a node remains Ready and an authorized operator retains access through the intended network path.

[Control reference](https://docs.aws.amazon.com/eks/latest/userguide/cluster-endpoint.html)

## LAB-012 — AWS / CloudTrail

**Management trail coverage gap** (CV-012)

Fixture `multiRegionTrail` · review `false` · expected `true` · missing `{}`

- **Evidence** — Trail status, multi-region scope, delivery and retention.
- **Impact to consider** — An organization-level trail can exist while one account, region or event category is missing from the central destination.
- **Proposed change** — Centralize protected management logging and validate delivery.
- **Retest** — Pick a member account and region absent from the original sample. Correlate a known management operation with its delivered event ID and check the destination's retention.

[Control reference](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-concepts.html)

## LAB-013 — Azure / Entra ID

**Legacy human account missing MFA** (CV-013)

Fixture `mfa` · review `false` · expected `true` · missing `{}`

- **Evidence** — Sign-in policy evaluation, exclusions and emergency account design.
- **Impact to consider** — An enrolled MFA method alone says little about the authentication requirement that applied to a particular sign-in. Policy exclusions can leave an account outside the intended coverage.
- **Proposed change** — Apply appropriate phishing-resistant MFA with managed exceptions.
- **Retest** — Review a new in-scope sign-in's policy result and authentication details, including previously satisfied claims. Record any emergency-access exception, owner and monitoring evidence separately.

[Control reference](https://learn.microsoft.com/en-us/entra/identity/authentication/howto-mfa-reporting)

## LAB-014 — Azure / Entra Apps

**App-only permission exceeds purpose** (CV-014)

Fixture `broadAppGrant` · review `true` · expected `false` · missing `{}`

- **Evidence** — Service principal, resource API, app-role grants, owner and approval.
- **Impact to consider** — An application role can authorize unattended API access even when the enterprise application has no Azure subscription role. Delegated consent has a different user context.
- **Proposed change** — Remove unneeded API grants via approved change.
- **Retest** — Compare service-principal object ID, resource service principal and app-role ID before and after approval. Verify the application's required API operation using a newly acquired token.

[Control reference](https://learn.microsoft.com/en-us/entra/identity-platform/permissions-consent-overview)

## LAB-015 — Azure / RBAC

**Standing privileged assignment** (CV-015)

Fixture `standingAdmin` · review `true` · expected `false` · missing `{}`

- **Evidence** — Role assignment scope, eligibility and activation record.
- **Impact to consider** — A permanent active Owner assignment leaves administration available between change windows. Another assignment inherited from above the subscription may preserve that access.
- **Proposed change** — Use time-limited approved privilege where suitable.
- **Retest** — Check direct and inherited active assignments at the target scope. Record eligible role activation, expiry and a subsequent authorization review after the activation ends. Keep the activation audit event and review documented emergency access separately.

[Control reference](https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-resource-roles-assign-roles)

## LAB-016 — Azure / Virtual Machines

**Internet-facing management port** (CV-016)

Fixture `publicAdmin` · review `true` · expected `false` · missing `{}`

- **Evidence** — NSG, public IP, route and host firewall.
- **Impact to consider** — An inbound allow at the subnet is only one part of an Azure VM's effective management path. NIC rules, address translation and the guest firewall can change the result.
- **Proposed change** — Restrict administration to private or approved JIT access.
- **Retest** — Review effective rules for the VM NIC and trace the approved bastion or private route. Capture the expected management session and verify the broad public allow has been removed.

[Control reference](https://learn.microsoft.com/en-us/azure/virtual-network/network-security-group-how-it-works)

## LAB-017 — Azure / Storage

**Anonymous blob access permitted** (CV-017)

Fixture `anonymousBlob` · review `true` · expected `false` · missing `{}`

- **Evidence** — Account setting, container access level and business purpose.
- **Impact to consider** — Account-level permission for anonymous access allows containers to opt in. Blob-level public access can expose a known object even when anonymous container listing is unavailable.
- **Proposed change** — Disable unnecessary anonymous access; verify intended client access.
- **Retest** — Record the account setting and individual container access levels. Compare an anonymous and an approved identity-based read of the same disposable blob and retain their status codes.

[Control reference](https://learn.microsoft.com/en-us/azure/storage/blobs/anonymous-read-access-configure)

## LAB-018 — Azure / Storage

**Persistent shared-key access without governance** (CV-018)

Fixture `sharedKeyGoverned` · review `false` · expected `true` · missing `{}`

- **Evidence** — Authentication method inventory, key usage and workload dependencies.
- **Impact to consider** — Disabling Shared Key can interrupt clients using account keys or account/service SAS. A user delegation SAS uses a different authorization mechanism.
- **Proposed change** — Migrate compatible clients to identity-based access; govern remaining exceptions.
- **Retest** — Classify the application's SAS issuer or authentication method before rollout. Verify normal Entra or user delegation access to a fixture blob and the effective AllowSharedKeyAccess setting.

[Control reference](https://learn.microsoft.com/en-us/azure/storage/common/shared-key-authorization-prevent)

## LAB-019 — Azure / Key Vault

**Purge protection absent** (CV-019)

Fixture `purgeProtection` · review `false` · expected `true` · missing `{}`

- **Evidence** — Recovery settings, retention, data importance and existing exceptions.
- **Impact to consider** — Soft delete provides a recovery window. Without purge protection an authorized purge can end that window early.
- **Proposed change** — Enable approved recovery protection; review irreversible settings before change.
- **Retest** — Inspect enablePurgeProtection and the configured retention period on the correct vault. Record the recovery owner and procedure from a tabletop review without deleting or purging an item.

[Control reference](https://learn.microsoft.com/en-us/azure/key-vault/general/soft-delete-overview)

## LAB-020 — Azure / SQL Database

**Unapproved public connectivity** (CV-020)

Fixture `publicDb` · review `true` · expected `false` · missing `{}`

- **Evidence** — Server firewall, private endpoint, DNS and application authentication.
- **Impact to consider** — A private endpoint can coexist with public connectivity on the same logical SQL server. An application resolving private DNS proves only its own route.
- **Proposed change** — Restrict network path; test authorized applications.
- **Retest** — Check public-network access and server firewall settings alongside the private endpoint. From the approved app network verify DNS resolution and completion of a normal application DB operation.

[Control reference](https://learn.microsoft.com/en-us/azure/azure-sql/database/connectivity-settings)

## LAB-021 — Azure / App Service

**Persistent deployment credential** (CV-021)

Fixture `persistentKey` · review `true` · expected `false` · missing `{}`

- **Evidence** — Deployment identity type, credential policy and pipeline dependency.
- **Impact to consider** — A release pipeline can use federation while a second FTP or SCM basic-auth publishing path stays enabled for the same application.
- **Proposed change** — Adopt federated/managed identity as supported.
- **Retest** — Inspect both publishing credential policies for the target app or slot. Confirm the regular release uses its approved identity and the expected deployment reaches that same slot.

[Control reference](https://learn.microsoft.com/en-us/azure/app-service/configure-basic-auth-disable)

## LAB-022 — Azure / AKS

**Unreviewed workload permissions** (CV-022)

Fixture `rbacReviewed` · review `false` · expected `true` · missing `{}`

- **Evidence** — Kubernetes RBAC, Entra integration and workload identity bindings.
- **Impact to consider** — A pod's ability to call an Azure service and its ability to read Kubernetes resources depend on separate grants. A namespace review alone leaves the cloud assignment unresolved.
- **Proposed change** — Narrow namespace and workload permissions; verify functional access.
- **Retest** — Match the pod's service account and federated subject to the Entra identity and Azure scope. Review Kubernetes role bindings separately and verify the workload's normal fixture operation.

[Control reference](https://learn.microsoft.com/en-us/azure/aks/workload-identity-overview)

## LAB-023 — Azure / Activity Log

**No central log export** (CV-023)

Fixture `centralLogs` · review `false` · expected `true` · missing `{}`

- **Evidence** — Diagnostic settings, destination, retention and ownership.
- **Impact to consider** — The subscription Activity Log records control-plane changes. A missing central export shortens or fragments investigations across subscriptions even while recent local entries remain visible.
- **Proposed change** — Export selected logs to protected central destination.
- **Retest** — Match an approved management change by subscription, correlation ID and time at the source and central destination. Verify category selection and destination retention.

[Control reference](https://learn.microsoft.com/en-us/azure/azure-monitor/platform/activity-log)

## LAB-024 — GCP / IAM

**Default service account has broad basic role** (CV-024)

Fixture `broadRole` · review `true` · expected `false` · missing `{}`

- **Evidence** — Inherited grants, service account owner and effective permission.
- **Impact to consider** — A default service account with Editor can affect resources unrelated to its workload. A project-level policy export alone can miss inherited grants.
- **Proposed change** — Replace broad basic roles with scoped grants after dependency review.
- **Retest** — Resolve the runtime identity on each affected workload. Compare inherited and direct grants after replacing Editor, then verify the scheduled workload completes under its assigned identity.

[Control reference](https://docs.cloud.google.com/iam/docs/best-practices-service-accounts)

## LAB-025 — GCP / Service Accounts

**Unnecessary user-managed key** (CV-025)

Fixture `persistentKey` · review `true` · expected `false` · missing `{}`

- **Evidence** — Key metadata, workload dependencies and federation compatibility.
- **Impact to consider** — A downloaded user-managed key has a lifecycle separate from the VM or build job that first used it. Disabling a workload alone leaves that credential in inventory.
- **Proposed change** — Adopt keyless federation where supported; retire old key.
- **Retest** — Confirm the replacement federated or attached identity completes one normal run. Record the obsolete key ID and its disabled or deleted state without exporting key material.

[Control reference](https://docs.cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys)

## LAB-026 — GCP / PAB

**Resource eligibility not established** (CV-026)

Fixture `boundaryReviewed` · review `false` · expected `true` · missing `{}`

- **Evidence** — Applicable PAB bindings, covered permission and hierarchy.
- **Impact to consider** — A principal access boundary limits resource eligibility for covered permissions. An eligible resource still requires an applicable allow and remains subject to deny policies.
- **Proposed change** — Define approved eligibility boundary; test supported permission evaluation.
- **Retest** — Match the principal set, bindings, supported permission and resource hierarchy. Compare one eligible and one ineligible fixture resource while holding the allow grant constant.

[Control reference](https://docs.cloud.google.com/iam/docs/principal-access-boundary-policies)

## LAB-027 — GCP / Compute Engine

**Public administrative firewall rule** (CV-027)

Fixture `publicAdmin` · review `true` · expected `false` · missing `{}`

- **Evidence** — Firewall target, routes, address and workload authentication.
- **Impact to consider** — A wide source range applies only to matching targets. Rule priority, firewall policies and external addressing can change which VM interfaces admit management traffic.
- **Proposed change** — Limit admin path to approved access.
- **Retest** — Review effective rules for the named interface, including its target tags or service account. Trace the approved management source and confirm no applicable rule still admits the broad range.

[Control reference](https://docs.cloud.google.com/firewall/docs/firewalls)

## LAB-028 — GCP / Cloud Storage

**Public access prevention absent** (CV-028)

Fixture `publicBlock` · review `false` · expected `true` · missing `{}`

- **Evidence** — Bucket and inherited organization setting; grants and intended public purpose.
- **Impact to consider** — Public access prevention can override existing public grants. Those grants can become relevant again if enforcement is later removed. Signed URLs follow separate authorization rules.
- **Proposed change** — Apply appropriate public access prevention.
- **Retest** — Resolve effective inherited enforcement on the bucket. Inventory residual public principals and ACLs where applicable, and confirm the required named reader retains its intended fixture access. Compare an anonymous read with an approved identity read of the same synthetic object. Check signed URL ownership and expiry independently.

[Control reference](https://docs.cloud.google.com/storage/docs/public-access-prevention)

## LAB-029 — GCP / Cloud Run

**Unapproved unauthenticated service** (CV-029)

Fixture `unauthApproved` · review `false` · expected `true` · missing `{}`

- **Evidence** — Service ingress, invoker IAM check, effective invoker grants and intended caller.
- **Impact to consider** — An absent allUsers binding does not prove the service requires Cloud Run IAM. The invoker check can be disabled and ingress can independently restrict reachability.
- **Proposed change** — Require authorized invoker or approved compensating authentication.
- **Retest** — Record the service's invoker-check setting, effective invoker policy and ingress. Verify a normal invocation by the approved caller and the expected unauthenticated result on the intended route.

[Control reference](https://docs.cloud.google.com/run/docs/securing/managing-access)

## LAB-030 — GCP / Cloud SQL

**Unapproved public database path** (CV-030)

Fixture `publicDb` · review `true` · expected `false` · missing `{}`

- **Evidence** — Authorized networks, public/private configuration and identity.
- **Impact to consider** — A public Cloud SQL IP with authorized networks admits eligible network clients for direct connections. Database authentication and connector-based paths need a separate review.
- **Proposed change** — Restrict network and verify app behavior.
- **Retest** — Record public IP and authorized ranges on the actual instance, identify the application's direct or connector path, and verify an ordinary DB operation following the network change.

[Control reference](https://docs.cloud.google.com/sql/docs/postgres/authorize-networks)

## LAB-031 — GCP / GKE

**Workload identity coverage gap** (CV-031)

Fixture `workloadIdentity` · review `false` · expected `true` · missing `{}`

- **Evidence** — Cluster identity configuration, namespace workload bindings and grants.
- **Impact to consider** — Enabling workload identity at the GKE cluster does not demonstrate that each Standard node pool and Kubernetes service account uses its intended cloud identity.
- **Proposed change** — Migrate supported workloads to scoped federation.
- **Retest** — Check the scheduled pod's node pool and service account, then reconcile the IAM principal or impersonation binding. Verify the fixture job acts as the expected identity in its resource audit record.

[Control reference](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/workload-identity)

## LAB-032 — GCP / Cloud Audit Logs

**Data access audit coverage unverified** (CV-032)

Fixture `dataEvents` · review `false` · expected `true` · missing `{}`

- **Evidence** — Cloud Storage DATA_READ configuration, inherited audit settings, exemptions, log routing and retention.
- **Impact to consider** — Cloud Storage object reads require suitable Data Access coverage. Public grants, principal exemptions and routing can each leave gaps in a central search.
- **Proposed change** — Enable required audit categories and verify benign events.
- **Retest** — For an authenticated private test object, match the owner's read to a DATA_READ event and its sink destination. Document any exempt principals and separately account for public-object access.

[Control reference](https://docs.cloud.google.com/storage/docs/audit-logging)

## LAB-033 — Kubernetes / API RBAC

**Unreviewed broad cluster grants** (CV-033)

Fixture `rbacReviewed` · review `false` · expected `true` · missing `{}`

- **Evidence** — ClusterRoleBinding/RoleBinding subject, role verbs and resource scope.
- **Impact to consider** — A ClusterRole bound by RoleBinding has namespace scope for namespaced resources. A ClusterRoleBinding can extend the same grant across the cluster.
- **Proposed change** — Narrow authorized role assignments and retest expected permissions.
- **Retest** — Compare subjects, binding kind, verbs and resources. Have the platform owner review the authorization result for the workload's required action and the same action outside its namespace.

[Control reference](https://kubernetes.io/docs/concepts/security/rbac-good-practices/)

## LAB-034 — Kubernetes / Pod Security

**Privileged workload without approval** (CV-034)

Fixture `privileged` · review `true` · expected `false` · missing `{}`

- **Evidence** — Pod security context, admission policy and documented exemption.
- **Impact to consider** — A privileged pod can run despite a namespace carrying a warn or audit label. Enforce mode and exemptions determine admission for future pods.
- **Proposed change** — Remove unnecessary privileges or isolate approved exception.
- **Retest** — Review namespace mode, version and exemptions. Compare the admission decision for a representative spec with the running pod inventory, including pods created before the label changed. Record the enforce, audit and warn labels. Compare admission of an approved fixture with rejection of an unapproved privileged pod under the enforced policy.

[Control reference](https://kubernetes.io/docs/concepts/security/pod-security-admission/)

## LAB-035 — Kubernetes / NetworkPolicy

**Namespace isolation not enforced** (CV-035)

Fixture `networkEnforced` · review `false` · expected `true` · missing `{}`

- **Evidence** — CNI capability, policy selectors and approved connectivity matrix.
- **Impact to consider** — Creating a NetworkPolicy resource alone cannot isolate pods. The network plugin must enforce policy and source egress plus destination ingress must both allow the intended connection.
- **Proposed change** — Implement tested least-access policies with enforcing CNI.
- **Retest** — Review namespace and pod selectors in both directions. Compare the application's approved dependency and an excluded peer against the connectivity matrix after rollout, including DNS.

[Control reference](https://kubernetes.io/docs/concepts/services-networking/network-policies/)

## LAB-036 — Kubernetes / Registry

**Mutable image reference without provenance** (CV-036)

Fixture `verifiedArtifact` · review `false` · expected `true` · missing `{}`

- **Evidence** — Image digest, registry ownership, signatures and deployed digest.
- **Impact to consider** — A mutable tag can resolve to different images on different nodes or at different deployments. A digest establishes identity while provenance binds it to a trusted build.
- **Proposed change** — Pin verified artifact and enforce approved provenance.
- **Retest** — Compare the deployed imageID with the approved artifact, accounting for platform-specific manifests in a multi-architecture image. Verify provenance against the expected builder for that digest.

[Control reference](https://kubernetes.io/docs/concepts/containers/images/)

## LAB-037 — DevSecOps / GitHub Actions

**Untrusted build and deployment share identity** (CV-037)

Fixture `runnerIsolated` · review `false` · expected `true` · missing `{}`

- **Evidence** — Workflow event trust, job permissions, runner separation and environment approvals.
- **Impact to consider** — Giving a general build job the same cloud identity as production deployment extends release authority to a larger set of workflow runs.
- **Proposed change** — Separate build/deploy identity and protect deployment environment.
- **Retest** — Compare the deployment job's OIDC audience and subject with the provider trust policy. Verify one approved release and confirm the build job has no matching deployment grant.

[Control reference](https://docs.github.com/en/actions/concepts/security/openid-connect)

## LAB-038 — DevSecOps / Terraform

**State protection not established** (CV-038)

Fixture `stateProtected` · review `false` · expected `true` · missing `{}`

- **Evidence** — Backend access, encryption, versioning and audit metadata; never export real state.
- **Impact to consider** — Sensitive output masking affects display. State snapshots and historical backend versions can still contain the value.
- **Proposed change** — Use protected remote backend, scoped access and retention.
- **Retest** — Review backend read access, encryption and retention for current and historical state. Use an empty test workspace to verify access boundaries without opening production state.

[Control reference](https://developer.hashicorp.com/terraform/language/state/sensitive-data)

## LAB-039 — DevSecOps / Secrets

**Potential committed credential** (CV-039)

Fixture `secretReviewed` · review `false` · expected `true` · missing `{}`

- **Evidence** — Redacted scanner finding, owner and validity through authorized internal procedure.
- **Impact to consider** — A secret-scanning alert identifies a candidate credential. Removing the text from the latest commit leaves credential validity and historical copies unresolved.
- **Proposed change** — Coordinate revocation/rotation and investigate history; do not expose value.
- **Retest** — Record the issuer-side rotation or revocation event and dependent workload health. Review the exposure window using redacted identifiers and close the alert with its disposition.

[Control reference](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning)

## LAB-040 — Application / API

**Tenant authorization unverified** (CV-040)

Fixture `tenantIsolation` · review `false` · expected `true` · missing `{}`

- **Evidence** — Approved synthetic tenant fixture and resource ownership expectation.
- **Impact to consider** — A caller may authenticate correctly while receiving another tenant's record if the application omits object-level authorization.
- **Proposed change** — Enforce server-side object authorization and retest cross-tenant denial in lab.
- **Retest** — Run the included localhost integration exercise. Compare the owner read, cross-tenant denial and missing-object response, then check that the audit contains status and omits record contents.

[Control reference](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/)

## LAB-041 — Application / API

**Unrestricted request volume** (CV-041)

Fixture `rateLimit` · review `false` · expected `true` · missing `{}`

- **Evidence** — Quota policy, normal workload baseline and approved resilience tests.
- **Impact to consider** — A per-request rate limit may leave a costly batch operation effectively unbounded. Select a unit the service owner can relate to spend or capacity.
- **Proposed change** — Apply suitable rate limits and business-aware quotas.
- **Retest** — Using a stubbed downstream dependency and a small synthetic quota, compare the last permitted unit and first rejected unit. Verify ordinary use recovers at reset and no paid operation ran.

[Control reference](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/)

## LAB-042 — AI / Model endpoint

**Model invocation entitlement unreviewed** (CV-042)

Fixture `invokerReviewed` · review `false` · expected `true` · missing `{}`

- **Evidence** — Endpoint owner, caller scope, auth and model usage logs.
- **Impact to consider** — Permission to invoke one approved model may also cover other models or inference profiles depending on the grant's resource scope.
- **Proposed change** — Restrict invocation to approved identity and scope.
- **Retest** — Compare the exact inference actions and resources against the application's approved model or profile. Validate the policy decision for one required and one excluded resource and retain the scoped policy revision.

[Control reference](https://docs.aws.amazon.com/bedrock/latest/userguide/security_iam_id-based-policy-examples.html)

## LAB-043 — AI / Model billing

**Anomalous consumption monitoring absent** (CV-043)

Fixture `usageAlerts` · review `false` · expected `true` · missing `{}`

- **Evidence** — Baseline, billing owner, usage telemetry and alert routing.
- **Impact to consider** — An anomaly notification can arrive after spend has accrued. Its threshold and delivery delay determine when the response owner learns about an unusual workload.
- **Proposed change** — Alert on abnormal usage, review quotas and response ownership.
- **Retest** — Replay a fictional usage spike and a planned batch job through the team's response procedure. Confirm the recipient, billing scope, escalation time and authority to constrain future consumption.

[Control reference](https://docs.aws.amazon.com/cost-management/latest/userguide/manage-ad.html)
