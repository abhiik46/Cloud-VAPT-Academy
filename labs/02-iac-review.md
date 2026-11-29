# Lab 02 — Local Kubernetes configuration review
Time: 45–75 minutes. Use the local manifest only; do not deploy it.
1. Open [deployment.yaml](fixtures/deployment.yaml). Identify root execution, image tag, resource limits, token mounting, and privilege configuration.
2. Run from repo root after installing scanners: trivy config labs/fixtures and checkov -d labs/fixtures.
3. Compare tool rules and false positives. Explain why the absence of a scanner finding is not proof of safety.
4. Make a local corrected copy: set appropriate non-root user for a compatible image, disable automatic token mounting if unused, disallow privilege escalation, drop unnecessary capabilities, add appropriate resource requests/limits, and use a verified pinned image digest.
5. Re-scan the copy and record remaining exceptions. A runtime test, if needed, must be a separate authorized local cluster with a compatible benign image.
Deliverable: before/after diff, rule IDs, operational tradeoffs, verification limits.
