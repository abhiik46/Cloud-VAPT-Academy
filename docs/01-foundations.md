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
| Observation | Classification | What to verify |
|---|---|---|
| A scanner names CVE-2024-21626 | Software vulnerability candidate | Match the installed runtime package and distribution release to the advisory |
| A storage account permits anonymous access settings | Configuration observation | Inspect the named container and its access level |
| A load balancer accepts public HTTPS | Network exposure | Match the listener to a documented service and owner |
| The workload identity has a broad read grant near restricted storage | Possible access path | Check the exact resource, policy conditions and applicable restrictions |
| An audit category falls outside the required retention window | Control deviation | Cite the applicable requirement and compare actual retention at the destination |

A CVE ID identifies a vulnerability record. Applicability to a particular installation requires additional evidence. Try the [runtime case](05-containers-devsecops.md#when-a-scanner-flags-the-runtime) before assigning a patch ticket.
## 5. Tooling basics
Learn JSON arrays/objects, YAML, Python file parsing, Git diffs, Docker build/run basics, Terraform plan vs apply. Use official CLI installation and isolated credentials. Never commit state, credentials, logs with personal data, or .env.
## 6. Assessment questions
- Who owns the resource and data? Which plane is involved?
- Is the risky path reachable? Is a separate identity grant needed?
- What control prevents or detects it? Is that control verified?
- What is the smallest safe proof and reversible fix?
## Reading
[AWS shared responsibility](https://aws.amazon.com/compliance/shared-responsibility-model/) · [Azure fundamentals](https://learn.microsoft.com/en-us/training/azure/) · [Google Cloud security](https://cloud.google.com/security) · [OWASP API Security](https://owasp.org/API-Security/)
