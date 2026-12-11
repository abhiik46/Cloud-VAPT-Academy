# Cloud vulnerability and control encyclopedia

43 curated control conditions. Misconfigurations are not CVEs. This index covers configuration, identity, data, network, workload and telemetry; it is not an exhaustive catalog of cloud products. Every record has a synthetic fixture and a source. A field match is a training observation, not proof of exploitation.

## CV-001 · AWS / IAM — Persistent workload access key

**Domain:** Identity. **Evidence:** Key metadata, creation date, last-used coverage and owning workload; never export key material.

**Remediation:** Migrate supported workloads to temporary role credentials; revoke obsolete keys after owner approval.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-002 · AWS / IAM — Excessive role policy

**Domain:** Identity. **Evidence:** Exact principal/action/resource, identity policy, boundary and explicit denies.

**Remediation:** Narrow approved actions/resources and preserve boundaries.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-003 · AWS / Organizations — Missing organizational guardrail

**Domain:** Governance. **Evidence:** Effective SCP/RCP at account hierarchy; applicability and exemptions.

**Remediation:** Implement tested organization controls with rollback and exempt required service operations.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-004 · AWS / EC2 — Unnecessary public administrative ingress

**Domain:** Network. **Evidence:** Security groups, subnet routes, listener and approved admin path.

**Remediation:** Restrict administrative ports to approved private access.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.aws.amazon.com/security/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-005 · AWS / EC2 — IMDSv1 permitted

**Domain:** Identity. **Evidence:** Instance metadata options and application compatibility; no credential retrieval.

**Remediation:** Require IMDSv2 after compatibility validation.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.aws.amazon.com/security/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-006 · AWS / S3 — Public-access guardrails disabled

**Domain:** Data. **Evidence:** Account/bucket block public access and applicable policy; intended public purpose.

**Remediation:** Enable appropriate public access prevention and narrow grants.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-best-practices.html) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-007 · AWS / S3 — Missing object access telemetry

**Domain:** Telemetry. **Evidence:** Trail data event selectors, bucket scope, retention and protected delivery.

**Remediation:** Enable appropriate data events and verify benign fixture event.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/best-practices-security.html) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-008 · AWS / RDS — Public database configuration

**Domain:** Network. **Evidence:** Public accessibility, subnet group, SG and client requirements.

**Remediation:** Move administration to approved private path; validate application connectivity.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.aws.amazon.com/security/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-009 · AWS / Lambda — Excessive execution-role scope

**Domain:** Identity. **Evidence:** Execution role policy, dependency/resource inventory and owner.

**Remediation:** Use workload-specific roles and exact grants.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-010 · AWS / KMS — Key policy review gap

**Domain:** Data. **Evidence:** Key policy, grants and key administrators; no key material.

**Remediation:** Separate key administration/use and narrow grants.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.aws.amazon.com/security/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-011 · AWS / EKS — Cluster API unrestricted by network policy

**Domain:** Workload. **Evidence:** Endpoint configuration, public CIDRs and RBAC; public does not imply anonymous.

**Remediation:** Restrict authorized API sources; maintain approved admin path.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.aws.amazon.com/security/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-012 · AWS / CloudTrail — Management trail coverage gap

**Domain:** Telemetry. **Evidence:** Trail status, multi-region scope, delivery and retention.

**Remediation:** Centralize protected management logging and validate delivery.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/best-practices-security.html) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-013 · Azure / Entra ID — Legacy human account missing MFA

**Domain:** Identity. **Evidence:** Sign-in policy evaluation, exclusions and emergency account design.

**Remediation:** Apply appropriate phishing-resistant MFA with managed exceptions.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://learn.microsoft.com/en-us/entra/architecture/security-operations-applications) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-014 · Azure / Entra Apps — App-only permission exceeds purpose

**Domain:** Identity. **Evidence:** Service principal, resource API, app-role grants, owner and approval.

**Remediation:** Remove unneeded API grants via approved change.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://learn.microsoft.com/en-us/entra/architecture/security-operations-applications) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-015 · Azure / RBAC — Standing privileged assignment

**Domain:** Identity. **Evidence:** Role assignment scope, eligibility and activation record.

**Remediation:** Use time-limited approved privilege where suitable.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://learn.microsoft.com/en-us/security/benchmark/azure/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-016 · Azure / Virtual Machines — Internet-facing management port

**Domain:** Network. **Evidence:** NSG, public IP, route and host firewall.

**Remediation:** Restrict administration to private or approved JIT access.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://learn.microsoft.com/en-us/security/benchmark/azure/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-017 · Azure / Storage — Anonymous blob access permitted

**Domain:** Data. **Evidence:** Account setting, container access level and business purpose.

**Remediation:** Disable unnecessary anonymous access; verify intended client access.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://learn.microsoft.com/en-us/security/benchmark/azure/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-018 · Azure / Storage — Persistent shared-key access without governance

**Domain:** Data. **Evidence:** Authentication method inventory, key usage and workload dependencies.

**Remediation:** Migrate compatible clients to identity-based access; govern remaining exceptions.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://learn.microsoft.com/en-us/security/benchmark/azure/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-019 · Azure / Key Vault — Purge protection absent

**Domain:** Data. **Evidence:** Recovery settings, retention, data importance and existing exceptions.

**Remediation:** Enable approved recovery protection; review irreversible settings before change.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://learn.microsoft.com/en-us/security/benchmark/azure/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-020 · Azure / SQL Database — Unapproved public connectivity

**Domain:** Network. **Evidence:** Server firewall, private endpoint, DNS and application authentication.

**Remediation:** Restrict network path; test authorized applications.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://learn.microsoft.com/en-us/security/benchmark/azure/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-021 · Azure / App Service — Persistent deployment credential

**Domain:** Identity. **Evidence:** Deployment identity type, credential policy and pipeline dependency.

**Remediation:** Adopt federated/managed identity as supported.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://learn.microsoft.com/en-us/security/benchmark/azure/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-022 · Azure / AKS — Unreviewed workload permissions

**Domain:** Workload. **Evidence:** Kubernetes RBAC, Entra integration and workload identity bindings.

**Remediation:** Narrow namespace and workload permissions; verify functional access.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://learn.microsoft.com/en-us/security/benchmark/azure/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-023 · Azure / Activity Log — No central log export

**Domain:** Telemetry. **Evidence:** Diagnostic settings, destination, retention and ownership.

**Remediation:** Export selected logs to protected central destination.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://learn.microsoft.com/en-us/security/benchmark/azure/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-024 · GCP / IAM — Default service account has broad basic role

**Domain:** Identity. **Evidence:** Inherited grants, service account owner and effective permission.

**Remediation:** Replace broad basic roles with scoped grants after dependency review.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.cloud.google.com/docs/security/security-best-practices-catalog/secure-enterprise-foundations) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-025 · GCP / Service Accounts — Unnecessary user-managed key

**Domain:** Identity. **Evidence:** Key metadata, workload dependencies and federation compatibility.

**Remediation:** Adopt keyless federation where supported; retire old key.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.cloud.google.com/docs/security/security-best-practices-catalog/secure-enterprise-foundations) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-026 · GCP / PAB — Resource eligibility not established

**Domain:** Governance. **Evidence:** Applicable PAB bindings, covered permission and hierarchy.

**Remediation:** Define approved eligibility boundary; test supported permission evaluation.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.cloud.google.com/iam/docs/principal-access-boundary-policies) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-027 · GCP / Compute Engine — Public administrative firewall rule

**Domain:** Network. **Evidence:** Firewall target, routes, address and workload authentication.

**Remediation:** Limit admin path to approved access.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.cloud.google.com/docs/security/security-best-practices-catalog/secure-enterprise-foundations) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-028 · GCP / Cloud Storage — Public access prevention absent

**Domain:** Data. **Evidence:** Bucket and inherited organization setting; grants and intended public purpose.

**Remediation:** Apply appropriate public access prevention.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.cloud.google.com/docs/security/security-best-practices-catalog/secure-enterprise-foundations) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-029 · GCP / Cloud Run — Unapproved unauthenticated service

**Domain:** Identity. **Evidence:** Invoker policy, ingress, app authentication and intended exposure.

**Remediation:** Require authorized invoker or approved compensating authentication.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.cloud.google.com/run/docs/securing/security) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-030 · GCP / Cloud SQL — Unapproved public database path

**Domain:** Network. **Evidence:** Authorized networks, public/private configuration and identity.

**Remediation:** Restrict network and verify app behavior.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.cloud.google.com/docs/security/security-best-practices-catalog/secure-enterprise-foundations) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-031 · GCP / GKE — Workload identity coverage gap

**Domain:** Workload. **Evidence:** Cluster identity configuration, namespace workload bindings and grants.

**Remediation:** Migrate supported workloads to scoped federation.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/security-overview) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-032 · GCP / Cloud Audit Logs — Data access audit coverage unverified

**Domain:** Telemetry. **Evidence:** Audit policy, service categories, sinks and retention.

**Remediation:** Enable required audit categories and verify benign events.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.cloud.google.com/docs/security/security-best-practices-catalog/secure-enterprise-foundations) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-033 · Kubernetes / API RBAC — Unreviewed broad cluster grants

**Domain:** Identity. **Evidence:** ClusterRoleBinding/RoleBinding subject, role verbs and resource scope.

**Remediation:** Narrow authorized role assignments and retest expected permissions.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://kubernetes.io/docs/concepts/security/security-checklist/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-034 · Kubernetes / Pod Security — Privileged workload without approval

**Domain:** Workload. **Evidence:** Pod security context, admission policy and documented exemption.

**Remediation:** Remove unnecessary privileges or isolate approved exception.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://kubernetes.io/docs/concepts/security/security-checklist/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-035 · Kubernetes / NetworkPolicy — Namespace isolation not enforced

**Domain:** Network. **Evidence:** CNI capability, policy selectors and approved connectivity matrix.

**Remediation:** Implement tested least-access policies with enforcing CNI.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://kubernetes.io/docs/concepts/security/security-checklist/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-036 · Kubernetes / Registry — Mutable image reference without provenance

**Domain:** Supply chain. **Evidence:** Image digest, registry ownership, signatures and deployed digest.

**Remediation:** Pin verified artifact and enforce approved provenance.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://slsa.dev/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-037 · DevSecOps / GitHub Actions — Untrusted build and deployment share identity

**Domain:** Supply chain. **Evidence:** Workflow event trust, job permissions, runner separation and environment approvals.

**Remediation:** Separate build/deploy identity and protect deployment environment.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-038 · DevSecOps / Terraform — State protection not established

**Domain:** Data. **Evidence:** Backend access, encryption, versioning and audit metadata; never export real state.

**Remediation:** Use protected remote backend, scoped access and retention.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://slsa.dev/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-039 · DevSecOps / Secrets — Potential committed credential

**Domain:** Identity. **Evidence:** Redacted scanner finding, owner and validity through authorized internal procedure.

**Remediation:** Coordinate revocation/rotation and investigate history; do not expose value.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-040 · Application / API — Tenant authorization unverified

**Domain:** Application. **Evidence:** Approved synthetic tenant fixture and resource ownership expectation.

**Remediation:** Enforce server-side object authorization and retest cross-tenant denial in lab.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://owasp.org/API-Security/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-041 · Application / API — Unrestricted request volume

**Domain:** Application. **Evidence:** Quota policy, normal workload baseline and approved resilience tests.

**Remediation:** Apply suitable rate limits and business-aware quotas.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://owasp.org/API-Security/) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-042 · AI / Model endpoint — Model invocation entitlement unreviewed

**Domain:** Identity. **Evidence:** Endpoint owner, caller scope, auth and model usage logs.

**Remediation:** Restrict invocation to approved identity and scope.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://cloud.google.com/security/resources/ai-risk-and-resilience-2026) (reference review 2026-12-11; broad guidance, verify service-specific settings).

## CV-043 · AI / Model billing — Anomalous consumption monitoring absent

**Domain:** Telemetry. **Evidence:** Baseline, billing owner, usage telemetry and alert routing.

**Remediation:** Alert on abnormal usage, review quotas and response ownership.

**Retest:** Repeat the same scoped metadata check after approved change; validate intended functionality and document remaining evidence gaps.

**Source:** [provider/control guidance](https://cloud.google.com/security/resources/ai-risk-and-resilience-2026) (reference review 2026-12-11; broad guidance, verify service-specific settings).
