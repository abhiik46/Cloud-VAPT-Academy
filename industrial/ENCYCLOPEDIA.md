# Cloud vulnerability and control encyclopedia

Use each record to decide what the configuration establishes, what additional evidence matters and what the owner should verify after a change. The identifiers also appear in the [service workbook](LABS.md) and research studio.

## CV-001 · AWS / IAM — Persistent workload access key

**Evidence to collect** (Identity) — Key metadata, creation date, last-used coverage and owning workload; never export key material.

A key can remain usable after a workload moves. An empty last-used field leaves infrequent batch jobs unresolved.

**Change** — Migrate supported workloads to temporary role credentials; revoke obsolete keys after owner approval.

**Acceptance** — Match the workload's next scheduled run to the role session in its audit trail. Confirm the old key ID is inactive and the job completed across a full job cycle.

[Control reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) · reviewed 2026-12-11.

## CV-002 · AWS / IAM — Excessive role policy

**Evidence to collect** (Identity) — Exact principal/action/resource, identity policy, boundary and explicit denies.

A wildcard in a role policy expands the grant that survives other applicable policy limits. Impact depends on the exact session, resource grant and requested action.

**Change** — Narrow approved actions/resources and preserve boundaries.

**Acceptance** — Compare the old and revised statements for two named fixture resources. Record the policy decision for the required read and the out-of-scope read, including boundary, resource policy and deny context.

[Control reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html) · reviewed 2026-12-11.

## CV-003 · AWS / Organizations — Missing organizational guardrail

**Evidence to collect** (Governance) — Effective SCP/RCP at account hierarchy; applicability and exemptions.

A missing SCP at one organizational unit matters only if inheritance and the account's membership leave the intended guardrail absent. SCPs limit permissions already granted.

**Change** — Implement tested organization controls with rollback and exempt required service operations.

**Acceptance** — Trace the account through its parent units to the root. Record the effective SCP set, check a representative restricted action in the pilot account and verify the platform's approved maintenance operation still works.

[Control reference](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html) · reviewed 2026-12-11.

## CV-004 · AWS / EC2 — Unnecessary public administrative ingress

**Evidence to collect** (Network) — Security groups, subnet routes, listener and approved admin path.

A management rule covering the internet exposes a listener only where addressing, routing and host controls permit the path. One public load balancer does not establish a public host management path.

**Change** — Restrict administrative ports to approved private access.

**Acceptance** — Compare effective rules on the instance interfaces for IPv4 and IPv6. Trace the modeled path from an unapproved source, then verify the approved administrative path with the owner.

[Control reference](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-rules-reference.html) · reviewed 2026-12-11.

## CV-005 · AWS / EC2 — IMDSv1 permitted

**Evidence to collect** (Identity) — Instance metadata options and application compatibility; no credential retrieval.

With the metadata endpoint enabled and tokens optional, older clients can still use IMDSv1. A launch-template change can leave existing instances in that state.

**Change** — Require IMDSv2 after compatibility validation.

**Acceptance** — Inventory running instance IDs and effective HttpEndpoint and HttpTokens values after rollout. Check application health and metadata compatibility through normal workload telemetry.

[Control reference](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-options.html) · reviewed 2026-12-11.

## CV-006 · AWS / S3 — Public-access guardrails disabled

**Evidence to collect** (Data) — Account/bucket block public access and applicable policy; intended public purpose.

A disabled Block Public Access switch leaves room for a public grant. Effective restrictions at other scopes and the actual bucket or access-point policy determine whether that grant works.

**Change** — Enable appropriate public access prevention and narrow grants.

**Acceptance** — Record effective settings and policy status for the bucket and each in-scope access point. Verify the intended private application can still read its fixture object. Compare organization, account and bucket controls. Record anonymous denial and the designated reader’s success against the same disposable object.

[Control reference](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html) · reviewed 2026-12-11.

## CV-007 · AWS / S3 — Missing object access telemetry

**Evidence to collect** (Telemetry) — Trail data event selectors, bucket scope, retention and protected delivery.

A trail collecting management events can leave individual reads of restricted objects unobservable. A selector for a neighboring prefix provides no coverage for this one.

**Change** — Enable appropriate data events and verify benign fixture event.

**Acceptance** — Match a canary read's bucket, key prefix and time to a delivered GetObject data event. Keep the selector revision and delivery timestamp with the ticket. Include the principal and UTC timestamp. Earlier uncollected reads remain unresolved.

[Control reference](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html) · reviewed 2026-12-11.

## CV-008 · AWS / RDS — Public database configuration

**Evidence to collect** (Network) — Public accessibility, subnet group, SG and client requirements.

A publicly accessible DB instance can resolve to a public address. Subnet routing, security groups and DB authentication still govern the route and the login.

**Change** — Move administration to approved private path; validate application connectivity.

**Acceptance** — Record the instance endpoint, public setting and associated security groups after the change. Verify the application resolves the intended endpoint and completes its normal health query.

[Control reference](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html) · reviewed 2026-12-11.

## CV-009 · AWS / Lambda — Excessive execution-role scope

**Evidence to collect** (Identity) — Execution role policy, dependency/resource inventory and owner.

Functions sharing one execution role inherit grants intended for other functions. An invocation policy determines who may call the function and answers a separate question.

**Change** — Use workload-specific roles and exact grants.

**Acceptance** — Identify every function still attached to the role. Run an approved fixture job under the narrowed role and match its resource access and successful completion to the execution timestamp.

[Control reference](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html) · reviewed 2026-12-11.

## CV-010 · AWS / KMS — Key policy review gap

**Evidence to collect** (Data) — Key policy, grants and key administrators; no key material.

A reviewer who inspects identity policies alone can miss users authorized through the key policy or a grant. Broad administration also affects who can change authorization later.

**Change** — Separate key administration/use and narrow grants.

**Acceptance** — For the named key and region, reconcile administrators, permitted users and active grants. Have the owner verify an approved fixture operation and archive the reviewed policy revision.

[Control reference](https://docs.aws.amazon.com/kms/latest/developerguide/key-policies.html) · reviewed 2026-12-11.

## CV-011 · AWS / EKS — Unrestricted public cluster API endpoint

**Evidence to collect** (Workload) — Endpoint configuration, public CIDRs and RBAC; public does not imply anonymous.

Public endpoint CIDRs determine who can reach the cluster API over its public interface. Kubernetes authorization still governs API operations.

**Change** — Restrict authorized API sources; maintain approved admin path.

**Acceptance** — Check the EKS endpoint flags and public CIDR list on the specific cluster. Verify a node remains Ready and an authorized operator retains access through the intended network path.

[Control reference](https://docs.aws.amazon.com/eks/latest/userguide/cluster-endpoint.html) · reviewed 2026-12-11.

## CV-012 · AWS / CloudTrail — Management trail coverage gap

**Evidence to collect** (Telemetry) — Trail status, multi-region scope, delivery and retention.

An organization-level trail can exist while one account, region or event category is missing from the central destination.

**Change** — Centralize protected management logging and validate delivery.

**Acceptance** — Pick a member account and region absent from the original sample. Correlate a known management operation with its delivered event ID and check the destination's retention.

[Control reference](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-concepts.html) · reviewed 2026-12-11.

## CV-013 · Azure / Entra ID — Legacy human account missing MFA

**Evidence to collect** (Identity) — Sign-in policy evaluation, exclusions and emergency account design.

An enrolled MFA method alone says little about the authentication requirement that applied to a particular sign-in. Policy exclusions can leave an account outside the intended coverage.

**Change** — Apply appropriate phishing-resistant MFA with managed exceptions.

**Acceptance** — Review a new in-scope sign-in's policy result and authentication details, including previously satisfied claims. Record any emergency-access exception, owner and monitoring evidence separately.

[Control reference](https://learn.microsoft.com/en-us/entra/identity/authentication/howto-mfa-reporting) · reviewed 2026-12-11.

## CV-014 · Azure / Entra Apps — App-only permission exceeds purpose

**Evidence to collect** (Identity) — Service principal, resource API, app-role grants, owner and approval.

An application role can authorize unattended API access even when the enterprise application has no Azure subscription role. Delegated consent has a different user context.

**Change** — Remove unneeded API grants via approved change.

**Acceptance** — Compare service-principal object ID, resource service principal and app-role ID before and after approval. Verify the application's required API operation using a newly acquired token.

[Control reference](https://learn.microsoft.com/en-us/entra/identity-platform/permissions-consent-overview) · reviewed 2026-12-11.

## CV-015 · Azure / RBAC — Standing privileged assignment

**Evidence to collect** (Identity) — Role assignment scope, eligibility and activation record.

A permanent active Owner assignment leaves administration available between change windows. Another assignment inherited from above the subscription may preserve that access.

**Change** — Use time-limited approved privilege where suitable.

**Acceptance** — Check direct and inherited active assignments at the target scope. Record eligible role activation, expiry and a subsequent authorization review after the activation ends. Keep the activation audit event and review documented emergency access separately.

[Control reference](https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-resource-roles-assign-roles) · reviewed 2026-12-11.

## CV-016 · Azure / Virtual Machines — Internet-facing management port

**Evidence to collect** (Network) — NSG, public IP, route and host firewall.

An inbound allow at the subnet is only one part of an Azure VM's effective management path. NIC rules, address translation and the guest firewall can change the result.

**Change** — Restrict administration to private or approved JIT access.

**Acceptance** — Review effective rules for the VM NIC and trace the approved bastion or private route. Capture the expected management session and verify the broad public allow has been removed.

[Control reference](https://learn.microsoft.com/en-us/azure/virtual-network/network-security-group-how-it-works) · reviewed 2026-12-11.

## CV-017 · Azure / Storage — Anonymous blob access permitted

**Evidence to collect** (Data) — Account setting, container access level and business purpose.

Account-level permission for anonymous access allows containers to opt in. Blob-level public access can expose a known object even when anonymous container listing is unavailable.

**Change** — Disable unnecessary anonymous access; verify intended client access.

**Acceptance** — Record the account setting and individual container access levels. Compare an anonymous and an approved identity-based read of the same disposable blob and retain their status codes.

[Control reference](https://learn.microsoft.com/en-us/azure/storage/blobs/anonymous-read-access-configure) · reviewed 2026-12-11.

## CV-018 · Azure / Storage — Persistent shared-key access without governance

**Evidence to collect** (Data) — Authentication method inventory, key usage and workload dependencies.

Disabling Shared Key can interrupt clients using account keys or account/service SAS. A user delegation SAS uses a different authorization mechanism.

**Change** — Migrate compatible clients to identity-based access; govern remaining exceptions.

**Acceptance** — Classify the application's SAS issuer or authentication method before rollout. Verify normal Entra or user delegation access to a fixture blob and the effective AllowSharedKeyAccess setting.

[Control reference](https://learn.microsoft.com/en-us/azure/storage/common/shared-key-authorization-prevent) · reviewed 2026-12-11.

## CV-019 · Azure / Key Vault — Purge protection absent

**Evidence to collect** (Data) — Recovery settings, retention, data importance and existing exceptions.

Soft delete provides a recovery window. Without purge protection an authorized purge can end that window early.

**Change** — Enable approved recovery protection; review irreversible settings before change.

**Acceptance** — Inspect enablePurgeProtection and the configured retention period on the correct vault. Record the recovery owner and procedure from a tabletop review without deleting or purging an item.

[Control reference](https://learn.microsoft.com/en-us/azure/key-vault/general/soft-delete-overview) · reviewed 2026-12-11.

## CV-020 · Azure / SQL Database — Unapproved public connectivity

**Evidence to collect** (Network) — Server firewall, private endpoint, DNS and application authentication.

A private endpoint can coexist with public connectivity on the same logical SQL server. An application resolving private DNS proves only its own route.

**Change** — Restrict network path; test authorized applications.

**Acceptance** — Check public-network access and server firewall settings alongside the private endpoint. From the approved app network verify DNS resolution and completion of a normal application DB operation.

[Control reference](https://learn.microsoft.com/en-us/azure/azure-sql/database/connectivity-settings) · reviewed 2026-12-11.

## CV-021 · Azure / App Service — Persistent deployment credential

**Evidence to collect** (Identity) — Deployment identity type, credential policy and pipeline dependency.

A release pipeline can use federation while a second FTP or SCM basic-auth publishing path stays enabled for the same application.

**Change** — Adopt federated/managed identity as supported.

**Acceptance** — Inspect both publishing credential policies for the target app or slot. Confirm the regular release uses its approved identity and the expected deployment reaches that same slot.

[Control reference](https://learn.microsoft.com/en-us/azure/app-service/configure-basic-auth-disable) · reviewed 2026-12-11.

## CV-022 · Azure / AKS — Unreviewed workload permissions

**Evidence to collect** (Workload) — Kubernetes RBAC, Entra integration and workload identity bindings.

A pod's ability to call an Azure service and its ability to read Kubernetes resources depend on separate grants. A namespace review alone leaves the cloud assignment unresolved.

**Change** — Narrow namespace and workload permissions; verify functional access.

**Acceptance** — Match the pod's service account and federated subject to the Entra identity and Azure scope. Review Kubernetes role bindings separately and verify the workload's normal fixture operation.

[Control reference](https://learn.microsoft.com/en-us/azure/aks/workload-identity-overview) · reviewed 2026-12-11.

## CV-023 · Azure / Activity Log — No central log export

**Evidence to collect** (Telemetry) — Diagnostic settings, destination, retention and ownership.

The subscription Activity Log records control-plane changes. A missing central export shortens or fragments investigations across subscriptions even while recent local entries remain visible.

**Change** — Export selected logs to protected central destination.

**Acceptance** — Match an approved management change by subscription, correlation ID and time at the source and central destination. Verify category selection and destination retention.

[Control reference](https://learn.microsoft.com/en-us/azure/azure-monitor/platform/activity-log) · reviewed 2026-12-11.

## CV-024 · GCP / IAM — Default service account has broad basic role

**Evidence to collect** (Identity) — Inherited grants, service account owner and effective permission.

A default service account with Editor can affect resources unrelated to its workload. A project-level policy export alone can miss inherited grants.

**Change** — Replace broad basic roles with scoped grants after dependency review.

**Acceptance** — Resolve the runtime identity on each affected workload. Compare inherited and direct grants after replacing Editor, then verify the scheduled workload completes under its assigned identity.

[Control reference](https://docs.cloud.google.com/iam/docs/best-practices-service-accounts) · reviewed 2026-12-11.

## CV-025 · GCP / Service Accounts — Unnecessary user-managed key

**Evidence to collect** (Identity) — Key metadata, workload dependencies and federation compatibility.

A downloaded user-managed key has a lifecycle separate from the VM or build job that first used it. Disabling a workload alone leaves that credential in inventory.

**Change** — Adopt keyless federation where supported; retire old key.

**Acceptance** — Confirm the replacement federated or attached identity completes one normal run. Record the obsolete key ID and its disabled or deleted state without exporting key material.

[Control reference](https://docs.cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys) · reviewed 2026-12-11.

## CV-026 · GCP / PAB — Resource eligibility not established

**Evidence to collect** (Governance) — Applicable PAB bindings, covered permission and hierarchy.

A principal access boundary limits resource eligibility for covered permissions. An eligible resource still requires an applicable allow and remains subject to deny policies.

**Change** — Define approved eligibility boundary; test supported permission evaluation.

**Acceptance** — Match the principal set, bindings, supported permission and resource hierarchy. Compare one eligible and one ineligible fixture resource while holding the allow grant constant.

[Control reference](https://docs.cloud.google.com/iam/docs/principal-access-boundary-policies) · reviewed 2026-12-11.

## CV-027 · GCP / Compute Engine — Public administrative firewall rule

**Evidence to collect** (Network) — Firewall target, routes, address and workload authentication.

A wide source range applies only to matching targets. Rule priority, firewall policies and external addressing can change which VM interfaces admit management traffic.

**Change** — Limit admin path to approved access.

**Acceptance** — Review effective rules for the named interface, including its target tags or service account. Trace the approved management source and confirm no applicable rule still admits the broad range.

[Control reference](https://docs.cloud.google.com/firewall/docs/firewalls) · reviewed 2026-12-11.

## CV-028 · GCP / Cloud Storage — Public access prevention absent

**Evidence to collect** (Data) — Bucket and inherited organization setting; grants and intended public purpose.

Public access prevention can override existing public grants. Those grants can become relevant again if enforcement is later removed. Signed URLs follow separate authorization rules.

**Change** — Apply appropriate public access prevention.

**Acceptance** — Resolve effective inherited enforcement on the bucket. Inventory residual public principals and ACLs where applicable, and confirm the required named reader retains its intended fixture access. Compare an anonymous read with an approved identity read of the same synthetic object. Check signed URL ownership and expiry independently.

[Control reference](https://docs.cloud.google.com/storage/docs/public-access-prevention) · reviewed 2026-12-11.

## CV-029 · GCP / Cloud Run — Unapproved unauthenticated service

**Evidence to collect** (Identity) — Service ingress, invoker IAM check, effective invoker grants and intended caller.

An absent allUsers binding does not prove the service requires Cloud Run IAM. The invoker check can be disabled and ingress can independently restrict reachability.

**Change** — Require authorized invoker or approved compensating authentication.

**Acceptance** — Record the service's invoker-check setting, effective invoker policy and ingress. Verify a normal invocation by the approved caller and the expected unauthenticated result on the intended route.

[Control reference](https://docs.cloud.google.com/run/docs/securing/managing-access) · reviewed 2026-12-11.

## CV-030 · GCP / Cloud SQL — Unapproved public database path

**Evidence to collect** (Network) — Authorized networks, public/private configuration and identity.

A public Cloud SQL IP with authorized networks admits eligible network clients for direct connections. Database authentication and connector-based paths need a separate review.

**Change** — Restrict network and verify app behavior.

**Acceptance** — Record public IP and authorized ranges on the actual instance, identify the application's direct or connector path, and verify an ordinary DB operation following the network change.

[Control reference](https://docs.cloud.google.com/sql/docs/postgres/authorize-networks) · reviewed 2026-12-11.

## CV-031 · GCP / GKE — Workload identity coverage gap

**Evidence to collect** (Workload) — Cluster identity configuration, namespace workload bindings and grants.

Enabling workload identity at the GKE cluster does not demonstrate that each Standard node pool and Kubernetes service account uses its intended cloud identity.

**Change** — Migrate supported workloads to scoped federation.

**Acceptance** — Check the scheduled pod's node pool and service account, then reconcile the IAM principal or impersonation binding. Verify the fixture job acts as the expected identity in its resource audit record.

[Control reference](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/workload-identity) · reviewed 2026-12-11.

## CV-032 · GCP / Cloud Audit Logs — Data access audit coverage unverified

**Evidence to collect** (Telemetry) — Cloud Storage DATA_READ configuration, inherited audit settings, exemptions, log routing and retention.

Cloud Storage object reads require suitable Data Access coverage. Public grants, principal exemptions and routing can each leave gaps in a central search.

**Change** — Enable required audit categories and verify benign events.

**Acceptance** — For an authenticated private test object, match the owner's read to a DATA_READ event and its sink destination. Document any exempt principals and separately account for public-object access.

[Control reference](https://docs.cloud.google.com/storage/docs/audit-logging) · reviewed 2026-12-11.

## CV-033 · Kubernetes / API RBAC — Unreviewed broad cluster grants

**Evidence to collect** (Identity) — ClusterRoleBinding/RoleBinding subject, role verbs and resource scope.

A ClusterRole bound by RoleBinding has namespace scope for namespaced resources. A ClusterRoleBinding can extend the same grant across the cluster.

**Change** — Narrow authorized role assignments and retest expected permissions.

**Acceptance** — Compare subjects, binding kind, verbs and resources. Have the platform owner review the authorization result for the workload's required action and the same action outside its namespace.

[Control reference](https://kubernetes.io/docs/concepts/security/rbac-good-practices/) · reviewed 2026-12-11.

## CV-034 · Kubernetes / Pod Security — Privileged workload without approval

**Evidence to collect** (Workload) — Pod security context, admission policy and documented exemption.

A privileged pod can run despite a namespace carrying a warn or audit label. Enforce mode and exemptions determine admission for future pods.

**Change** — Remove unnecessary privileges or isolate approved exception.

**Acceptance** — Review namespace mode, version and exemptions. Compare the admission decision for a representative spec with the running pod inventory, including pods created before the label changed. Record the enforce, audit and warn labels. Compare admission of an approved fixture with rejection of an unapproved privileged pod under the enforced policy.

[Control reference](https://kubernetes.io/docs/concepts/security/pod-security-admission/) · reviewed 2026-12-11.

## CV-035 · Kubernetes / NetworkPolicy — Namespace isolation not enforced

**Evidence to collect** (Network) — CNI capability, policy selectors and approved connectivity matrix.

Creating a NetworkPolicy resource alone cannot isolate pods. The network plugin must enforce policy and source egress plus destination ingress must both allow the intended connection.

**Change** — Implement tested least-access policies with enforcing CNI.

**Acceptance** — Review namespace and pod selectors in both directions. Compare the application's approved dependency and an excluded peer against the connectivity matrix after rollout, including DNS.

[Control reference](https://kubernetes.io/docs/concepts/services-networking/network-policies/) · reviewed 2026-12-11.

## CV-036 · Kubernetes / Registry — Mutable image reference without provenance

**Evidence to collect** (Supply chain) — Image digest, registry ownership, signatures and deployed digest.

A mutable tag can resolve to different images on different nodes or at different deployments. A digest establishes identity while provenance binds it to a trusted build.

**Change** — Pin verified artifact and enforce approved provenance.

**Acceptance** — Compare the deployed imageID with the approved artifact, accounting for platform-specific manifests in a multi-architecture image. Verify provenance against the expected builder for that digest.

[Control reference](https://kubernetes.io/docs/concepts/containers/images/) · reviewed 2026-12-11.

## CV-037 · DevSecOps / GitHub Actions — Untrusted build and deployment share identity

**Evidence to collect** (Supply chain) — Workflow event trust, job permissions, runner separation and environment approvals.

Giving a general build job the same cloud identity as production deployment extends release authority to a larger set of workflow runs.

**Change** — Separate build/deploy identity and protect deployment environment.

**Acceptance** — Compare the deployment job's OIDC audience and subject with the provider trust policy. Verify one approved release and confirm the build job has no matching deployment grant.

[Control reference](https://docs.github.com/en/actions/concepts/security/openid-connect) · reviewed 2026-12-11.

## CV-038 · DevSecOps / Terraform — State protection not established

**Evidence to collect** (Data) — Backend access, encryption, versioning and audit metadata; never export real state.

Sensitive output masking affects display. State snapshots and historical backend versions can still contain the value.

**Change** — Use protected remote backend, scoped access and retention.

**Acceptance** — Review backend read access, encryption and retention for current and historical state. Use an empty test workspace to verify access boundaries without opening production state.

[Control reference](https://developer.hashicorp.com/terraform/language/state/sensitive-data) · reviewed 2026-12-11.

## CV-039 · DevSecOps / Secrets — Potential committed credential

**Evidence to collect** (Identity) — Redacted scanner finding, owner and validity through authorized internal procedure.

A secret-scanning alert identifies a candidate credential. Removing the text from the latest commit leaves credential validity and historical copies unresolved.

**Change** — Coordinate revocation/rotation and investigate history; do not expose value.

**Acceptance** — Record the issuer-side rotation or revocation event and dependent workload health. Review the exposure window using redacted identifiers and close the alert with its disposition.

[Control reference](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) · reviewed 2026-12-11.

## CV-040 · Application / API — Tenant authorization unverified

**Evidence to collect** (Application) — Approved synthetic tenant fixture and resource ownership expectation.

A caller may authenticate correctly while receiving another tenant's record if the application omits object-level authorization.

**Change** — Enforce server-side object authorization and retest cross-tenant denial in lab.

**Acceptance** — Run the included localhost integration exercise. Compare the owner read, cross-tenant denial and missing-object response, then check that the audit contains status and omits record contents.

[Control reference](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/) · reviewed 2026-12-11.

## CV-041 · Application / API — Unrestricted request volume

**Evidence to collect** (Application) — Quota policy, normal workload baseline and approved resilience tests.

A per-request rate limit may leave a costly batch operation effectively unbounded. Select a unit the service owner can relate to spend or capacity.

**Change** — Apply suitable rate limits and business-aware quotas.

**Acceptance** — Using a stubbed downstream dependency and a small synthetic quota, compare the last permitted unit and first rejected unit. Verify ordinary use recovers at reset and no paid operation ran.

[Control reference](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/) · reviewed 2026-12-11.

## CV-042 · AI / Model endpoint — Model invocation entitlement unreviewed

**Evidence to collect** (Identity) — Endpoint owner, caller scope, auth and model usage logs.

Permission to invoke one approved model may also cover other models or inference profiles depending on the grant's resource scope.

**Change** — Restrict invocation to approved identity and scope.

**Acceptance** — Compare the exact inference actions and resources against the application's approved model or profile. Validate the policy decision for one required and one excluded resource and retain the scoped policy revision.

[Control reference](https://docs.aws.amazon.com/bedrock/latest/userguide/security_iam_id-based-policy-examples.html) · reviewed 2026-12-11.

## CV-043 · AI / Model billing — Anomalous consumption monitoring absent

**Evidence to collect** (Telemetry) — Baseline, billing owner, usage telemetry and alert routing.

An anomaly notification can arrive after spend has accrued. Its threshold and delivery delay determine when the response owner learns about an unusual workload.

**Change** — Alert on abnormal usage, review quotas and response ownership.

**Acceptance** — Replay a fictional usage spike and a planned batch job through the team's response procedure. Confirm the recipient, billing scope, escalation time and authority to constrain future consumption.

[Control reference](https://docs.aws.amazon.com/cost-management/latest/userguide/manage-ad.html) · reviewed 2026-12-11.
