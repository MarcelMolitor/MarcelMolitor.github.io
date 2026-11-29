# DigitalCare

Local-first personal file health check, preview 0.6.

[English](https://marcelmolitor.github.io/digitalcare/) · [Deutsch](https://marcelmolitor.github.io/digitalcare/?lang=de)

- `index.html`: bilingual interface and limitations.
- `app.js`: local file reading, selected header checks, SHA-256 fingerprints duplicate grouping, archive comparison, format statistics, care recommendations and demo files.

No file upload or file modification. The page restricts network connections through its content security policy. Hashing is limited to 64 MiB per file; a matching header does not prove full integrity. JSON reports contain private filenames and fingerprints.

Export dated JSON reports, compare previous inventories and check backup content independently of filenames. Demo reports are marked and cannot be imported as personal baselines. Next: validate real browser behavior and improve format checks. No automatic repair or deletion.

For local testing, serve the repository through localhost and open `/digitalcare/`. Test a known duplicate, an empty file, a mislabeled file, a large file and report export. Run automated checks from the repository root with `node tests/digitalcare-check.mjs`. The suite includes a simulated DOM and real SHA-256 hashing; real browser testing is not yet confirmed.
