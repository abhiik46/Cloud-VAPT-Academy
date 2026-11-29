# Containers, Kubernetes and DevSecOps
## Docker assessment
Review base image provenance, patch status, non-root user, Linux capabilities, privileged mode, writable root filesystem, host mounts, network exposure and secret handling. A CVE match alone does not establish runtime reachability. Produce an SBOM and prioritize affected components with reachable use.
## Kubernetes assessment
Review API authentication, RBAC verbs/resources/namespaces, service accounts, workload identity, admission controls, Pod Security Standards, host namespace use, privileged containers, network policies, secret encryption and audit logs. Namespace boundaries require actual policy enforcement; network policy needs a supporting CNI. Managed control planes still leave customer responsibilities.
Read-only commands in a local authorized cluster:
```sh
kubectl config current-context
kubectl get namespaces
kubectl get deployments -A
kubectl get networkpolicies -A
kubectl get rolebindings -A
kubectl get clusterrolebindings
kubectl auth can-i get pods -n default
```
Do not export secret values. Record denied discovery operations as gaps. Check effective workload permissions using approved identity and policy analysis.
## CI/CD
Review runner isolation, workflow triggers, branch protection, third-party action pinning, artifact signatures, environment approvals, token permissions, OIDC issuer/audience/subject constraints, secret scanning and provenance. Untrusted changes must not gain production deployment credentials. Separate build and deploy identities; use short-lived scoped tokens and protected environments.
## Infrastructure as code
Scan Terraform and Kubernetes manifests before deployment, review plan and drift, protect state files, pin providers and verify modules. State may contain sensitive values even when marked sensitive. Do not upload real state to public scanners.
```sh
checkov -d ./fixtures
trivy config ./fixtures
```
These tools require installation. Findings vary by version and policy. Review both outputs, deduplicate and document exceptions; fix and rerun. Do not apply insecure fixtures.
## References
[Kubernetes security checklist](https://kubernetes.io/docs/concepts/security/security-checklist/) · [Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/) · [GitHub Actions security](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions) · [SLSA](https://slsa.dev/) · [OWASP Kubernetes Top 10](https://owasp.org/www-project-kubernetes-top-ten/)
