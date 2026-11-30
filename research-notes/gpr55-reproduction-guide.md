# GPR55 coordinate audit: reproduction guide

Exploratory computational research. Run from the repository root with Python 3.12 in a clean virtual environment. The original audit used the six downloaded mmCIF files; subsequent downloads may differ if PDB entries are revised.

```sh
python -m venv .venv
# Activate the virtual environment before installing dependencies.
python -m pip install -r research-notes/gpr55-raw-requirements.txt
python research-notes/fetch_gpr55_coordinates.py
python research-notes/gpr55_raw_audit.py
python research-notes/verify_gpr55_public_data.py
python research-notes/verify_gpr55_raw_rows.py
```

The raw script writes `gpr55_raw_distances.csv` and `gpr55_raw_provenance.csv` beside itself. The penultimate command verifies archived indices. The final command compares newly generated raw distances with the archived matrices by PDB ID and UniProt position, residue identity and closest atom names, with absolute tolerance 1e-6 Å. Expected 1686 rows across six entries. Do not equate this tolerance with physical structural precision.

Sources: [9TC7](https://www.rcsb.org/structure/9TC7), [9TC8](https://www.rcsb.org/structure/9TC8), [9TC9](https://www.rcsb.org/structure/9TC9), [9GE2](https://www.rcsb.org/structure/9GE2), [9GE3](https://www.rcsb.org/structure/9GE3), [8ZX4](https://www.rcsb.org/structure/8ZX4). The downloader preserves existing files and uses the naming convention required by the original script. No independent biological validation or peer review is claimed.

Deutsch: Python-Umgebung erstellen, Abhängigkeiten installieren, Koordinaten herunterladen und Rohdatenberechnung starten. Die letzte Prüfung vergleicht neue Rohdaten mit den archivierten Tabellen einschließlich Atomnamen. Neu heruntergeladene PDB-Dateien können durch Revisionen abweichen.
