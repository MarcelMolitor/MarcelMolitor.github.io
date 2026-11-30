# Evidence atlas inventory audit / Bestandsprüfung

Run from the repository root with Python 3 (standard library only):

```sh
python -m unittest discover -s ecs-evidenzatlas -p 'test_*.py' -v
python ecs-evidenzatlas/audit_inventory.py
```

2026-11-30: all five unit tests passed on local copies whose Git blob hashes matched the repository: audit_inventory.py `c2839bc5932c4a3c884d859558a541496db8a0a6`, test_audit_inventory.py `224dfdb7690d7ac0c7a4f219a7300b3182728858`. Direct network retrieval in the execution environment failed; file contents were retrieved using the GitHub connector and reconstructed locally with matching hashes. The unit tests use synthetic HTML fixtures. They do not establish the accuracy of PubMed/DOI metadata, scientific findings or clinical validity. The full inventory script against the current HTML files was not executed in this test run.

## Maintenance / Pflege

Run both commands after modifying either atlas language version. Investigate nonzero exit codes before publishing further changes. Record the tested commit, test output and limitations. A passing test does not substitute for external source verification or full-text appraisal.

Beide Befehle nach Änderungen der Sprachversionen ausführen. Fehler vor weiteren Veröffentlichungen untersuchen. Getesteten Commit, Testergebnis und Grenzen dokumentieren. Technische Tests ersetzen weder externen Quellenabgleich noch Volltextbewertung.
