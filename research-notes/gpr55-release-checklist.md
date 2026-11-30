# GPR55 reproducibility dataset — release candidate 1.0.0

Proposed author: Marcel Molitor (ORCID 0009-0001-4573-3131; verify account ownership before deposit). AI-assisted analysis. This is a draft deposit checklist, not a published Zenodo record.

## Package inventory (relative to research-notes)
- gpr55-data/9tc8-contact-matrix.csv
- gpr55-data/bi6229_contacts.csv
- gpr55-data/gpr55_distances.csv
- gpr55-reproduced-results.csv
- gpr55_proximity.py
- verify_gpr55_public_data.py
- gpr55_raw_audit.py
- fetch_gpr55_coordinates.py
- verify_gpr55_raw_rows.py
- gpr55-raw-requirements.txt
- gpr55-reproduction-guide.md
- gpr55-raw-coordinate-audit.md
- gpr55-full-row-audit.md
- gpr55-local-regression-run.md
- gpr55-zenodo-metadata.json

## Before deposit
1. Freeze a repository commit and construct a ZIP with this directory structure.
2. Run the exact published scripts in a clean environment; record output, versions and SHA-256 manifest. Check downloaded coordinate hashes against the local execution record.
3. Include the generated provenance and row comparison outputs, or clearly identify them as absent.
4. Verify primary structure citations and applicable reuse terms; choose and document licenses for original code and derived data. No license selection is presumed.
5. Confirm creator identity and metadata, then deposit as a dataset on Zenodo. Record the assigned DOI only after publication.

The input structures are external PDB deposits, not original experimental structures produced by this project. The reported agreement concerns numerical reproduction from the same structural models, not experimental precision or independent biological validation.
