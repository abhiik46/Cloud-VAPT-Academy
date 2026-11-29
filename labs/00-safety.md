# Lab setup and safety
1. Start with offline fixtures in this repository. They are synthetic and contain no actual credentials.
2. For live work, use your own isolated account/subscription/project or explicitly authorized training environment. Verify provider policy and platform terms. Never use employer or production credentials.
3. Enable MFA, billing alerts, least-privilege roles, protected logs, separate CLI profiles, and a teardown checklist. Budgets are alerts, not hard spending limits in all services.
4. Do not deploy intentionally insecure infrastructure on public networks. Use private local clusters and offline policy analysis. Never run tests against arbitrary internet targets.
5. Install tools using official guides, verify release signatures when available, record versions, and do not download unreviewed scripts into a privileged shell.
6. At the end, remove lab resources with approved deployment tooling, check all regions and billing, revoke test access, and keep only redacted evidence.
## Local prerequisites
Git, Python 3, a text editor, Docker optionally, kubectl and kind optionally, and Checkov/Trivy optionally. Windows users can use WSL2. Cloud CLIs are optional for offline lessons.
## Read-only means read-only
Inventory may expose sensitive configuration; protect the output. Do not access actual object contents or secrets simply to prove a policy flaw. Do not modify access grants or invoke expensive scanners without authorization.
