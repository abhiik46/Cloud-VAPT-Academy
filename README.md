# Cloud VAPT Academy

> A practitioner-oriented, multi-cloud security assessment curriculum: fundamentals, evidence-led vulnerability validation, identity, workload security, threat-informed assessment and enterprise reporting.

![Scope](https://img.shields.io/badge/Scope-AWS%20%7C%20Azure%20%7C%20GCP-blue) ![Pace](https://img.shields.io/badge/Curriculum-24%20weeks-green) ![Labs](https://img.shields.io/badge/Labs-Offline%20first-orange)

## Industrial research studio — V4

[Open the research studio (GitHub Pages, if enabled)](https://abhiik46.github.io/Cloud-VAPT-Academy/research-studio.html) · [Industrial research index](industrial/README.md) · [Quality and freshness workflows](https://github.com/abhiik46/Cloud-VAPT-Academy/actions)

| Library | Coverage |
|---|---|
| [Vulnerability encyclopedia](industrial/ENCYCLOPEDIA.md) | 43 source-linked control observations, 38 service groups |
| [Service assessment workbook](industrial/LABS.md) | 43 offline fixtures with weak, fixed and missing-evidence states |
| [Knowledge graph](industrial/graph.json) | 182 nodes, 210 typed evidence and mitigation relationships |
| [CVE research](industrial/CVE-LIBRARY.md) | 30 advisory records, vendor applicability and NVD references |
| [Incident research](industrial/INCIDENTS.md) | 12 documented incidents/campaigns, facts and unknowns |
| [RQL/XQL practice](industrial/README.md#query-interpreter) | Independent parser, filtering, grouping, projection, sorting and limits |
| [Validation and freshness](industrial/README.md#automated-freshness) | Dataset checks, daily link/KEV/CVE feed audit, browser test workflow |

A [localhost integration lab](industrial/LOCAL-INTEGRATION.md) also passed nine real HTTP/audit checks. All labs use synthetic fixtures. The graph is a defensive knowledge model, not a list of verified attack paths. No licensed tenant or real cloud assessment has been executed. See actual workflow runs for CI results. Course text requires editorial updates; automated checks surface review needs.

## Research handbook — 11 December 2026

The technical curriculum now includes a [source-linked research handbook](research/README.md) and a separate [evidence decision lab](docs/decision-lab.html) ([Pages version, when enabled](https://abhiik46.github.io/Cloud-VAPT-Academy/decision-lab.html)). This is the recommended next step after the foundation chapters.

| Research chapter | Key investigation |
|---|---|
| [AWS authorization](research/01-aws-authorization.md) | Role versus role-session grants, SCP/RCP, boundary semantics, evidence and CloudTrail limitations |
| [Entra and GCP identity](research/02-entra-gcp-identity.md) | API grants vs Azure RBAC, workload Conditional Access, inherited permissions, PAB |
| [CNAPP investigations](research/03-cnapp-investigation.md) | Connector acceptance, Prisma constituent policies, native Cortex dataset names and XQL example, WAAS rollout |
| [Cloud incident research](research/04-incident-research.md) | Midnight Blizzard, UNC5537 and 2026 LLMjacking; facts versus unknowns |
| [Worked assessment case file](research/05-assessment-casefile.md) | Evidence IDs, severity reasoning, false conclusions, ownership and retest |

Eight evidence-driven exercises plus a restricted AWS policy decision model are included. Synthetic data and assumptions are explicit. Source review is not vendor certification or live-lab execution. 

## Interactive academy

**[Open the learning portal (GitHub Pages, once enabled)](https://abhiik46.github.io/Cloud-VAPT-Academy/)** · [Run locally / Pages setup](PORTAL.md) · [Portal source](docs/index.html)

A browser-based, dependency-free security learning console, not an official vendor product. Includes:

- 11 learning tracks connected to the original 24-week roadmap and local completion tracking.
- Four animated, control-responsive exposure scenarios for AWS, Azure, GCP and Kubernetes.
- Ten synthetic assets with provider/domain/search filters and JSON export.
- Separate Prisma Enterprise, Prisma Compute and Cortex Cloud workflow tracks, six diagnostic drills and a simplified query workbench (not real RQL/XQL).
- PCI DSS/CIS evidence tracker, ten scored interview questions, incident research, local notes and downloadable progress.
- Source radar with selected references reviewed on 10 December 2026 and on-demand public upstream tool release checks.

Read the [CNAPP field guide](docs/07-cnapp-workflows.md). The original provider playbooks and labs remain intact. All simulation data is fictional; no vendor tenant or cloud API is connected. Pages must be activated in repository settings if it is not already enabled.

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

The script reads synthetic local inventory and flags review conditions. It performs no network calls and does not evaluate actual provider permissions. Complete the exercise before proceeding to live, authorized read-only assessment.

## What makes this an industrial curriculum?

- Control plane, identity plane, data plane and workload coverage.
- Assessment scope, discovery gaps, validation confidence and business risk.
- Scanner findings reconciled with actual configuration and asset criticality.
- Detection engineering based on documented incidents, with synthetic exercises.
- Remediation ownership, rollback, retesting and evidence protection.

## Responsible practice

Use only owned or explicitly authorized environments and follow provider policies. The included fixtures are intentionally synthetic. Do not deploy insecure manifests, test arbitrary targets or publish customer evidence. This is a learning repository, not a production scanner or a claim of professional certification.

## Status

Interactive academy release (10 December 2026). The offline analyzer, fixtures, playbooks and report templates are included. Live cloud labs require your own authorized environment and are not pre-deployed or independently validated here. Contributions should cite primary sources, distinguish facts from hypotheses and include verification and cleanup instructions.
