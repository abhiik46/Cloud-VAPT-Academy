# Service-by-service practical workbook

These are offline, deterministic assessment drills. No internet targets, live credentials, cloud API or exploitation. For each drill: review the supplied weak fixture, explain evidence required, identify owner and scope, select remediation, compare the fixed fixture and document why this is not a live retest. Unknown field = indeterminate. Run `python3 industrial/check.py` from repository root for automated validation.

## LAB-001 — AWS / IAM
**Objective:** Persistent workload access key.

1. Find `CV-001` in [catalog.json](catalog.json). Inspect `persistentKey` in weak and fixed fixture: `true` vs `false`.
2. Record evidence needed: Key metadata, creation date, last-used coverage and owning workload; never export key material.
3. Propose: Migrate supported workloads to temporary role credentials; revoke obsolete keys after owner approval.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html).

## LAB-002 — AWS / IAM
**Objective:** Excessive role policy.

1. Find `CV-002` in [catalog.json](catalog.json). Inspect `broadRole` in weak and fixed fixture: `true` vs `false`.
2. Record evidence needed: Exact principal/action/resource, identity policy, boundary and explicit denies.
3. Propose: Narrow approved actions/resources and preserve boundaries.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html).

## LAB-003 — AWS / Organizations
**Objective:** Missing organizational guardrail.

1. Find `CV-003` in [catalog.json](catalog.json). Inspect `guardrail` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Effective SCP/RCP at account hierarchy; applicability and exemptions.
3. Propose: Implement tested organization controls with rollback and exempt required service operations.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html).

## LAB-004 — AWS / EC2
**Objective:** Unnecessary public administrative ingress.

1. Find `CV-004` in [catalog.json](catalog.json). Inspect `publicAdmin` in weak and fixed fixture: `true` vs `false`.
2. Record evidence needed: Security groups, subnet routes, listener and approved admin path.
3. Propose: Restrict administrative ports to approved private access.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.aws.amazon.com/security/).

## LAB-005 — AWS / EC2
**Objective:** IMDSv1 permitted.

1. Find `CV-005` in [catalog.json](catalog.json). Inspect `imdsV2Required` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Instance metadata options and application compatibility; no credential retrieval.
3. Propose: Require IMDSv2 after compatibility validation.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.aws.amazon.com/security/).

## LAB-006 — AWS / S3
**Objective:** Public-access guardrails disabled.

1. Find `CV-006` in [catalog.json](catalog.json). Inspect `publicBlock` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Account/bucket block public access and applicable policy; intended public purpose.
3. Propose: Enable appropriate public access prevention and narrow grants.
4. Compare organization/account/bucket controls and the intended consumer. A missing bucket-local block is not proof of public access if a stricter applicable control is already effective. For the retest, require a policy review plus denial of anonymous read against a synthetic object; confirm the designated private reader still works. Preserve separate proof of access-point scope when applicable.
5. Submit a finding using [template](../templates/finding.md); source: [provider guidance](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html).

## LAB-007 — AWS / S3
**Objective:** Missing object access telemetry.

1. Find `CV-007` in [catalog.json](catalog.json). Inspect `dataEvents` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Trail data event selectors, bucket scope, retention and protected delivery.
3. Propose: Enable appropriate data events and verify benign fixture event.
4. Record an approved test object's bucket/key, UTC timestamp, and synthetic reader. After scoping the data-event selector, look for the new GetObject record in the configured destination, with matching bucket, principal and time. A missing historical event remains indeterminate; enabling the selector does not reconstruct old reads.
5. Submit a finding using [template](../templates/finding.md); source: [provider guidance](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html).

## LAB-008 — AWS / RDS
**Objective:** Public database configuration.

1. Find `CV-008` in [catalog.json](catalog.json). Inspect `publicDb` in weak and fixed fixture: `true` vs `false`.
2. Record evidence needed: Public accessibility, subnet group, SG and client requirements.
3. Propose: Move administration to approved private path; validate application connectivity.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.aws.amazon.com/security/).

## LAB-009 — AWS / Lambda
**Objective:** Excessive execution-role scope.

1. Find `CV-009` in [catalog.json](catalog.json). Inspect `broadRole` in weak and fixed fixture: `true` vs `false`.
2. Record evidence needed: Execution role policy, dependency/resource inventory and owner.
3. Propose: Use workload-specific roles and exact grants.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html).

## LAB-010 — AWS / KMS
**Objective:** Key policy review gap.

1. Find `CV-010` in [catalog.json](catalog.json). Inspect `keyReview` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Key policy, grants and key administrators; no key material.
3. Propose: Separate key administration/use and narrow grants.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.aws.amazon.com/security/).

## LAB-011 — AWS / EKS
**Objective:** Cluster API unrestricted by network policy.

1. Find `CV-011` in [catalog.json](catalog.json). Inspect `apiRestricted` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Endpoint configuration, public CIDRs and RBAC; public does not imply anonymous.
3. Propose: Restrict authorized API sources; maintain approved admin path.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.aws.amazon.com/security/).

## LAB-012 — AWS / CloudTrail
**Objective:** Management trail coverage gap.

1. Find `CV-012` in [catalog.json](catalog.json). Inspect `multiRegionTrail` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Trail status, multi-region scope, delivery and retention.
3. Propose: Centralize protected management logging and validate delivery.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/best-practices-security.html).

## LAB-013 — Azure / Entra ID
**Objective:** Legacy human account missing MFA.

1. Find `CV-013` in [catalog.json](catalog.json). Inspect `mfa` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Sign-in policy evaluation, exclusions and emergency account design.
3. Propose: Apply appropriate phishing-resistant MFA with managed exceptions.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://learn.microsoft.com/en-us/entra/architecture/security-operations-applications).

## LAB-014 — Azure / Entra Apps
**Objective:** App-only permission exceeds purpose.

1. Find `CV-014` in [catalog.json](catalog.json). Inspect `broadAppGrant` in weak and fixed fixture: `true` vs `false`.
2. Record evidence needed: Service principal, resource API, app-role grants, owner and approval.
3. Propose: Remove unneeded API grants via approved change.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://learn.microsoft.com/en-us/entra/architecture/security-operations-applications).

## LAB-015 — Azure / RBAC
**Objective:** Standing privileged assignment.

1. Find `CV-015` in [catalog.json](catalog.json). Inspect `standingAdmin` in weak and fixed fixture: `true` vs `false`.
2. Record evidence needed: Role assignment scope, eligibility and activation record.
3. Propose: Use time-limited approved privilege where suitable.
4. For a standard administrator, compare effective direct and inherited assignments before and after migrating to an eligible role. Require evidence of activation controls, a performed approved activation, expiry, and an audit record. Preserve documented emergency access separately; eligibility alone does not establish that an inherited standing grant disappeared.
5. Submit a finding using [template](../templates/finding.md); source: [provider guidance](https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure).

## LAB-016 — Azure / Virtual Machines
**Objective:** Internet-facing management port.

1. Find `CV-016` in [catalog.json](catalog.json). Inspect `publicAdmin` in weak and fixed fixture: `true` vs `false`.
2. Record evidence needed: NSG, public IP, route and host firewall.
3. Propose: Restrict administration to private or approved JIT access.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://learn.microsoft.com/en-us/security/benchmark/azure/).

## LAB-017 — Azure / Storage
**Objective:** Anonymous blob access permitted.

1. Find `CV-017` in [catalog.json](catalog.json). Inspect `anonymousBlob` in weak and fixed fixture: `true` vs `false`.
2. Record evidence needed: Account setting, container access level and business purpose.
3. Propose: Disable unnecessary anonymous access; verify intended client access.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://learn.microsoft.com/en-us/security/benchmark/azure/).

## LAB-018 — Azure / Storage
**Objective:** Persistent shared-key access without governance.

1. Find `CV-018` in [catalog.json](catalog.json). Inspect `sharedKeyGoverned` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Authentication method inventory, key usage and workload dependencies.
3. Propose: Migrate compatible clients to identity-based access; govern remaining exceptions.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://learn.microsoft.com/en-us/security/benchmark/azure/).

## LAB-019 — Azure / Key Vault
**Objective:** Purge protection absent.

1. Find `CV-019` in [catalog.json](catalog.json). Inspect `purgeProtection` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Recovery settings, retention, data importance and existing exceptions.
3. Propose: Enable approved recovery protection; review irreversible settings before change.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://learn.microsoft.com/en-us/security/benchmark/azure/).

## LAB-020 — Azure / SQL Database
**Objective:** Unapproved public connectivity.

1. Find `CV-020` in [catalog.json](catalog.json). Inspect `publicDb` in weak and fixed fixture: `true` vs `false`.
2. Record evidence needed: Server firewall, private endpoint, DNS and application authentication.
3. Propose: Restrict network path; test authorized applications.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://learn.microsoft.com/en-us/security/benchmark/azure/).

## LAB-021 — Azure / App Service
**Objective:** Persistent deployment credential.

1. Find `CV-021` in [catalog.json](catalog.json). Inspect `persistentKey` in weak and fixed fixture: `true` vs `false`.
2. Record evidence needed: Deployment identity type, credential policy and pipeline dependency.
3. Propose: Adopt federated/managed identity as supported.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://learn.microsoft.com/en-us/security/benchmark/azure/).

## LAB-022 — Azure / AKS
**Objective:** Unreviewed workload permissions.

1. Find `CV-022` in [catalog.json](catalog.json). Inspect `rbacReviewed` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Kubernetes RBAC, Entra integration and workload identity bindings.
3. Propose: Narrow namespace and workload permissions; verify functional access.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://learn.microsoft.com/en-us/security/benchmark/azure/).

## LAB-023 — Azure / Activity Log
**Objective:** No central log export.

1. Find `CV-023` in [catalog.json](catalog.json). Inspect `centralLogs` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Diagnostic settings, destination, retention and ownership.
3. Propose: Export selected logs to protected central destination.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://learn.microsoft.com/en-us/security/benchmark/azure/).

## LAB-024 — GCP / IAM
**Objective:** Default service account has broad basic role.

1. Find `CV-024` in [catalog.json](catalog.json). Inspect `broadRole` in weak and fixed fixture: `true` vs `false`.
2. Record evidence needed: Inherited grants, service account owner and effective permission.
3. Propose: Replace broad basic roles with scoped grants after dependency review.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.cloud.google.com/docs/security/security-best-practices-catalog/secure-enterprise-foundations).

## LAB-025 — GCP / Service Accounts
**Objective:** Unnecessary user-managed key.

1. Find `CV-025` in [catalog.json](catalog.json). Inspect `persistentKey` in weak and fixed fixture: `true` vs `false`.
2. Record evidence needed: Key metadata, workload dependencies and federation compatibility.
3. Propose: Adopt keyless federation where supported; retire old key.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.cloud.google.com/docs/security/security-best-practices-catalog/secure-enterprise-foundations).

## LAB-026 — GCP / PAB
**Objective:** Resource eligibility not established.

1. Find `CV-026` in [catalog.json](catalog.json). Inspect `boundaryReviewed` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Applicable PAB bindings, covered permission and hierarchy.
3. Propose: Define approved eligibility boundary; test supported permission evaluation.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.cloud.google.com/iam/docs/principal-access-boundary-policies).

## LAB-027 — GCP / Compute Engine
**Objective:** Public administrative firewall rule.

1. Find `CV-027` in [catalog.json](catalog.json). Inspect `publicAdmin` in weak and fixed fixture: `true` vs `false`.
2. Record evidence needed: Firewall target, routes, address and workload authentication.
3. Propose: Limit admin path to approved access.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.cloud.google.com/docs/security/security-best-practices-catalog/secure-enterprise-foundations).

## LAB-028 — GCP / Cloud Storage
**Objective:** Public access prevention absent.

1. Find `CV-028` in [catalog.json](catalog.json). Inspect `publicBlock` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Bucket and inherited organization setting; grants and intended public purpose.
3. Propose: Apply appropriate public access prevention.
4. Record whether prevention is locally enforced or inherited, then evaluate allUsers/allAuthenticatedUsers grants separately. Retest with an anonymous read of a synthetic object and an approved identity read. Inspect signed-URL ownership and expiry separately: prevention is not proof that a previously issued signed URL is unusable.
5. Submit a finding using [template](../templates/finding.md); source: [provider guidance](https://cloud.google.com/storage/docs/public-access-prevention).

## LAB-029 — GCP / Cloud Run
**Objective:** Unapproved unauthenticated service.

1. Find `CV-029` in [catalog.json](catalog.json). Inspect `unauthApproved` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Invoker policy, ingress, app authentication and intended exposure.
3. Propose: Require authorized invoker or approved compensating authentication.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.cloud.google.com/run/docs/securing/security).

## LAB-030 — GCP / Cloud SQL
**Objective:** Unapproved public database path.

1. Find `CV-030` in [catalog.json](catalog.json). Inspect `publicDb` in weak and fixed fixture: `true` vs `false`.
2. Record evidence needed: Authorized networks, public/private configuration and identity.
3. Propose: Restrict network and verify app behavior.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.cloud.google.com/docs/security/security-best-practices-catalog/secure-enterprise-foundations).

## LAB-031 — GCP / GKE
**Objective:** Workload identity coverage gap.

1. Find `CV-031` in [catalog.json](catalog.json). Inspect `workloadIdentity` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Cluster identity configuration, namespace workload bindings and grants.
3. Propose: Migrate supported workloads to scoped federation.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/security-overview).

## LAB-032 — GCP / Cloud Audit Logs
**Objective:** Data access audit coverage unverified.

1. Find `CV-032` in [catalog.json](catalog.json). Inspect `dataEvents` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Audit policy, service categories, sinks and retention.
3. Propose: Enable required audit categories and verify benign events.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.cloud.google.com/docs/security/security-best-practices-catalog/secure-enterprise-foundations).

## LAB-033 — Kubernetes / API RBAC
**Objective:** Unreviewed broad cluster grants.

1. Find `CV-033` in [catalog.json](catalog.json). Inspect `rbacReviewed` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: ClusterRoleBinding/RoleBinding subject, role verbs and resource scope.
3. Propose: Narrow authorized role assignments and retest expected permissions.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://kubernetes.io/docs/concepts/security/security-checklist/).

## LAB-034 — Kubernetes / Pod Security
**Objective:** Privileged workload without approval.

1. Find `CV-034` in [catalog.json](catalog.json). Inspect `privileged` in weak and fixed fixture: `true` vs `false`.
2. Record evidence needed: Pod security context, admission policy and documented exemption.
3. Propose: Remove unnecessary privileges or isolate approved exception.
4. Record the namespace's enforce, warn and audit labels, the selected policy level/version, and applicable exemptions. Retest in the synthetic fixture: approved deployment remains permitted, unapproved privileged pod creation is rejected in enforce mode. A warning is not a denial, and enforcing on future admission is not evidence that existing pods were removed.
5. Submit a finding using [template](../templates/finding.md); source: [provider guidance](https://kubernetes.io/docs/concepts/security/pod-security-admission/).

## LAB-035 — Kubernetes / NetworkPolicy
**Objective:** Namespace isolation not enforced.

1. Find `CV-035` in [catalog.json](catalog.json). Inspect `networkEnforced` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: CNI capability, policy selectors and approved connectivity matrix.
3. Propose: Implement tested least-access policies with enforcing CNI.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://kubernetes.io/docs/concepts/security/security-checklist/).

## LAB-036 — Kubernetes / Registry
**Objective:** Mutable image reference without provenance.

1. Find `CV-036` in [catalog.json](catalog.json). Inspect `verifiedArtifact` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Image digest, registry ownership, signatures and deployed digest.
3. Propose: Pin verified artifact and enforce approved provenance.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://slsa.dev/).

## LAB-037 — DevSecOps / GitHub Actions
**Objective:** Untrusted build and deployment share identity.

1. Find `CV-037` in [catalog.json](catalog.json). Inspect `runnerIsolated` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Workflow event trust, job permissions, runner separation and environment approvals.
3. Propose: Separate build/deploy identity and protect deployment environment.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions).

## LAB-038 — DevSecOps / Terraform
**Objective:** State protection not established.

1. Find `CV-038` in [catalog.json](catalog.json). Inspect `stateProtected` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Backend access, encryption, versioning and audit metadata; never export real state.
3. Propose: Use protected remote backend, scoped access and retention.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://slsa.dev/).

## LAB-039 — DevSecOps / Secrets
**Objective:** Potential committed credential.

1. Find `CV-039` in [catalog.json](catalog.json). Inspect `secretReviewed` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Redacted scanner finding, owner and validity through authorized internal procedure.
3. Propose: Coordinate revocation/rotation and investigate history; do not expose value.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions).

## LAB-040 — Application / API
**Objective:** Tenant authorization unverified.

1. Find `CV-040` in [catalog.json](catalog.json). Inspect `tenantIsolation` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Approved synthetic tenant fixture and resource ownership expectation.
3. Propose: Enforce server-side object authorization and retest cross-tenant denial in lab.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://owasp.org/API-Security/).

## LAB-041 — Application / API
**Objective:** Unrestricted request volume.

1. Find `CV-041` in [catalog.json](catalog.json). Inspect `rateLimit` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Quota policy, normal workload baseline and approved resilience tests.
3. Propose: Apply suitable rate limits and business-aware quotas.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://owasp.org/API-Security/).

## LAB-042 — AI / Model endpoint
**Objective:** Model invocation entitlement unreviewed.

1. Find `CV-042` in [catalog.json](catalog.json). Inspect `invokerReviewed` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Endpoint owner, caller scope, auth and model usage logs.
3. Propose: Restrict invocation to approved identity and scope.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://cloud.google.com/security/resources/ai-risk-and-resilience-2026).

## LAB-043 — AI / Model billing
**Objective:** Anomalous consumption monitoring absent.

1. Find `CV-043` in [catalog.json](catalog.json). Inspect `usageAlerts` in weak and fixed fixture: `false` vs `true`.
2. Record evidence needed: Baseline, billing owner, usage telemetry and alert routing.
3. Propose: Alert on abnormal usage, review quotas and response ownership.
4. Compare fixture state; explain business dependency and missing evidence. Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.
5. Submit a finding using [template](../templates/finding.md); source: [guidance](https://cloud.google.com/security/resources/ai-risk-and-resilience-2026).
