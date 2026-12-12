# Azure & Entra VAPT playbook
Azure RBAC controls Azure resource access; Entra roles administer identity directory operations. Microsoft Graph application permissions, delegated permissions and Azure RBAC are distinct. Obtain explicit tenant and subscription authorization; follow [Microsoft testing guidance](https://learn.microsoft.com/en-us/azure/security/fundamentals/pen-testing).

| Surface | Review | Fix |
|---|---|---|
| Entra identity | privileged roles, PIM, Conditional Access, guest lifecycle, emergency accounts | phishing-resistant MFA, time-limited roles, review exceptions |
| Applications | service principals, owners, app consent, certificate/secret expiry | least privilege, controlled consent, managed identity |
| Azure RBAC | inherited assignments, scope, custom role permissions | remove unnecessary grants, separate duties |
| VMs/VNet | public addresses, NSGs, routes, disk encryption, patch | private administration, JIT as appropriate, secure baseline |
| Storage | public access setting, network restriction, SAS governance | disable unnecessary public access, narrow token scope |
| Key Vault | access model, private endpoints, soft delete, purge protection | narrow grants and protect recovery |
| Functions/App Service | identity, authentication, settings, network access | managed identity and explicit authentication |
| AKS | API exposure, Kubernetes RBAC, workload identity, audit | secure API access and admission policy |
| Monitoring | Activity Log, sign-in/audit logs, diagnostic settings | central retention, alerting, access separation |

## Read-only inventory
```bash
az account show
az group list --output table
az resource list --output table
az role assignment list --all --output json
az network nsg list --output json
az storage account list --output json
```
Use the Azure portal and approved Graph read permissions for tenant review. Do not grant yourself directory-wide permissions to make a scan work. Record subscriptions and Graph scopes not covered.
## Scenario
A deployment application has broad subscription permissions and persistent credentials. Establish actual role scope, owners and business dependency from configuration; assess credential expiry, federated identity options and logs. Do not retrieve secrets. Recommend managed identity or federated credentials, narrow role and controlled application consent. Validate via approved test identity after change.
## An account still records SAS traffic after Shared Key is disabled

In a fictional change review, the account has `AllowSharedKeyAccess=false` and the reporting application can still read its approved blob. The monitoring dashboard labels the request "SAS". The change manager asks whether the rollout failed.

A service SAS or account SAS uses Shared Key. A user delegation SAS for Blob Storage uses Microsoft Entra credentials and can continue to work with this setting. A combined SAS metric does not identify the mechanism behind that one request.

Request the issuance method and owner from the application inventory without collecting the SAS value. Confirm the resource ID, timing of the setting change and data-plane result. For the retest, use the approved application fixture and its intended authentication method. Record a separate policy exception for any remaining dependency on Shared Key. [Microsoft guidance on SAS types](https://learn.microsoft.com/en-us/azure/storage/common/shared-key-authorization-prevent) · [Object-read case Z3](../research/06-object-read-evidence.md)

## References
[Entra](https://learn.microsoft.com/en-us/entra/) · [Azure RBAC](https://learn.microsoft.com/en-us/azure/role-based-access-control/overview) · [Microsoft cloud security benchmark](https://learn.microsoft.com/en-us/security/benchmark/azure/) · [Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/)
