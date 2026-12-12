# Source maintenance and portal publishing

## Run locally
Clone this repository and open docs/index.html in a browser. The portal is self-contained; local-storage availability varies for file URLs. For reliable local storage and relative-origin behavior, serve the docs folder: from the repository root run `python3 -m http.server 8000 --bind 127.0.0.1 --directory docs`, then visit http://127.0.0.1:8000. The portal links to the current main-branch study materials. Do not store actual client or secret material.

| Local page | Purpose |
|---|---|
| [Academy](http://127.0.0.1:8000/) | Roadmap, inventory, interview and CNAPP exercises |
| [Research studio](http://127.0.0.1:8000/research-studio.html) | Editable controls, advisories, incidents, graph and queries |
| [Object-read cases](http://127.0.0.1:8000/decision-lab.html#LOG-AWS) | Cases 9–11 with evidence selection and JSON export |

The main portal stores progress against the current origin. Decision worksheets and query edits last for the open page session. Export the worksheet before reloading. Use the same host and port when returning to saved progress.

## GitHub Pages
In repository Settings > Pages select **Deploy from a branch**, branch **main**, folder **/docs**, and Save. The expected site URL is https://abhiik46.github.io/Cloud-VAPT-Academy/. The .nojekyll file permits direct static publishing. Pages activation is a repository setting; committing HTML alone does not activate it.

## What updates automatically
The Source radar requests latest public GitHub release metadata for Prowler, Trivy, Checkov and Gitleaks on demand. The browser may encounter a rate limit, network error or project with no release. The portal displays per-project status and a manual upstream link instead of fabricated data. No API key is required or stored.

## Editorial refresh
The source radar records which selected docs were reviewed on 10 December 2026 and distinguishes general reference links. Review upstream vendor release notes, CIS benchmark announcements, PCI SSC publications, MITRE and CISA before changing course text. Do not silently relabel an old source as current. A release check is not an editorial verification. Update the chapter and portal data together, cite the source and review date, and note version-dependent console labels. Audit quarterly and after material product changes.

## Quality checks
- Parse JavaScript; inspect navigation and accessible buttons.
- Confirm module links and source status. Open all ten views.
- Check graph: apply/undo each control, reset, and switch providers.
- Test inventory filters, empty queries, unsupported DSL syntax, downloads.
- Complete quiz and verify scoring; test all six drills.
- Refresh and verify progress persistence; test mobile width and reduced motion.
- Verify release radar gracefully handles offline/rate-limited requests.
- Never claim live vendor compatibility based on this independent simulation.
