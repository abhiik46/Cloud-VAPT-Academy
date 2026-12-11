# Local integration lab — observed result

The test starts a real HTTP server bound exclusively to 127.0.0.1 on an ephemeral port, sends requests to fictional objects and verifies isolation, error handling and audit records. It then shuts down the server.

Run: `python3 industrial/local-integration.py`

**Important:** X-Fixture-Principal is an intentionally simplified trusted test selector, NOT a real authentication mechanism. Never deploy this server or reuse its identity design. This test covers authorization behavior after a simulated principal is selected; production authentication requires validated identity credentials and trusted identity middleware.

Observed in independent local Python execution:
```
PASS: 9 localhost HTTP and audit assertions; no public endpoint or cloud access
```

The test verifies health, approved same-team access, denied cross-team access, equivalent missing-resource behavior, missing identity rejection and non-content audit records. Synthetic data only. This is genuine local HTTP execution, not an AWS/Azure/GCP or licensed CNAPP integration test.

Source SHA-256 of locally executed script: d4e64bd18809c4f9df295f0f3d6794d330e5bc3a2a798a2a200b38e8493b0ea2.
