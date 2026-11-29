# Cloud security from first principles

## 1. What is being assessed?
IaaS gives you infrastructure and responsibility for OS and application configurations; PaaS shifts much platform maintenance to the provider; SaaS shifts more operations but you still govern identity, data and access. Responsibility differs by service. A tenant is an identity boundary; account/subscription/project is a resource and billing boundary. Neither is automatically a complete security boundary.

```mermaid
flowchart LR
  User --> IdP[Identity provider]
  IdP --> API[Cloud management API]
  API --> Workload
  Workload --> Data[Data plane]
  Workload --> Logs[Audit and telemetry]
  API --> Logs
```

Control plane: resource creation, configuration and policy. Data plane: actual object, database or workload access. Management access does not always imply data access; evaluate both separately. Internet reachability does not prove unauthenticated access.

## 2. Network building blocks
A VPC/VNet provides logical network isolation. Subnets divide address space, routing determines paths, firewalls/security groups enforce access, and NAT changes address representation. Private endpoints may avoid public network paths but do not replace authentication. Trace DNS resolution, route, ACL/firewall, service listener, TLS and application authentication in that order.
Exercise: Draw a web tier behind a load balancer, private app tier and database. Mark which components may initiate outbound traffic, trust boundaries and logging points. Explain why a publicly addressed VM may not actually be reachable.

## 3. Identity
A principal is a user, role, service account or workload. Authentication verifies identity; authorization determines allowed actions. Federation delegates authentication using trust; tokens carry claims, expiry and audience. OAuth concerns delegated authorization; OIDC adds identity; SAML exchanges assertions. Check issuer, audience, signature validation and lifecycle. Never paste live tokens into external decoders.
Effective access combines relevant identity policies, resource policies, inheritance, explicit denies, conditions and boundary controls. Provider semantics differ. Review identities alongside reachable resources and data classification.
Exercise: Alice may read a test object but not change access; deployment workload may write a specific artifact but not administer IAM. Draw a permissions matrix and mark denied actions.

## 4. Vulnerability taxonomy
CVE: known software flaw. Misconfiguration: insecure setting or design. Exposure: reachability or unauthorized access potential. Attack path: linked conditions enabling a plausible business impact. Compliance finding: departure from a selected baseline, not necessarily exploitable. VAPT combines coverage, evidence, authorized validation and remediation.
## 5. Tooling basics
Learn JSON arrays/objects, YAML, Python file parsing, Git diffs, Docker build/run basics, Terraform plan vs apply. Use official CLI installation and isolated credentials. Never commit state, credentials, logs with personal data, or .env.
## 6. Assessment questions
- Who owns the resource and data? Which plane is involved?
- Is the risky path reachable? Is a separate identity grant needed?
- What control prevents or detects it? Is that control verified?
- What is the smallest safe proof and reversible fix?
## Reading
[AWS shared responsibility](https://aws.amazon.com/compliance/shared-responsibility-model/) · [Azure fundamentals](https://learn.microsoft.com/en-us/training/azure/) · [Google Cloud security](https://cloud.google.com/security) · [OWASP API Security](https://owasp.org/API-Security/)
