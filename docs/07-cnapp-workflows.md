# CNAPP operations and technical interview field guide

Reviewed against selected official vendor documentation on **10 December 2026**. This chapter is a learning aid, not a guarantee of exact console labels, product entitlement, or current tenant configuration. Refer to your tenant release and documentation. The [interactive portal](index.html) is an independent educational simulation.

## 1. Architecture and ownership

| Capability | Question it answers | Evidence |
|---|---|---|
| CSPM | Is a cloud setting inconsistent with policy? | Resource configuration, policy version, collection time |
| CIEM / identity posture | Who can access or administer a resource? | Effective permissions, inheritance, trust, conditions, usage |
| CWPP | What is vulnerable or behaving anomalously in a workload? | Package scan, image metadata, runtime telemetry, agent coverage |
| KSPM | Is a Kubernetes environment securely configured? | API settings, RBAC, admission, workload security, audit |
| DSPM | Where is sensitive data and what exposure exists? | Classification, access metadata, data inventory, ownership |
| ASPM | How does code/build risk relate to deployed assets? | Repository, build, artifact, deployment and remediation links |
| AI-SPM | Where are AI assets, and what configuration and trust risks exist? | Model/service inventory, access, data paths, network and logs |
| CDR | Is suspicious cloud activity occurring and how should it be handled? | Identity events, cloud audit, workload signals, case timeline |

An integrated CNAPP correlates these signals; not every feature is included in every product or subscription. A posture alert is not necessarily a confirmed incident.

## 2. Prisma Cloud Enterprise — onboarding and governance
Start with an approved inventory of cloud accounts, regions, organizations and resource owners. For AWS, review the vendor-provided onboarding template, role trust, temporary STS access, external ID where required and the permissions granted to the integration. For Azure and GCP, follow the current provider-specific integration instructions and verify scope, required grants and identity type. Never reuse production credentials in a training simulator.

Troubleshooting sequence:
1. Check the account ID, cloud environment, connector status, licensing and configured scope.
2. Distinguish authentication/trust failure from authorization failure. Successful role assumption does not imply all read APIs are allowed.
3. Check ingestion timestamps, region/service coverage and errors; compare against provider inventory.
4. Use the minimum approved permission changes and repeat the collection; record gaps.
5. Investigate a relevant posture policy, verify evidence and confirm the alert lifecycle after remediation.

Attack-path policies: the official Enterprise guide describes **Alerts > Overview**, filtering by **Policy Type: Attack Path**, then opening the alert count and alert ID. Inspect the associated relationships and policy evidence. A graph is a risk hypothesis until prerequisites and permissions are validated. For policy creation and automatic enablement, consult the tenant-specific guide.

RQL is Prisma Cloud's query language. Investigate > Search supports RQL queries, including application queries. The portal's CNAPP console uses simple field filters. The [research studio](research-studio.html) adds a local RQL subset and an XQL pipeline interpreter. Verify the syntax and dataset fields in the licensed product before using a training example there.

## 3. Prisma Cloud Compute — workload security
A Compute deployment includes Console management and supported workload protection components, depending on edition and deployment. Distinguish image/registry assessment, agentless snapshot-based scanning, Defender-based workload visibility and runtime protection. Agentless results alone do not demonstrate live runtime telemetry.
- **Missing Defender events:** verify deployment, health, Console connectivity, supported platform and scope; then verify approved benign telemetry.
- **Image vulnerability:** inspect image digest, affected package, running deployment, fix availability, workload reachability and exceptions; rebuild/redeploy and rescan.
- **WAAS:** validate application discovery and endpoint scope; observe normal test traffic, tune policy, and coordinate approved enforcement and rollback. See the versioned WAAS deployment reference.
- **Kubernetes:** compare cluster access and admission, identity, pod privileges, network-policy enforcement and audit logging. Review coverage gaps, not just scan counts.

## 4. Cortex Cloud — posture, application and runtime context
The selected Cortex documentation describes posture management, configuration assessment, compliance, vulnerability management, attack path analysis and code-to-cloud remediation. Release highlights also discuss identity, data and AI security coverage. Features, views and dataset names are edition/release-dependent.
- Inventory: confirm asset sources and freshness, correlate cloud and application identities.
- Exposure: review reachable services, identity permissions, data classification, vulnerabilities and owner.
- Identity/XQL: use official identity investigation examples, check dataset availability and query fields in the actual tenant. XQL is distinct from RQL; never treat the academy's simplified DSL as either.
- Application security: map a source finding to its build, artifact and deployed workload. Coordinate secret triage, credential rotation, build gates and verification without exposing values.
- AI posture: inventory model endpoints, workloads, data paths and permissions; review exposure and logging. AI security also includes application-level risks, which are separate from infrastructure posture.
- Runtime response: preserve event evidence, validate affected identity and resource, scope impact, coordinate containment and verify recovery. A simulated case does not represent a real Cortex case action.

## 5. PCI DSS and CIS evidence
Use the official PCI SSC document library for the applicable PCI DSS version (this training covers 4.0.1). Establish CDE boundaries, segmentation, applicability, service-provider responsibility, testing and evidence ownership. Review requirement families 1–12; this training tracker covers selected themes, not every requirement. CIS benchmarks are technology- and version-specific. Record the target service, benchmark version, profile and any documented exceptions in the assessment file. A CNAPP dashboard does not certify PCI compliance or replace independent assessment.

## 6. Resident engineer workflow
| Phase | Deliverable | Acceptance |
|---|---|---|
| Design | Provider scope, connector permissions, architecture and logging | Security and platform owners approve |
| Pilot | Representative accounts and workloads | Inventory reconciled and gaps documented |
| Policy | Approved policy set, severity/exception logic | Noise and ownership reviewed |
| Integration | Ticketing/SIEM/API workflow and access control | Test events routed, deduplicated and traceable |
| Operations | Coverage, freshness, overdue risk, incident workflow | Owners and escalation paths agreed |
| Retest | Remediation evidence and repeat collection | Risk state and service behavior verified |

Interview answer structure: **context → observed evidence → investigation → remediation → retest → limitations**. Explicitly distinguish hands-on licensed tenant experience from independent simulator practice.

## 7. Practice
The portal includes six diagnostic drills, four logical exposure models, synthetic inventory filtering, a simplified query workbench, compliance tracking and ten interview questions. State changes are local only. Use existing labs for evidence and report preparation. No cloud account, vendor API, agent or enforcement component is deployed by this repository.

## Sources

The Prisma links below pin the guide text to its July 2026 repository snapshot. Verify navigation and entitlement against the edition deployed in your tenant.

- [Prisma Enterprise attack path policies](https://github.com/hlxsites/prisma-cloud-docs/blob/7b50d6a8cf1e3caa64406a81cc06f95a97eee063/docs/en/enterprise-edition/content-collections/governance/attack-path-policies.adoc)
- [Prisma Enterprise application queries](https://github.com/hlxsites/prisma-cloud-docs/blob/7b50d6a8cf1e3caa64406a81cc06f95a97eee063/docs/en/enterprise-edition/content-collections/search-and-investigate/application-queries/application-queries.adoc)
- [Prisma Compute WAAS v31](https://github.com/hlxsites/prisma-cloud-docs/blob/7b50d6a8cf1e3caa64406a81cc06f95a97eee063/docs/en/compute-edition/31/admin-guide/waas/deploy-waas/deploy-waas.adoc)
- [Cortex posture management](https://docs-cortex.paloaltonetworks.com/r/Cortex-CLOUD/Cortex-Cloud-Posture-Management-Documentation/What-is-Cortex-Cloud-Posture-Management?contentId=AXVNf2Q_7OI2iPjUluOvZA)
- [Cortex identity XQL investigations](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/cortex-cloud-identity-security/perform-advanced-identity-security-investigations-using-xql)
- [Cortex release highlights](https://docs-cortex.paloaltonetworks.com/r/Cortex-CLOUD/Cortex-Cloud-Posture-Management-Release-Notes/Release-Highlights?contentId=Y7~b5ktuIx2TR9MKSmuvIA)
- [CIS December 2026 updates](https://www.cisecurity.org/insights/blog/cis-benchmarks-december-2026-update)
- [PCI SSC document library](https://www.pcisecuritystandards.org/document_library/)
