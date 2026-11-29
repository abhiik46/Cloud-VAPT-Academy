# Lab 01 — Multi-cloud exposure review
Time: 60–90 minutes. Cost: zero. No cloud credentials needed.
## Goal
Use fictional records to distinguish exposed, vulnerable, and insufficient evidence; prioritize remediation using identity, network, data and logging context.
## Steps
1. Open [inventory.json](fixtures/inventory.json). For each asset document owner, public path, identity, data sensitivity and telemetry.
2. Run the supplied local analyzer from repository root:
```bash
python3 labs/analyze_inventory.py labs/fixtures/inventory.json
```
3. Compare the generated observations to your manual review. The analyzer uses simple training rules, not actual provider policy evaluation.
4. For each high-risk observation, specify the missing evidence required to verify impact. Write a least-impact validation plan.
5. Copy the inventory locally and adjust risky fields to represent your proposed remediation; rerun. Explain why synthetic retest is not real production validation.
## Deliverable
Three findings using [finding template](../templates/finding.md); an inventory coverage table; one justified exception.
## Expected reasoning
The public admin service needs a route and listener check; public HTTPS alone is not a vulnerability. Broad workload permissions near sensitive data need policy scope validation. Missing telemetry affects confidence and detection. Do not assume a confirmed compromise from any inventory flag.
