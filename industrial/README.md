# Industrial research and QA

## Scope and reproducibility
- [43 vulnerability/control records](ENCYCLOPEDIA.md) across 38 provider/service groups; [43 service drills](LABS.md) are deterministic offline exercises, not deployed infrastructure.
- [30 curated CVEs](CVE-LIBRARY.md), with upstream advisory and NVD links; [12 incident entries](INCIDENTS.md) with documented facts and evidence limits.
- [182-node / 210-edge graph](graph.json), typed defensive evidence and control relationships. This graph does not enumerate verified exploitable chains.
- [Research studio](../docs/research-studio.html) uses a committed browser snapshot of the datasets. Local command: `python3 -m http.server 8000 --directory docs`, then visit http://localhost:8000/research-studio.html.

## Query interpreter
RQL supports a restricted config-from-cloud.resource grammar with optional where predicates, AND/OR grouping, equality/inequality, comparisons, contains and IN. XQL supports dataset, filter, fields, sort asc/desc, limit and comp count() as alias [by field]. Fields and several operators are training adaptations, not a full vendor implementation. Native references: [RQL examples](https://github.com/hlxsites/prisma-cloud-docs/blob/main/docs/en/enterprise-edition/content-collections/search-and-investigate/rql-examples.adoc) and [XQL stages](https://docs-cortex.paloaltonetworks.com/r/Cortex/Cortex-XQL-Command-Reference/Stages-List?contentId=khA3fsfS8DPZ_~KrLTmYhQ). Reject unsupported joins, JSON rule grammar, functions and pipeline stages; no eval or network execution. Data is fictional.

## Independent checks
From repo root: `python3 industrial/check.py`, `python3 industrial/validate.py`, `node industrial/query-test.js`. For real browser testing install Playwright 1.51.0 and Chromium/Firefox, then run `python3 industrial/browser-test.py`. CI workflow runs these checks and tests desktop/mobile widths. Check Actions for actual results; a committed workflow does not prove it passed.

## Automated freshness
Daily workflow checks source reachability, public CISA KEV and Kubernetes CVE feeds, computes feed hashes and flags review dates older than 90 days. Artifacts contain per-source errors and CVE membership (null if unavailable). Compare successive artifacts to detect changed hashes. No auto-rewrite of factual claims or false dates. For updates, review official documents, change the catalog and browser snapshot together, and verify CI. A successful HTTP response is not fact-checking, and KEV does not establish local applicability.

## Independently executed local lab
[Local HTTP integration and recorded test result](LOCAL-INTEGRATION.md) — nine verified assertions, using fictional principals and localhost only. CI repeats the check.

## Live lab boundary
No paid cloud tenant, licensed Prisma/Cortex, or authorized live environment was supplied. The offline lab validates decision logic only; do not represent it as live VAPT or production connector certification. For independent authorized validation use provider testing policies, owned isolated test accounts, minimum privileges, cost controls, and signed scope. Record actual provider version, fixture evidence, expected and observed results, and cleanup. Do not deploy insecure examples publicly.
