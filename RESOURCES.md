# Curated resources
Prefer primary documentation; check current pricing, versions, scope and maintenance before use. These links are learning references, not an endorsement of every external exercise.
## Core standards
- [MITRE ATT&CK Cloud matrix](https://attack.mitre.org/matrices/enterprise/cloud/) — threat-informed control testing.
- [CSA Cloud Controls Matrix](https://cloudsecurityalliance.org/research/cloud-controls-matrix) — governance and control mapping.
- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks) — configuration baselines.
- [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final) — assessment planning and reporting.
- [OWASP API Security](https://owasp.org/API-Security/) — application authorization and API risks.
- [OWASP Kubernetes Top 10](https://owasp.org/www-project-kubernetes-top-ten/) — container control risks.
## Provider learning
| Resource | Use |
|---|---|
| [AWS Skill Builder](https://skillbuilder.aws/) | Fundamentals, identity, VPC and security |
| [AWS security documentation](https://docs.aws.amazon.com/security/) | Provider-native controls |
| [Microsoft Learn](https://learn.microsoft.com/en-us/training/) | Azure, Entra and Defender |
| [Google Cloud Skills Boost](https://www.cloudskillsboost.google/) | GCP fundamentals and guided labs |
| [Kubernetes documentation](https://kubernetes.io/docs/) | Workload and cluster security |
| [PortSwigger Web Security Academy](https://portswigger.net/web-security) | Web/API concepts and authorized training |
## Assessment tools
| Project | Purpose | Limitation |
|---|---|---|
| [Prowler](https://github.com/prowler-cloud/prowler) | Cloud security posture | Scope and IAM affect coverage |
| [ScoutSuite](https://github.com/nccgroup/ScoutSuite) | Cloud configuration review | Review provider support and freshness |
| [Trivy](https://github.com/aquasecurity/trivy) | Image, IaC and dependency checks | Database freshness and reachability |
| [Checkov](https://github.com/bridgecrewio/checkov) | IaC static checks | Not runtime evidence |
| [Gitleaks](https://github.com/gitleaks/gitleaks) | Secret detection in approved repositories | Matches need careful triage |
| [kube-bench](https://github.com/aquasecurity/kube-bench) | Kubernetes CIS assessment | Managed services may restrict host checks |
| [Cloud Custodian](https://github.com/cloud-custodian/cloud-custodian) | Policy governance | Use report-only mode unless authorized |
## Enterprise platforms
Study Tenable Cloud Security, Prisma/Cortex Cloud, Wiz, Microsoft Defender for Cloud, AWS Security Hub and Google Security Command Center through official documentation. Compare identity coverage, posture, workload coverage, attack path context, connector permissions, freshness, export/API and remediation ownership rather than marketing labels.
## Practice
Start with the repository's offline labs, official provider workshops and dedicated guided training platforms (e.g., [Pwned Labs](https://pwnedlabs.io/)). Use only explicitly authorized training environments. External platforms may require payment or sandbox accounts.
## Intelligence sources
[CISA advisories](https://www.cisa.gov/news-events/cybersecurity-advisories) · [Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/) · [Google Threat Intelligence](https://cloud.google.com/blog/topics/threat-intelligence) · [AWS Security Blog](https://aws.amazon.com/blogs/security/).
