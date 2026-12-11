# GSE99074 — human microglia ECS expression feasibility check
Marcel Molitor · 2026-12-11 · AI-assisted exploratory secondary analysis; not peer-reviewed.

Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE99074
Input files: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE99nnn/GSE99074/suppl/GSE99074_HumanMicrogliaBrainCounts.txt.gz and https://ftp.ncbi.nlm.nih.gov/geo/series/GSE99nnn/GSE99074/soft/GSE99074_family.soft.gz
SHA256 counts: c551a58db1cc235174b857490dfdf5c4987ab1897f3d539a2244fcfebddf58f2
SHA256 SOFT: 6874bd943656b54c72dba5a88a8287e9567c4ba45a3f95630b9e5375b2feab7b

DE: GEO-Metadaten beschreiben 39 humane Mikroglia-, 16 Ganzhirn- und 10 Biopsieproben. Ein Probenname in der Matrix (S12110100) stimmt nicht mit dem SOFT-Titel (S1210100) überein; nicht ohne Prüfung gleichgesetzt, daher 38 Mikroglia-Proben ausgewertet. GPR55: positive bereitgestellte Werte 25/38, Median 5,5, Spanne 0–55. GPR34/TREM2 jeweils 38/38; FAAH 36/38; MGLL 37/38. CNR2 unter aktueller Ensembl-ID ENSG00000188822 fehlt in der Matrix; keine Aussage über Null-Expression oder gemeinsame Nachweise. Alle sechs IDs zuvor anhand Ensembl lookup/symbol geprüft. Die bereitgestellten Werte enthalten auch Bruchteile, daher nicht als unveränderte Integer-Rohcounts behandelt. Keine Normalisierung zwischen Proben, keine Inferenz, keine Protein- oder Rezeptoraktivitätsmessung. Direkter funktioneller Interaktionstest für MOL-ECS-002 nicht möglich.

EN: GEO metadata describe 39 human microglia, 16 whole-brain and 10 biopsy samples. One matrix title S12110100 does not exactly match SOFT title S1210100; excluded rather than silently reconciled. 38 microglia samples analysed. GPR55 positive in 25/38; median supplied value 5.5, range 0–55. GPR34/TREM2 positive in 38/38, FAAH 36/38 and MGLL 37/38. The CNR2 row for the current Ensembl ID ENSG00000188822 is absent; no inference of zero expression or joint detection. Six IDs checked previously against Ensembl lookup/symbol. Values include fractions; not interpreted as unaltered integer raw counts. No cross-sample normalization, inference or protein/activity assay. Not a direct functional interaction test.

Reproduction: python audit.py counts.gz family.soft.gz output_directory
Execution succeeded; 15 descriptive gene/source rows. Original inputs not redistributed. Next: inspect historical annotation/filtering for CNR2 and identify a donor-resolved dataset with both receptor rows. No new biological discovery or DOI claimed.
