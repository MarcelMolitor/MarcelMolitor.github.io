# DigitalCare — preview 0.9

Local-first personal file checks and digital preservation by Marcel Molitor.

[English](https://marcelmolitor.github.io/digitalcare/) · [Deutsch](https://marcelmolitor.github.io/digitalcare/?lang=de)

## Features

- Local file and folder scanning, selected header signatures and SHA-256 fingerprints.
- Duplicate detection by content and size, scan progress and format statistics.
- Search, filters, sorting and paginated results.
- Dated JSON and CSV reports; JSON inventory comparison and separate comparison exports.
- Filename-independent backup content coverage and conservative preservation advice.
- Bilingual interface and isolated local demo.
- Scoped offline app cache and web app manifest; browser installation support remains to be verified.

## Limits and privacy

No file upload or file modification. SHA-256 hashing is limited to 64 MiB per file. Header checks do not prove full integrity. Filename extensions do not establish format or long-term readability. A missing match does not establish data loss. CSV formula-like filenames are escaped; JSON retains original names. Keep reports private. Keep independent backups. Demo reports cannot be imported as personal baselines.

## Development

Serve the repository through localhost and open `/digitalcare/`. Run `node tests/digitalcare-check.mjs` from the repository root. GitHub Actions runs checks for relevant changes. The test suite includes simulated DOM scanning and real SHA-256 hashing. Chromium integration tests are configured in GitHub Actions (`tests/digitalcare-browser.mjs`). Install Playwright 1.56.1 and Chromium to run them locally. A passing CI run, actual installation and spreadsheet compatibility still require confirmation.

See [release checklist](RELEASE-CHECKLIST.md) before promoting the preview to 1.0.
