# Investigating an object read across AWS, Azure and Google Cloud

A payments team asks whether its reporting identity read `reports/close.csv` between 09:00 and 09:10 UTC. A CNAPP alert names the storage account. The analyst must decide what the storage service recorded about that identity, object and window. All names, times and records below are fictional. The field names come from the linked provider documentation.

Open the local [decision lab](../docs/decision-lab.html) at case 9. Cases 9–11 ask you to identify the two records that justify each conclusion. [Run the academy](../PORTAL.md)

## Establish the question before searching

Record the account or project, object identifier, identity, operation, UTC interval and requested claim. A successful read by the reporting identity, a denied read by a second identity and a dashboard with zero results can all be true at once. The ticket needs a decision about the named identity.

| Provider | Evidence for the read | Scope detail that changes the conclusion |
|---|---|---|
| AWS S3 | CloudTrail S3 object data event for `GetObject` | Read selection, resource type, bucket and prefix at the time of the request |
| Azure Blob Storage | Blob service resource log for `GetBlob`, including status, object and requester when available | Diagnostic setting on the Blob service, `StorageRead` category and actual destination |
| Google Cloud Storage | Cloud Audit Logs Data Access for a private, authenticated object read | Effective `DATA_READ` configuration, principal exemptions, sink filters and access to private logs |

Sources cover the capture mechanisms and field definitions. [AWS S3 events](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudtrail-logging-s3-info.html) · [Azure Blob monitoring reference](https://learn.microsoft.com/en-us/azure/storage/blobs/monitor-blob-storage-reference) · [Cloud Storage audit logging](https://docs.cloud.google.com/storage/docs/audit-logging)

## AWS — the canary passed on a different prefix

| ID | Fictional record |
|---|---|
| A1 | Ticket specifies `s3://academy-close/reports/close.csv`, role session `close-job`, 09:00–09:10 UTC. |
| A2 | Selector effective throughout that interval includes read events for `AWS::S3::Object` with `resources.ARN StartsWith arn:aws:s3:::academy-close/canary/`. This is the only assessed trail. |
| A3 | At 09:04 the trail delivers a successful `GetObject` for `canary/health.txt`. |
| A4 | The analyst searches CloudTrail Event history and finds zero `GetObject` events. |

A1 and A2 establish a coverage gap on the assessed trail. A3 establishes delivery for a different prefix. Event history serves management events. A4 therefore adds no evidence about object reads. The correct incident disposition is **unresolved**, while the logging control has a **confirmed scope gap**. Look for an independently retained source that actually covered the window. Once coverage changes, use a benign object under the same protected prefix and retain its delivered event ID. The new test establishes coverage from the change onward. [CloudTrail data selectors](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html) · [CloudTrail Event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html)

## Azure — two requests for one blob

In this fixture the Blob service routes `StorageRead` to a resource-specific Log Analytics table. An abbreviated extract follows. Principal aliases stand in for distinct object IDs within the same tenant. The export preserves timestamps, account and object identity.

| ID | Time UTC | Principal | Operation | Object | Status | Response bytes |
|---|---|---|---|---|---:|---:|
| Z1 | 09:00 | Owner's identity inventory | Maps reporting job to object ID `oid-report` | `close.csv` belongs to the ticket | — | — |
| Z2 | 09:03 | `oid-preview` | GetBlob | reports/close.csv | 403 | 0 |
| Z3 | 09:07 | `oid-report` | GetBlob | reports/close.csv | 200 | 384 |
| Z4 | 09:09 | Subscription operator | Updated a diagnostic setting | Different storage account | — | — |

Z1 and Z3 support a narrow statement. The service returned a successful 384-byte response to the reporting identity for the specified object during the window. The records leave the identity operator's intent and subsequent use of the response unresolved. Z2 belongs to another principal. Z4 cannot explain this account's coverage.

For a resource-specific workspace with the relevant diagnostic settings, this read-only Kusto query shows the fields before narrowing to an object or principal. Adjust the account, time and resource scope to the investigation. Preserve failed requests as separate rows. Shared Key or SAS access may lack an OAuth requester object ID.

```kusto
StorageBlobLogs
| where TimeGenerated >= datetime(2026-12-10T09:00:00Z)
    and TimeGenerated < datetime(2026-12-10T09:10:00Z)
| where AccountName == "academyclose" and OperationName == "GetBlob"
| project TimeGenerated, ObjectKey, RequesterTenantId, RequesterObjectId,
          AuthenticationType, StatusCode, ResponseBodySize, _ResourceId
| order by TimeGenerated asc
```

[StorageBlobLogs field definitions](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/storagebloblogs) · [Azure Activity Log scope](https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/activity-log)

### Reproduce Z3 in the research studio

Open **Query studio → Practice with the Azure read investigation → Load storage events**. Run the starter query. Six rows match the account and operation. The extra rows in this independent practice export include a second account, the same job outside the ticket window, a canary and an unidentified caller. The compact field names and `storage_events` are local teaching data. The Kusto query above targets Azure Monitor.

Narrow the result to the requested object, caller and exact time interval. Keep the response size and evidence ID. Check how many rows appear when you include the 09:10 boundary.

<details>
<summary>Compare the query and result</summary>

```text
dataset = storage_events
| filter account = 'academyclose' and operation = 'GetBlob'
    and time >= '2026-12-10T09:00:00Z' and time < '2026-12-10T09:10:00Z'
    and object_key = 'reports/close.csv' and requester = 'oid-report'
    and status = 200
| fields evidence_id, response_bytes
```

The result is **Z3, 384**. Using `<=` includes Z9 at exactly 09:10 and counts a request from the next interval. The interpreter compares fixed-width UTC strings lexically. Normalize offset timestamps before using that assumption in another dataset. The null requester on Z8 supplies no identity match.

</details>

## Google Cloud — the reader is exempt

| ID | Fictional record |
|---|---|
| G1 | The reporting job uses the named service account `close-reader` for an authenticated read of a private object. |
| G2 | A reviewed export of **effective** audit configuration at the time has Cloud Storage `DATA_READ` enabled and exempts `close-reader` for that type. |
| G3 | A different service account reads the same private canary and its event reaches the central sink. |
| G4 | The project has recent Admin Activity records for bucket configuration changes. |

G1 and G2 identify a principal-specific collection gap. The platform owner can review the exception and alternate retained records. G3 demonstrates the pipeline for its own principal. G4 demonstrates collection of another operation class. An assessor signing off after a change needs a new, in-scope read by the intended identity, the resource and time match, and a delivered event at the required destination.

There is another boundary for public buckets. Cloud Storage documents that Cloud Audit Logs omits access granted through `allUsers` or `allAuthenticatedUsers`, even with Data Access enabled. Assess public-access evidence separately. [Data Access configuration and exemptions](https://docs.cloud.google.com/logging/docs/audit/configure-data-access) · [Cloud Storage logging restrictions](https://docs.cloud.google.com/storage/docs/audit-logging)

## What to put in the handover

Keep the source of each observation, the configuration revision effective at the incident time and the destination searched. Distinguish a missing event at generation from one lost in routing, expired under retention or invisible to the analyst. Identify which stage the evidence actually tested.

| Case | Incident disposition | Control owner and next acceptance evidence |
|---|---|---|
| AWS | Historical read unresolved | Cloud logging owner supplies scope-matched selector and a delivered read from the protected prefix |
| Azure | One successful read by the reporting identity established | Application owner reconciles the read with the approved close job and reports any remaining anomaly |
| Google Cloud | Historical read unresolved for exempt principal | IAM and logging owners review the exemption and verify a read by the named identity after the approved change |

Carry those dispositions into the [payment-platform assessment](05-assessment-casefile.md). A logging defect can receive a remediation ticket even when the underlying incident remains unresolved.
