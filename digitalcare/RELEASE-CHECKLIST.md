# DigitalCare 1.0 release checklist

Status: 0.9 preview. A checked implementation is not proof of a passed release test.

## Implemented
- [x] Local scan, header checks and SHA-256 up to 64 MiB.
- [x] Inventory and backup content comparisons.
- [x] JSON and CSV exports; demo isolation.
- [x] Search, filtering, sorting, pagination and preservation guidance.
- [x] English/German interface, PWA manifest and scoped service worker.
- [x] Node regression suite and Chromium integration workflow.

## Release gates — require recorded evidence
- [ ] Successful Node and Chromium CI jobs at release commit.
- [ ] Chrome and Edge manual scan, export, import and offline reload.
- [ ] Android installation, offline reload and real file selection.
- [ ] Small-screen layout and keyboard-only interaction.
- [ ] CSV import in Excel and LibreOffice (including special characters).
- [ ] Verify no selected file contents or reports are transmitted or cached.
- [ ] Measure scan responsiveness with 1,000 and 10,000 synthetic files.
- [ ] Check PWA upgrade from previous cache version without interrupting scans.
- [ ] Check production links and GitHub Pages deployment.
- [ ] Confirm limitations and privacy copy on public pages.

## Release procedure
Record commit SHA, environment, test results and known limitations. Fix blocking failures before changing the version to 1.0. Update the service worker cache version whenever app-shell assets change. Keep previous working release available for rollback. Never represent a configured test as a passing test.
