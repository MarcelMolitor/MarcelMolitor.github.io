# MOL-ECS-001-REPRO-03 — Continuous integration
2026-12-01 · AI-assisted software quality infrastructure.

Workflow: [.github/workflows/cb2-repro.yml](../.github/workflows/cb2-repro.yml), commit 556f8d54ece761ae53b50c5f2ca927752599bb99. Runs on relevant pushes, pull requests and manual dispatch, on Ubuntu with Python 3.11 and 3.13. Executes REPRO-01 and REPRO-02, preserves regression JSON as artifacts for 30 days, propagates nonzero status through tee via pipefail. Read-only repository permissions; 20-minute job limit. Third-party actions use major-version tags, not immutable SHAs.

Workflow creation confirmed; actual GitHub Actions run status and cross-version results not yet verified. No biological validation. Coverage limited to core solver and MODEL-15 regression. See [REPRO-01](MOL-ECS-001-REPRO-01.md) and [REPRO-02](MOL-ECS-001-REPRO-02.md).

Deutsch: Automatisierte rechnerische Qualitätskontrolle eingerichtet; erster CI-Lauf noch nicht bestätigt.
