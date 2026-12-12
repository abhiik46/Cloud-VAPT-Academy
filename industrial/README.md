# Industrial research and QA

## Scope and reproducibility
- [43 vulnerability/control records](ENCYCLOPEDIA.md) across 38 provider/service groups; [43 service drills](LABS.md) are deterministic offline exercises, not deployed infrastructure.
- [30 curated CVEs](CVE-LIBRARY.md), with upstream advisory and NVD links; [12 incident entries](INCIDENTS.md) with documented facts and evidence limits.
- [182-node / 210-edge graph](graph.json), typed defensive evidence and control relationships. This graph does not enumerate verified exploitable chains.
- [Research studio](../docs/research-studio.html) uses a committed browser snapshot of the datasets. Local command: `python3 -m http.server 8000 --bind 127.0.0.1 --directory docs`, then visit http://127.0.0.1:8000/research-studio.html.

## Query interpreter
RQL supports a restricted config-from-cloud.resource grammar with optional where predicates, AND/OR grouping, equality/inequality, comparisons, contains and IN. XQL supports dataset, filter, fields, sort asc/desc, limit and comp count() as alias [by field]. Fields and several operators are training adaptations, not a full vendor implementation. Native references: [RQL examples](https://github.com/hlxsites/prisma-cloud-docs/blob/main/docs/en/enterprise-edition/content-collections/search-and-investigate/rql-examples.adoc) and [XQL stages](https://docs-cortex.paloaltonetworks.com/r/Cortex/Cortex-XQL-Command-Reference/Stages-List?contentId=khA3fsfS8DPZ_~KrLTmYhQ). Reject unsupported joins, JSON rule grammar, functions and pipeline stages; no eval or network execution. Data is fictional.

### Practice dataset

In Query studio, open the Azure investigation and load `storage_events`. The eight rows include a denied read, a metadata operation, a row with no recorded caller, a different account and events either side of the ticket window. See the [worked timeline and expected result](../research/06-object-read-evidence.md). The local schema uses fixed-width UTC strings, numeric status codes and synthetic IDs.

## Updating research records

Edit [catalog.json](catalog.json), [incidents.json](incidents.json), [cves.json](cves.json), [graph.json](graph.json) or [query-fixtures.json](query-fixtures.json). Run `python3 industrial/build_research.py` to regenerate the four Markdown indexes and the offline browser snapshot together. Commit source records and generated files in the same change. The graph maps each control ID to its service, domain, evidence and mitigation. Keep all five relationships, including the provider's service link, when adding a control.

## Independent checks
Run from the repository root with Python 3.10+ and Node.js 18+.

```bash
python3 industrial/check.py
python3 industrial/validate.py
python3 industrial/local-integration.py
node industrial/query-test.js
```

The fixture check includes [inventory regression tests](../labs/test_inventory.py) for missing data, duplicate keys, mixed types and retest counts. The validator checks local paths, case references, graph relationships, feed contracts and all generated files. Browser tests use Playwright 1.51.0, Chromium and Firefox. Install them in a virtual environment and run the same checks as Actions.

```bash
python3 -m pip install playwright==1.51.0
python3 -m playwright install chromium firefox
python3 industrial/browser-test.py
```

To select one engine, append `--browser firefox` or `--browser chromium`. The suite serves the academy on loopback and exercises all three pages at 1440 and 390 pixels. Network failures in the optional release check are simulated. Exports are parsed and checked before the browser closes.

## Automated freshness
The daily workflow checks each distinct primary source in the control, CVE and incident records, public CISA KEV and Kubernetes CVE feeds, computes feed hashes and flags review dates older than 90 days. Artifacts contain per-source errors and CVE membership (null if unavailable). When the primary KEV feed is unavailable or invalid, the audit tries the official CISA mirror and retains the primary attempt in the artifact. Compare successive artifacts to detect changed hashes. No auto-rewrite of factual claims or false dates. For updates, review official documents, change the catalog and browser snapshot together, and verify CI. A successful HTTP response is not fact-checking, and KEV does not establish local applicability.

## Independently executed local lab
[Local HTTP integration and recorded test result](LOCAL-INTEGRATION.md) — nine verified assertions, using fictional principals and localhost only. CI repeats the check.

## Live lab boundary
No paid cloud tenant, licensed Prisma/Cortex, or authorized live environment was supplied. The offline lab validates decision logic only; do not represent it as live VAPT or production connector certification. For independent authorized validation use provider testing policies, owned isolated test accounts, minimum privileges, cost controls, and signed scope. Record actual provider version, fixture evidence, expected and observed results, and cleanup. Do not deploy insecure examples publicly.
