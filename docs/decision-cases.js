globalThis.academyCases = [
  {
    "id": "AWS-01",
    "title": "S3 role-session authorization",
    "provider": "AWS",
    "source": "01-aws-authorization.md",
    "records": [
      [
        "E01",
        "Request",
        "s3:GetObject; same-account role session; fixture object"
      ],
      [
        "E02",
        "Identity",
        "Identity policy allows the requested read"
      ],
      [
        "E03",
        "Boundary",
        "Permission boundary omits requested read"
      ],
      [
        "E04",
        "Resource",
        "Bucket policy grants directly to the active role-session ARN"
      ],
      [
        "E05",
        "Restrictions",
        "No applicable explicit deny; other applicable service/organization restrictions assumed satisfied for this exercise"
      ]
    ],
    "q": "What is the IAM decision in this restricted model?",
    "choices": [
      "Implicit deny because a boundary always limits every grant",
      "Allowed under the stated direct-session grant semantics",
      "Unknown because bucket policies never grant sessions"
    ],
    "answer": 1,
    "reason": "Direct same-account resource grants to a role session have special implicit-deny semantics. This does not establish successful real object retrieval. Role ARN grants differ."
  },
  {
    "id": "AWS-02",
    "title": "Missing object telemetry",
    "provider": "AWS",
    "source": "01-aws-authorization.md",
    "records": [
      [
        "E01",
        "Configuration",
        "Management-event trail enabled"
      ],
      [
        "E02",
        "Event selector",
        "No relevant S3 object data events selected"
      ],
      [
        "E03",
        "Incident ticket",
        "No matching GetObject records in event history"
      ],
      [
        "E04",
        "Classification",
        "Restricted dataset"
      ]
    ],
    "q": "Can the analyst close a suspected object-access incident as disproven?",
    "choices": [
      "Yes; event history has no GetObject",
      "No; object access remains indeterminate from these records",
      "Yes; encryption proves objects were not read"
    ],
    "answer": 1,
    "reason": "Management event history is not object access telemetry. Record the coverage gap and seek other authorized sources; enabling collection now cannot recover the missing past."
  },
  {
    "id": "ENT-01",
    "title": "Entra permissions plane",
    "provider": "Azure",
    "source": "02-entra-gcp-identity.md",
    "records": [
      [
        "E01",
        "Azure RBAC",
        "No role assignment at subscription"
      ],
      [
        "E02",
        "Application",
        "Service principal has app-only grant to an API"
      ],
      [
        "E03",
        "API authorization",
        "Exact resource and scope have not been resolved"
      ],
      [
        "E04",
        "Conditional Access",
        "Only human-user policy reviewed"
      ]
    ],
    "q": "What is the defensible result for access to the sensitive API?",
    "choices": [
      "Denied because no Azure subscription role exists",
      "Allowed to all data because app-only grant exists",
      "Indeterminate: inspect API-specific authorization and workload policy coverage"
    ],
    "answer": 2,
    "reason": "Directory grants, Azure RBAC and API data authorization are distinct. A human-user policy does not establish app-only policy enforcement."
  },
  {
    "id": "GCP-01",
    "title": "Inherited permission and PAB",
    "provider": "GCP",
    "source": "02-entra-gcp-identity.md",
    "records": [
      [
        "E01",
        "Allow",
        "Inherited read grant covers requested resource"
      ],
      [
        "E02",
        "Deny",
        "No applicable explicit deny"
      ],
      [
        "E03",
        "Boundary",
        "Principal is subject to a PAB covering requested permission; no relevant PAB makes resource eligible"
      ],
      [
        "E04",
        "Context",
        "All relevant policies visible in this toy case"
      ]
    ],
    "q": "What does the evidence indicate?",
    "choices": [
      "Denied by resource eligibility restriction",
      "Allowed because organization grant is inherited",
      "Allowed because no deny policy exists"
    ],
    "answer": 0,
    "reason": "For a covered permission and stated PAB applicability, resource eligibility is a prerequisite, not a grant. In a live review, confirm supported permissions and all relevant bindings."
  },
  {
    "id": "PAN-01",
    "title": "Prisma attack-path coverage",
    "provider": "CNAPP",
    "source": "03-cnapp-investigation.md",
    "records": [
      [
        "E01",
        "Asset reconciliation",
        "82 of 100 independently inventoried assets discovered"
      ],
      [
        "E02",
        "Policy",
        "Attack-path policy enabled"
      ],
      [
        "E03",
        "Component rule",
        "One required component rule disabled"
      ],
      [
        "E04",
        "Alert overview",
        "Zero alerts of this type"
      ]
    ],
    "q": "What is the correct acceptance decision?",
    "choices": [
      "Pass: no attack-path alerts",
      "Fail coverage/rule acceptance; risk state not established",
      "Close all findings as false positives"
    ],
    "answer": 1,
    "reason": "Asset coverage and constituent rules are prerequisites for interpretation. Restore scoped collection and required rules through approved changes, then verify canary behavior."
  },
  {
    "id": "PAN-02",
    "title": "Cortex identity usage evidence",
    "provider": "CNAPP",
    "source": "03-cnapp-investigation.md",
    "records": [
      [
        "E01",
        "Dataset",
        "ciem_permissions_with_last_access"
      ],
      [
        "E02",
        "Permission",
        "Sensitive read permission, last_access_time = null"
      ],
      [
        "E03",
        "Coverage",
        "Activity ingestion scope not established"
      ],
      [
        "E04",
        "Owner",
        "Disaster recovery workload"
      ]
    ],
    "q": "How should this permission be handled?",
    "choices": [
      "Automatically revoke it as unused",
      "Leave forever because it is a DR workload",
      "Investigate usage coverage, owner need and approved change before narrowing"
    ],
    "answer": 2,
    "reason": "A null last-use field is not proof of non-use. DR and periodic workloads require appropriate observation windows and owner-approved verification."
  },
  {
    "id": "IR-01",
    "title": "AI workload cost anomaly",
    "provider": "AI",
    "source": "04-incident-research.md",
    "records": [
      [
        "E01",
        "Usage",
        "100 daily requests baseline; 1,200 observed"
      ],
      [
        "E02",
        "Identity",
        "Recent role change"
      ],
      [
        "E03",
        "Data audit",
        "No evidence collected of retrieval"
      ],
      [
        "E04",
        "Business",
        "Planned batch activity unverified"
      ]
    ],
    "q": "What can the incident report claim now?",
    "choices": [
      "Observed consumption anomaly; investigate identity and business context; confidentiality impact unknown",
      "Confirmed theft of training data",
      "Confirmed nation-state attack"
    ],
    "answer": 0,
    "reason": "Separate observed consumption, financial exposure and confidentiality. Correlate approved changes, identity evidence and usage records; do not infer attribution."
  },
  {
    "id": "VAPT-01",
    "title": "Conflicting payment platform evidence",
    "provider": "Multi-cloud",
    "source": "05-assessment-casefile.md",
    "records": [
      [
        "E01",
        "Network",
        "Public load balancer; private compute subnet"
      ],
      [
        "E02",
        "IAM",
        "Broad policy grant; boundary limits fixture prefix"
      ],
      [
        "E03",
        "Storage",
        "No direct session grant in fixture"
      ],
      [
        "E04",
        "Key policy",
        "Unavailable"
      ],
      [
        "E05",
        "Package",
        "Finding without deployed digest"
      ]
    ],
    "q": "What is appropriate to report?",
    "choices": [
      "Confirmed critical public data breach",
      "No findings because compute is private",
      "Confirmed configuration weakness; unresolved data access and deployed package applicability"
    ],
    "answer": 2,
    "reason": "The broad definition is observed but actual impact depends on effective authorization and additional service restrictions. Report independent evidence gaps and retest criteria."
  },
  {
    "id": "LOG-AWS",
    "provider": "AWS",
    "title": "A canary outside the incident prefix",
    "records": [
      [
        "A1",
        "Ticket",
        "close-job · s3://academy-close/reports/close.csv · 09:00–09:10 UTC"
      ],
      [
        "A2",
        "Only assessed trail during window",
        "Data / AWS::S3::Object / reads / resources.ARN StartsWith arn:aws:s3:::academy-close/canary/"
      ],
      [
        "A3",
        "Delivered at 09:04",
        "GetObject · canary/health.txt · success"
      ],
      [
        "A4",
        "Event history",
        "Search for GetObject returned zero management events."
      ]
    ],
    "q": "What does the assessed trail establish for the ticket?",
    "choices": [
      "The job did not read close.csv",
      "The trail excluded the ticket prefix. Historical access is unresolved.",
      "Delivery of the canary establishes coverage for the whole bucket."
    ],
    "answer": 1,
    "required": [
      "A1",
      "A2"
    ],
    "reason": "Compare the requested object with the only effective selector. The canary confirms a different prefix. Seek an independently retained source for the historical window.",
    "source": "06-object-read-evidence.md"
  },
  {
    "id": "LOG-AZ",
    "provider": "Azure",
    "title": "Two callers read the same blob",
    "records": [
      [
        "Z1",
        "Ticket and inventory",
        "09:00–09:10 UTC · academyclose/reports/close.csv · job maps to requester object ID oid-report in the fixture tenant."
      ],
      [
        "Z2",
        "StorageBlobLogs · 09:03",
        "GetBlob · same object · oid-preview · StatusCode 403 · ResponseBodySize 0"
      ],
      [
        "Z3",
        "StorageBlobLogs · 09:07",
        "GetBlob · same object · oid-report · StatusCode 200 · ResponseBodySize 384"
      ],
      [
        "Z4",
        "Activity Log · 09:09",
        "A diagnostic setting changed on a different storage account."
      ]
    ],
    "q": "Which conclusion can the investigator sign?",
    "choices": [
      "The reporting identity received a successful response for this object. Its later use is unresolved.",
      "The reporting identity was denied. The ticket can be closed.",
      "The successful response establishes deliberate exfiltration."
    ],
    "answer": 0,
    "required": [
      "Z1",
      "Z3"
    ],
    "reason": "Match the ticket's object, principal and time to the service result. The 403 belongs to the preview identity. Reconcile the reporting job with its owner before inferring intent.",
    "source": "06-object-read-evidence.md"
  },
  {
    "id": "LOG-GCP",
    "provider": "GCP",
    "title": "The principal missing from Data Access",
    "records": [
      [
        "G1",
        "Job identity",
        "close-reader is the named service account for this private object and incident window."
      ],
      [
        "G2",
        "Effective audit configuration during window",
        "storage.googleapis.com · DATA_READ enabled · exempted member close-reader"
      ],
      [
        "G3",
        "Central sink",
        "A read by a separate monitor account reached the destination."
      ],
      [
        "G4",
        "Admin Activity",
        "Bucket metadata changes appear in the project log."
      ]
    ],
    "q": "Why can the central search leave this job's read unresolved?",
    "choices": [
      "An Admin Activity entry proves the object was read.",
      "The monitor's event rules out a collection gap.",
      "The reader was exempt from the relevant log type during the window."
    ],
    "answer": 2,
    "required": [
      "G1",
      "G2"
    ],
    "reason": "The effective configuration exempts this service account. A working sink for another identity cannot restore the missing events. Request alternate retained evidence and a same-identity retest after any change.",
    "source": "06-object-read-evidence.md"
  }
];
