# How a CNAPP engineer verifies coverage and closes findings

Reviewed 2026-12-11. Prisma Enterprise, Compute and Cortex Cloud are distinct tracks; navigation and available features depend on edition, release, licensing and configuration.

## 1. Deployment architecture and acceptance

A connected status establishes neither asset coverage nor detection coverage. Design four independent data flows:

```mermaid
flowchart LR
  A[Cloud management APIs] --> B[Configuration and identity ingestion]
  C[Cloud audit logs] --> D[Activity analytics]
  E[Image registry and snapshots] --> F[Vulnerability inventory]
  G[Runtime sensors] --> H[Workload events]
  B --> I[Risk correlation]
  D --> I
  F --> I
  H --> I
  I --> J[Owner and ticket]
  J --> K[Retest and closure]
```

Create a source register per account/region/service: expected asset count from provider inventory, connector identity, granted permissions, entitlement, ingestion timestamp, missing APIs, known exclusions and owner. Record duplicate/ephemeral identifiers and compare counts at equivalent times. A useful coverage denominator is the independently reconciled in-scope estate, not the number the CNAPP already sees.

| Acceptance test | Evidence | Failure interpretation |
|---|---|---|
| Connector authentication | Successful approved trust/token transaction | If absent, investigate issuer, trust, credentials, tenant/account |
| API authorization | Supported resource-list API result | If denied, check grant, scope, explicit deny, condition |
| Discovery | Known synthetic canary asset appears | If absent, check region, ingestion cycle, service support |
| Rule evaluation | Approved known noncompliant fixture raises expected policy | If absent, check policy status, scope, refresh and prerequisites |
| Runtime coverage | Known benign event from supported test workload | If absent, check sensor deployment, health, policy and telemetry |
| Ticket integration | Test alert mapped once to correct owner | If absent, check integration authorization, mapping and delivery errors |
| Retest | Fixed synthetic asset observed and alert state explained | If stale, check timestamps and policy reevaluation |

No customer environment was used to validate this table. Define time thresholds with the client based on documented ingestion cadence and business requirements.

### Work the denominator before accepting the connector

At 12:00 UTC the provider export contains 100 active, in-scope resource IDs. The connector returns 87 rows. Three are duplicate observations, two belong to deleted assets outside the snapshot and 82 match distinct active IDs. **Inventory coverage is 82/100.** Preserve the five excluded rows with their reasons.

At 12:30 the dashboard shows 80 findings instead of 110. A service owner claims 30 fixes. Check these three joins before accepting the number.

| Compare by stable resource and policy ID | Result in this fixture | Ticket decision |
|---|---|---|
| Fresh, in-scope observation after the change with the same policy enabled | 12 assets now meet the control | Close the 12 with an owner-approved functional check |
| Resource absent after connector scope changed | 10 assets have no new observations | Reopen collection and keep the last risk state |
| Policy excluded in the new snapshot | 8 assets were skipped | Review the exception and expiry with the policy owner |

The 30 disappearing alerts account for 12 verified changes and 18 unresolved checks. Carry both counts into the review. The 18 unverified results in this later snapshot and the 18 missing IDs at 12:00 are independent counts. Only an ID-level join could show overlap.

Practice the same decision with [two local inventory exports](../labs/01-offline-assessment.md). Reconcile a missing asset, a missing field and a newly flagged control before reporting how many fixes the team can claim.

## 2. Prisma Enterprise: why attack-path alerts may be absent

The official attack-path documentation describes default policies backed by component rules. Some rely on CIEM subscription. Check severity auto-enable settings, policy status, constituent rule status, and alert rule scope. Under Governance, filter by attack-path policy and its component rule label; inspect whether the necessary policies are enabled. Open the evidence in the alert overview and graph view. [P1]

Example diagnostic case:
- Provider inventory has 100 in-scope compute assets, CNAPP sees 82 after reconciliation.
- 12 of 18 missing assets belong to one region outside connector scope.
- 6 have a failed collection permission. Fix scope and permission separately.
- An attack-path policy is enabled, but one required component rule is disabled.
- A ticket exists for the individual vulnerability, not the correlated path.

Do not treat the 82% coverage as the vulnerability remediation rate. Restore collection under approved change, verify the component rules and entitlement, and validate the correlation. A single matching component does not satisfy a multi-condition policy. Avoid enabling automatic remediation without change control.

### Investigation language
Prisma's RQL application query surface is documented under Investigate > Search, including the application where clause. [P2] The portal's old field-value DSL is not RQL. Learn the native grammar in the official docs and validate example fields against the tenant schema. This handbook does not claim licensed tenant execution.

## 3. Cortex Cloud: XQL identity posture workflow

The published administrator guide describes Investigation & Response > Search > XQL Search. Its identity datasets include permission records with last-use information, asset inventory, issues and findings. [C1]

| Dataset | Use | Limitation |
|---|---|---|
| ciem_permissions_with_last_access | Identity grant and activity context | Missing last-use evidence is not equivalent to unused |
| asset_inventory | Asset identity, context and ownership | May be stale or incomplete |
| issues | Aggregated risk context | Confirm underlying evidence |
| findings | Individual observations | Not every finding proves impact |

Illustrative query using documented dataset and field identifiers, adapted for this chapter:

```text
dataset = ciem_permissions_with_last_access
| filter last_access_time != null
| fields source_cloud_resource_name, action_name, last_access_time
| limit 25
```

Purpose: inspect records with populated last-use timestamps. It is not a complete least-privilege assessment or a validated tenant query. Check data permissions, actual schema, time scope and freshness. To investigate a stale grant, establish observation window and coverage, check periodic/DR workloads, obtain owner approval, then narrow permissions through change control. A null last-use timestamp requires investigation rather than automatic removal. A useful result table includes principal, permission, resource, grant source, last use, owner and coverage caveat.

For APIs, the vendor describes an XQL start-query operation requiring appropriate Cortex licensing and authentication. [C2] An enterprise integration should use approved least-privilege API credentials stored in a vault, handle asynchronous results, timeouts, retries and pagination, and retain only redacted evidence. Never put a token in the repository.

## 4. Compute: agentless and runtime coverage

Treat these as separate questions: which images/hosts were assessed, which running workloads are monitored, which policy applies, and which actions are in prevention versus observation mode? Snapshot assessment alone cannot establish that a runtime event occurred. Compare image digest against deployed workload, record scan time and package version, evaluate fix availability, then verify deployment and rescan.

WAAS version-31 deployment guidance describes staged rollout, selection of resources and use of API specifications where available. [P3] In an authorized test environment, first verify endpoint inventory and policy scope; baseline benign requests and false positives; approve a small controlled rollout; maintain rollback and monitor service health. Avoid equating a successful image scan with protected HTTP traffic.

## 5. Operational handover

Example 10,000-asset implementation: reconcile accounts and workloads first, pilot representative services, document ingestion errors and exceptions, tune policies with owners, integrate ticketing, then expand. Use a stable asset key (provider + account + region or global scope + provider resource ID), policy ID and normalized observation identifier to deduplicate tickets. Do not merge distinct risks merely because asset names match.

Report coverage, observation freshness, verified risk, unresolved owner and SLA age independently. Separate accepted risk from false positive; require expiry and accountable approval. Retest after the applicable collection cycle and record whether the asset disappeared, control changed, policy was disabled, or risk actually resolved.

## References

P1–P3 link to the versioned documentation source. The Compute example uses edition 31.

- P1 [Prisma attack path policies](https://github.com/hlxsites/prisma-cloud-docs/blob/7b50d6a8cf1e3caa64406a81cc06f95a97eee063/docs/en/enterprise-edition/content-collections/governance/attack-path-policies.adoc)
- P2 [Prisma application queries](https://github.com/hlxsites/prisma-cloud-docs/blob/7b50d6a8cf1e3caa64406a81cc06f95a97eee063/docs/en/enterprise-edition/content-collections/search-and-investigate/application-queries/application-queries.adoc)
- P3 [Compute WAAS deployment, v31](https://github.com/hlxsites/prisma-cloud-docs/blob/7b50d6a8cf1e3caa64406a81cc06f95a97eee063/docs/en/compute-edition/31/admin-guide/waas/deploy-waas/deploy-waas.adoc)
- C1 [Cortex identity XQL investigations, published 16 June 2026](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/cortex-cloud-identity-security/perform-advanced-identity-security-investigations-using-xql)
- C2 [Start an XQL query API](https://docs-cortex.paloaltonetworks.com/r/Cortex-Cloud-Platform-APIs/Start-an-XQL-query?contentId=4dQH4yEOBrmNYQVI4OKeew)
