# Source maintenance and portal publishing

## Run locally (no dependencies)
Clone this repository and open docs/index.html in a browser. The portal is self-contained; local-storage availability varies for file URLs. For reliable local storage and relative-origin behavior, serve the docs folder: from the repository root run `python -m http.server 8000 --directory docs`, then visit http://localhost:8000. The portal links to the current main-branch study materials. Do not store actual client or secret material.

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
