# Website integration QA — 12 December 2026

## Scope
Source-level audit of the reader-first website integration after the V7.1 page additions. This is not a browser-based visual or accessibility certification.

## Deployment pipeline
- GitHub Pages build/deploy run: https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/48915617436
- Run conclusion: success (checked 12 Dec 2026).
- Build job: success.
- Deploy job: success at final run check.
- ECS website quality workflow: success, run 48915576461.
- Research publication integrity workflow: success, run 48915576437.

## Source verification
The following paths exist in the repository and were fetched back after commit:
- `research-notes/index.html`
- `research-notes/masterplan.html`
- `research-notes/roadmap.html`
- `research-notes/knowledge-registry.html`
- `research-notes/faah-source-ledger.html`
- `research-notes/rs324420.html`
- `research-notes/gpr55-transcript-report.html`
- `research/strategic-masterplan-v7.md`
- `research/strategic-masterplan-v7-implementation-roadmap.md`

## Internal-link audit
A repository-tree audit checked local links on the seven public pages. Markdown source links that resolve to an existing `.md` file are treated as expected Jekyll-rendered routes, not broken links.

Unresolved in the current repository tree:
- `/ecs-food-atlas/en.html`
- `/ecs-wissensatlas/en.html`
- `/ecs-food-atlas/`
- `/ecs-wissensatlas/`

These four routes were deliberately not rewritten: the Food Atlas and ECS Knowledge Atlas have separate project designs and may be deployed or redirected outside the currently audited source paths. Confirm their live destinations before changing them.

## Remaining verification
- The external browser fetch used for direct live-page rendering was unavailable in this audit environment. GitHub Pages deployment success is verified, but page-by-page visual rendering is not.
- Manual desktop/mobile visual QA, keyboard navigation, contrast checks and screen-reader review remain outstanding.
- Confirm the four atlas routes above in a normal browser.
- Check download assets and bilingual parity on all research pages.

## Decision
The website-native page structure is in the repository and the Pages deployment workflow completed successfully. Treat this as a successful source/build deployment, not a completed accessibility or cross-device QA certification.
