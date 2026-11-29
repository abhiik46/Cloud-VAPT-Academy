# 24-week Cloud VAPT curriculum

Default pace: 3–4 hours/day, 5 days/week. AWS first, Azure second, GCP third. Advance by evidence, not elapsed time. Use only owned sandboxes or explicitly authorized training platforms. See [lab safety](labs/00-safety.md).

| Week | Study and applied work | Exit evidence |
|---|---|---|
| 1 | Virtualization, IaaS/PaaS/SaaS, regions, responsibility, CLI/JSON | Draw 3 deployment models; explain control ownership |
| 2 | DNS, TLS, HTTP, routing, NAT, private endpoints, APIs | Trace client-to-app-to-database traffic |
| 3 | IAM, federation, OAuth/OIDC/SAML, tokens, workload identity | Diagram authentication vs authorization; evaluate toy policies |
| 4 | Git, Python basics, Terraform, Docker, JSON/YAML | Scan a local configuration; create Git evidence folder |
| 5 | AWS organizations, accounts, VPC, EC2, S3, RDS | Read-only inventory and asset diagram |
| 6 | AWS IAM policies, boundaries, SCPs, STS, roles | Explain effective permission decisions and review roles |
| 7 | AWS network/storage/compute/serverless security | Review public exposure, encryption, backup and metadata settings |
| 8 | AWS CloudTrail, Config, GuardDuty, Security Hub | Correlate audit evidence; prepare AWS assessment report |
| 9 | Azure tenant, management group, subscriptions, resources | Map control boundaries and perform inventory |
| 10 | Entra users/groups, applications, service principals, PIM, Conditional Access | Review privileged roles and consent |
| 11 | Azure VM, VNet, NSG, Storage, Key Vault, Functions | Validate network, identity and data protections |
| 12 | Defender for Cloud, Activity Log, Entra logs, Azure Policy | Build Azure evidence pack and remediation plan |
| 13 | GCP org/folder/project, Compute Engine, VPC, Cloud Storage | Produce project hierarchy and network inventory |
| 14 | GCP IAM, service accounts, federation, organization policies | Review inherited grants and key usage |
| 15 | GCP logging, SCC, Cloud Run, GKE, KMS | Analyze security findings and controls |
| 16 | Multi-cloud CSPM/CIEM, exposure graphs, CTEM | Normalize findings and prioritize reachability + privilege |
| 17 | Docker images, registries, SBOM, signing, secrets | Scan image, validate provenance and fix Dockerfile |
| 18 | Kubernetes RBAC, Pod Security, network policy, secrets | Local cluster baseline and scoped access review |
| 19 | EKS/AKS/GKE identity, cluster control plane, ingress | Compare workload identity and managed-cluster boundaries |
| 20 | Terraform, GitHub Actions, CI/CD and software supply chain | Scan IaC, review workflow trust and token permissions |
| 21 | Cloud web/API risks, OWASP, tenant isolation, SSRF concepts | Test own toy application for authorization; report |
| 22 | Cloud logging, MITRE ATT&CK, incident investigation | Analyze synthetic APT-inspired logs and produce timeline |
| 23 | Enterprise engagement, risk, compliance and retesting | Scope, execute read-only assessment, assign owners |
| 24 | Capstone: fictional fintech multi-cloud security review | Executive report, technical findings, detection and retest |

## Daily routine
45 min official documentation; 45 min notes and diagram; 90 min lab; 30 min evidence and cleanup. Reserve one weekly session for revision and interview practice.
## Skill gates
- Foundation: explain network paths, trust boundaries and identity decisions without copying notes.
- Practitioner: reproduce findings from fresh lab evidence; distinguish theoretical and confirmed impact.
- Consultant: deliver scoped report with business impact, evidence, fixes, ownership and retest.
- Advanced: correlate identity, workload, network and data findings; reason about detection gaps and blast radius.
## Study and credentials
Optional: AWS Security Specialty, Microsoft SC-300 and relevant Azure security credentials, Google Professional Cloud Security Engineer, CKA/CKS. Confirm current exams and prerequisites on official sites. Hands-on evidence takes precedence over certificates.
