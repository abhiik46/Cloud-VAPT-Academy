# Lab 02 — The Deployment was accepted. Why are there no ready Pods?

The release owner presents a successful Deployment write as proof that the security review passed. You have 45–75 minutes, the [review-only manifest](fixtures/deployment.yaml) and the fictional release notes below. Keep the review local and static. Do not apply the manifest.

## Release evidence

| ID | Record |
|---|---|
| K1 | The submitted Linux workload uses `review-only` revision 7, represented by the linked file |
| K2 | The namespace has Pod Security Admission enabled with `enforce=restricted` and `enforce-version=v1.32`. No exemptions or mutating admission apply in this exercise |
| K3 | The API accepted the Deployment update. The new ReplicaSet’s event says Pod creation failed a Restricted policy check |
| K4 | The application owner says the web server serves static content and makes no Kubernetes API calls. Its startup script and writable paths have yet to be reviewed |

First, decide whether K2 and K3 can both be true. Then choose the evidence needed to sign off on a replacement release. Keep Pod admission, startup and application readiness as three separate decisions.

## Inspect the template

For each row below, mark the exact value or absence in `spec.template.spec`. Classify it as a Restricted policy concern or an additional release requirement. A rule appearing in two scanners should have a single remediation owner.

| Check | Evidence to record |
|---|---|
| Linux identity | Container UID, `runAsNonRoot` at both levels, image runtime user |
| Privilege escalation | Explicit value for the container |
| Linux capabilities | Dropped set and any additions |
| Seccomp | Pod default and any per-container override |
| Service account | Automatic token mounting and the application requirement |
| Image | Submitted tag, approved digest and available provenance |
| Resources | Requests, limits, measured peak use and any namespace defaults |

If Trivy or Checkov is installed with applicable local policies, compare its static findings with your review. Run from the repository root. Record version, policy bundle and exact file checked. For the directory scan, compare only results for `deployment.yaml`. Tool setup may require network access. The manual exercise stands on its own.

```bash
trivy config labs/fixtures
checkov -f labs/fixtures/deployment.yaml
```

<details>
<summary>Review the admission decision and proposed changes</summary>

Pod Security Admission can warn or audit the Deployment template while enforcing policy on the resulting Pods. K3 identifies a Pod creation failure. A process startup failure would require a Pod that got further. The Deployment write confirms neither successful admission of its Pods nor a running web server.

Under the stated Linux Restricted profile, the template specifies UID zero, lacks `runAsNonRoot: true`, permits privilege escalation, omits the required capability drop and has no allowed seccomp profile. The admission event in K3 does not name the individual violations. The template is the evidence for those findings.

Draft these changes in a local review copy. The field paths below refer to the Pod spec.

| Path | Proposal and acceptance evidence |
|---|---|
| `securityContext.runAsNonRoot` and `containers[0].securityContext.runAsUser` | Require non-root execution and remove UID zero. Verify a numeric nonzero UID compatible with the reviewed image, including any startup writes |
| `containers[0].securityContext.allowPrivilegeEscalation` | Set false and confirm the entrypoint needs no privilege transition |
| `containers[0].securityContext.capabilities.drop` | Drop `ALL`. Prefer an unprivileged listening port. Restricted permits adding back only `NET_BIND_SERVICE` where justified |
| `securityContext.seccompProfile.type` | Use `RuntimeDefault` for this proposal. Check platform support and any conflicting per-container overrides |

The remaining three checks belong to the release review. The Pod explicitly requests automatic token mounting, which takes precedence over the ServiceAccount setting. Confirm K4 with the owner and disable automount when unnecessary. Replace `nginx:latest` with an approved digest after verifying provenance. Ask for workload measurements and effective namespace defaults before proposing CPU and memory settings. A digest establishes artifact identity. It says nothing about the vulnerability status of that build.

</details>

## Return a decision to the release owner

Attach your before/after diff and a record of unresolved dependencies. A static recheck can establish the proposed template values. To approve rollout, ask the owner for the rendered revision, the resulting admitted Pod spec and image identity, startup and readiness evidence, and an application smoke check. If the process needs a writable path or a different port, address it in the workload design. Specify when to roll back to a known-good revision.

[Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/) · [Pod Security Admission](https://kubernetes.io/docs/concepts/security/pod-security-admission/) · [Service account configuration](https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/) · [Image tags and digests](https://kubernetes.io/docs/concepts/containers/images/) · [Requests and limits](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/) · [Runtime CVE exercise](../docs/05-containers-devsecops.md#when-a-scanner-flags-the-runtime)
