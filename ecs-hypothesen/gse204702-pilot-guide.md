# MOLITOR Scientific Software — GSE204702 expression pilot
2026-12-04 · Technical screening / Technische Vorprüfung

## Setup / Installation
Python 3.12 with the dependency versions used in the successful [CI run](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47439098235).

```sh
python -m pip install numpy==2.2.6 scipy==1.15.3 h5py==3.13.0
python -m unittest -v test_gse204702_pilot
python gse204702_pilot.py sample.h5 > pilot-results.json
```

Run from the directory containing the [script](gse204702_pilot.py) and [test](test_gse204702_pilot.py). Replace sample.h5 with a local 10x filtered feature-barcode H5 matrix. / Im Ordner mit Skript und Test ausführen; sample.h5 durch die lokale H5-Datei ersetzen.

## Output / Ausgabe

| Field | Interpretation / Bedeutung |
|---|---|
| sha256 | File fingerprint / Dateiprüfsumme |
| eligible_barcodes | Barcodes with at least 1000 gene-expression UMIs / Barcodes mit mindestens 1000 RNA-UMIs |
| total_eligible_gene_umis | RNA-only denominator / RNA-Nenner ohne andere Messmodalitäten |
| targets | GPR55, CNR1, CNR2; missing or ambiguous features explicitly marked / fehlende oder mehrdeutige Gene gekennzeichnet |
| detection_fraction | Fraction of eligible barcodes with at least one target UMI / Anteil positiver Barcodes |
| aggregate_cpm | Target UMIs divided by total eligible RNA UMIs times one million / aggregierte normalisierte Expression |
| gpr55_cnr2_double_detection | Number of eligible barcodes with both targets detected; null if either feature is missing or ambiguous / gemeinsame Nachweise, null bei fehlender eindeutiger Zuordnung |

A zero count is not evidence of biological absence. A missing feature is not zero expression. / Nullzählungen belegen keine biologische Abwesenheit; fehlende Features sind keine Nullwerte.

## Scope / Grenzen
This pilot is not microglia-specific, does not identify donors and performs no inferential statistical tests. Ambient RNA, doublets, cell identity and sequencing depth require further controls. / Keine mikroglia-spezifische oder spenderbezogene Auswertung; keine Inferenzstatistik. Zellidentität, Umgebung-RNA, Doubletten und Sequenziertiefe müssen separat geprüft werden.

Original biological matrices have not yet been analysed. The CI result demonstrates a synthetic regression test, not biological validity. / Originaldaten noch nicht ausgewertet; CI-Erfolg ist keine biologische Validierung.

Source / Quelle: [GSE204702](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE204702). [Research report](gse139193-single-cell-report.md).
