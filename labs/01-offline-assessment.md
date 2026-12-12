# Lab 01 — Which tickets can leave the queue?

The payments lead sees six flags on Monday and three on Friday. She wants to report that the team fixed half the backlog. You have the two fictional JSON exports and 60–90 minutes to prepare a defensible answer. Use Python 3 from the repository root. No account, packages or network access are required.

## First pass

Read [Monday’s inventory](fixtures/inventory.json). Assign each asset to an owner. For each check below, record true, false or unknown **before** running the script.

| Rule | A review flag means | Evidence needed before making a stronger claim |
|---|---|---|
| `admin` | Both `public` and `admin_ingress` are true | Approved management path and the relevant route, listener and access policy |
| `identity` | `broad_identity` is true | Effective grants, limiting policies and actions required by this workload |
| `data` | `public` and `sensitive_data` are true | Protected object, caller and access decision. A public application may require authentication |
| `audit` | `audit_logs` is false | Required events, capture scope, destination and delivery time |

```bash
python3 labs/analyze_inventory.py labs/fixtures/inventory.json
```

The current model requires a JSON Boolean for every input to an individual rule. Missing keys, `null`, strings such as `"false"` and numbers leave that rule indeterminate. Other rules on the same asset can still produce useful results.

## Retest

Compare [Friday’s export](fixtures/retest.json) with Monday’s. Count matched assets, usable checks and the disposition of each original flag. Look for a new issue on an asset that had no flags on Monday.

```bash
python3 labs/analyze_inventory.py labs/fixtures/inventory.json --compare labs/fixtures/retest.json
```

Add `--json` for structured results. Each row carries the original and current flag states, plus a separate indicator for a missing asset. Two known non-matches produce no change row. Within this fixture, provider and ID uniquely identify an asset. The script rejects duplicate keys. Real inventories need stable identifiers scoped to the relevant tenant, account and region. See the [connector reconciliation exercise](../research/03-cnapp-investigation.md#work-the-denominator-before-accepting-the-connector).

<details>
<summary>Check your ledger and the change request</summary>

Three of four assets returned. The three matched records support 11 of the 16 baseline checks. One audit field is null and one absent asset accounts for four more unavailable checks.

| Original ticket | Friday result | Decision for the owner |
|---|---|---|
| AWS web · admin | `retest_candidate` | Platform changed the ingress flag. Attach the management-path review and verify that the approved admin route still works |
| AWS web · identity | `still_flagged` | Platform must still explain the broad grant |
| Azure app · identity | `retest_candidate` | Payments should supply the revised grant and evidence that the close job succeeded |
| Azure app · data | `still_flagged` | Payments should confirm authentication and the caller’s object scope |
| Azure app · audit | `unverified` | A null field leaves logging unresolved. Ask for the delivered event |
| GCP bucket · data | `unverified` | Analytics should reconcile the missing bucket against the authoritative inventory |

The three other checks on the missing bucket were previously clear. They appear as `coverage_gap`. The GCP API now raises an audit `new_flag`. Six original tickets therefore become **two retest candidates, two persistent flags and two unresolved tickets**. Friday’s three visible flags include the new issue. The exports alone establish no completed production fixes.

</details>

## Challenge the result

In a local copy of Friday’s export, change `aws-web-01.admin_ingress` from `false` to `"false"`. Predict the change in coverage, then rerun the comparison. Usable checks fall to 10. One retest candidate moves to `unverified`. An asset that first appears on Friday contributes no checks to Monday’s denominator. Its flags are `first_observation` and its clear checks are `first_nonmatch`.

Submit three [finding records](../templates/finding.md), a coverage table and one proposed exception with owner, rationale and expiry. Explain which evidence would change your decision. Use [the capstone](04-capstone.md) to turn the ledger into a management summary.
