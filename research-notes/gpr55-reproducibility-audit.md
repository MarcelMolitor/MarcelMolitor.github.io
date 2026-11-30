# GPR55 reproducibility audit

30 November 2026 · Independent AI-assisted exploratory research.

Local rerun of archived `reproduce.py`: PASS, 6/6 indices match expected values to three decimal places. All six SHA-256 manifest entries passed before rerun. [Results CSV](gpr55-reproduced-results.csv).

Inputs: 9tc8-contact-matrix.csv (9083 bytes), bi6229_contacts.csv (21007 bytes), gpr55_distances.csv (30994 bytes). These archived derived matrices and the complete local reproduction bundle are not yet published in this repository. The audit verifies arithmetic, not original coordinate extraction, ligand identity or biological validity. No independent replication or peer review.

Deutsch: Lokaler Wiederholungslauf erfolgreich; sechs von sechs Distanzindizes auf drei Dezimalstellen reproduziert. Alle sechs Prüfsummen vor dem Lauf bestätigt. Vollständige Eingangsmatrizen noch nicht im Repository. Keine Rohkoordinatenvalidierung.

## Update: public data audit

The three complete CSV text exports are now available in [gpr55-data](gpr55-data/). A subsequent read-back from GitHub reproduced all six indices from 1,686 records. The earlier publication-gap statement above describes the historical local audit. Byte-identical equivalence with the original archives was not verified. [Regression script](verify_gpr55_public_data.py) and automated workflow are available; workflow completion not yet verified. Coordinate extraction remains unvalidated.
