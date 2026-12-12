# Cloud VAPT Academy

Investigate a cloud finding from the first inventory record through remediation and retest. The academy pairs a 24-week curriculum with an offline simulator for AWS, Azure, Google Cloud, Kubernetes and CNAPP workflows.

[Download the repository ZIP](https://github.com/abhiik46/Cloud-VAPT-Academy/archive/refs/heads/main.zip) · [Research handbook](research/README.md) · [GitHub Actions](https://github.com/abhiik46/Cloud-VAPT-Academy/actions/workflows/cloud-academy.yml)

## Run the academy

Extract the ZIP and open `docs/index.html`. For a consistent browser origin and local progress tracking, run this from the extracted repository and visit [the local portal](http://127.0.0.1:8000/).

```bash
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

| Start with | Where to go | What to produce |
|---|---|---|
| An S3 read missing from the audit trail | **Evidence lab → case 9** | A decision with the two records that establish coverage |
| An Azure Blob read attributed to the wrong caller | **Research studio → Query studio → Azure read investigation** | The exact row, response size and time boundary |
| A Google Cloud project with a working log sink | **Evidence lab → case 11** | An explanation of the principal exemption and a retest |
| A release with disagreeing load balancer checks | [AWS rollout exercise](docs/02-aws-assessment.md#release-gate-exercise-reachable-target-failed-health-check) | A release decision, rollback trigger and evidence for restarting |
| A first assessment | [Foundations](docs/01-foundations.md) and [Lab 01](labs/01-offline-assessment.md) | A scoped inventory, three findings and one justified exception |

The storage cases use fictional records. You can run them locally without cloud accounts. The [worked investigation](research/06-object-read-evidence.md) includes a native Azure Monitor query and a second query for the offline interpreter.

## Research studio · V4

[Research index and reproducible checks](industrial/README.md) · [Portal setup](PORTAL.md)

| Library | Coverage |
|---|---|
| [Vulnerability encyclopedia](industrial/ENCYCLOPEDIA.md) | 43 source-linked control observations, 38 service groups |
| [Service assessment workbook](industrial/LABS.md) | 43 editable JSON drills with weak, fixed, missing and wrong-type evidence |
| [Knowledge graph](industrial/graph.json) | 182 nodes and 210 typed relationships, with a mobile view and JSON export |
| [CVE research](industrial/CVE-LIBRARY.md) | 30 advisories with component scope, issuer records and NVD links |
| [Incident research](industrial/INCIDENTS.md) | 12 documented incidents and campaigns, each with an analyst exercise |
| [RQL/XQL practice](industrial/README.md#query-interpreter) | Independent parser, filtering, grouping, projection, sorting and limits |
| [Validation and freshness](industrial/README.md#automated-freshness) | Dataset checks, daily link/KEV/CVE feed audit, browser test workflow |

Run the [localhost authorization lab](industrial/LOCAL-INTEGRATION.md) to compare an owner read, a cross-tenant denial and a missing object. Nine HTTP and audit assertions check the supplied fixture.

## Research handbook

| Research chapter | Key investigation |
|---|---|
| [AWS authorization](research/01-aws-authorization.md) | Role versus role-session grants, SCP/RCP, boundary semantics, evidence and CloudTrail limitations |
| [Entra and GCP identity](research/02-entra-gcp-identity.md) | API grants vs Azure RBAC, workload Conditional Access, inherited permissions, PAB |
| [CNAPP investigations](research/03-cnapp-investigation.md) | Connector acceptance, Prisma constituent policies, native Cortex dataset names and XQL example, WAAS rollout |
| [Cloud incident research](research/04-incident-research.md) | Midnight Blizzard, UNC5537 and 2026 LLMjacking; facts versus unknowns |
| [Worked assessment case file](research/05-assessment-casefile.md) | Evidence IDs, severity reasoning, false conclusions, ownership and retest |
| [Object-read investigations](research/06-object-read-evidence.md) | CloudTrail prefix coverage, Azure Blob request attribution and Google Cloud audit exemptions |

## Interactive academy

The [portal](docs/index.html), [research studio](docs/research-studio.html) and [decision lab](docs/decision-lab.html) run in the browser. The decision lab includes 11 scored cases and a restricted same-account AWS policy model. Export a worksheet to retain the evidence IDs and notes.

- 11 learning tracks connected to the original 24-week roadmap and local completion tracking.
- Four animated, control-responsive exposure scenarios for AWS, Azure, GCP and Kubernetes.
- Ten synthetic assets with provider/domain/search filters and JSON export.
- Separate Prisma Enterprise, Prisma Compute and Cortex Cloud workflow tracks, six diagnostic drills and a simplified query workbench (not real RQL/XQL).
- PCI DSS/CIS evidence tracker, ten scored interview questions, incident research, local notes and downloadable progress.
- Source radar with selected references reviewed on 10 December 2026 and on-demand public upstream tool release checks.

For console concepts and scope limits, see the [CNAPP field guide](docs/07-cnapp-workflows.md). Simulator results concern fictional data. The portal's optional release check requests public GitHub metadata.

## Start here

1. Read the [24-week roadmap](ROADMAP.md).
2. Read [lab safety and setup](labs/00-safety.md).
3. Study [cloud fundamentals](docs/01-foundations.md).
4. Complete [offline assessment lab](labs/01-offline-assessment.md).
5. Progress through provider playbooks, container security, case studies and the capstone.

## Learning path

```mermaid
flowchart TD
  A[Foundations: network, identity, APIs] --> B[AWS assessment]
  B --> C[Azure and Entra]
  C --> D[Google Cloud]
  D --> E[Containers, Kubernetes, IaC and CI/CD]
  E --> F[Enterprise VAPT and exposure management]
  F --> G[Threat-informed case studies and detection]
  G --> H[Multi-cloud capstone and portfolio]
```

| Section | Material |
|---|---|
| Curriculum | [Roadmap](ROADMAP.md) |
| Foundations | [Cloud basics](docs/01-foundations.md) |
| AWS | [Assessment playbook](docs/02-aws-assessment.md) |
| Azure and Entra | [Assessment playbook](docs/03-azure-entra-assessment.md) |
| Google Cloud | [Assessment playbook](docs/04-gcp-assessment.md) |
| Cloud native | [Containers, Kubernetes and DevSecOps](docs/05-containers-devsecops.md) |
| Industrial methodology | [Enterprise lifecycle, CTEM and evidence](docs/06-enterprise-methodology.md) |
| Incident studies | [APT29, Storm-0558, UNC5537, Codecov, Capital One](case-studies/README.md) |
| Practical work | [Setup](labs/00-safety.md) · [Inventory](labs/01-offline-assessment.md) · [IaC](labs/02-iac-review.md) · [Incident investigation](labs/03-incident-investigation.md) · [Capstone](labs/04-capstone.md) |
| Templates | [Engagement scope](templates/engagement.md) · [Finding report](templates/finding.md) |
| References | [Official docs, standards and open-source tools](RESOURCES.md) |

## First hands-on exercise

From the repository root with Python 3 installed:

```bash
python3 labs/analyze_inventory.py labs/fixtures/inventory.json
```

Compare with a second export to see which flags still have supporting evidence.

```bash
python3 labs/analyze_inventory.py labs/fixtures/inventory.json --compare labs/fixtures/retest.json
```

[Lab 01](labs/01-offline-assessment.md) explains the six original flags, one missing asset and a new audit issue. Add `--json` to either command for structured output.

The script reads synthetic local inventory and flags review conditions. It performs no network calls and does not evaluate actual provider permissions. Complete the exercise before proceeding to live, authorized read-only assessment.

## How to verify a change

Run the [offline checks and browser suite](industrial/README.md#independent-checks). The daily workflow publishes source reachability and feed status as a downloadable artifact. Confirm the commit and timestamp before using it. [Actions history](https://github.com/abhiik46/Cloud-VAPT-Academy/actions)

## Responsible practice

Use only owned or explicitly authorized environments and follow provider policies. The included fixtures are intentionally synthetic. Do not deploy insecure manifests, test arbitrary targets or publish customer evidence. This is a learning repository, not a production scanner or a claim of professional certification.
