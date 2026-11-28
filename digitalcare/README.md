# DigitalCare

Local-first personal file health check, preview 0.1.

[English](https://marcelmolitor.github.io/digitalcare/) · [Deutsch](https://marcelmolitor.github.io/digitalcare/?lang=de)

- `index.html`: bilingual interface and limitations.
- `app.js`: local file reading, selected header checks, SHA-256 fingerprints and duplicate grouping.

No file upload or file modification. The page restricts network connections through its content security policy. Hashing is limited to 64 MiB per file; a matching header does not prove full integrity. JSON reports contain private filenames and fingerprints.

Next: validate browser behavior, improve format checks, compare inventories across scans, then explore backup verification. No automatic repair or deletion.

For local testing, serve the repository through localhost and open `/digitalcare/`. Test a known duplicate, an empty file, a mislabeled file, a large file and report export. Browser testing is not yet confirmed.
