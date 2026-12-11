# GSE221013 — human microglia LPS time-course feasibility check
Marcel Molitor · 2026-12-11 · AI-assisted exploratory secondary analysis, not peer-reviewed.
Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE221013
Inputs: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE221nnn/GSE221013/suppl/GSE221013_RAW.tar and https://ftp.ncbi.nlm.nih.gov/geo/series/GSE221nnn/GSE221013/soft/GSE221013_family.soft.gz
SHA256 tar c00da4e24c245b020f1c9fed8e466e0ad2c21e9bc1b1e4dc9553b60ff720ac0b
SHA256 SOFT 3dc6ccf3682aacde6b4d810f12cc9255063aa0cd4ddf9a2cc06d845eb4950e20

DE: Ausschließlich 12 humane iMGL-Bibliotheken ausgewertet, Mausproben strikt ausgeschlossen. Vier Replikatlabels je Kontrolle, 4 h und 24 h LPS; keine bestätigten unabhängigen Donoren. Gene anhand Ensembl-ID, Titel via GEO-GSM, vollständige Matrix pro Bibliothek mit nichtnegativen Integerwerten; einfache Bibliothekssummen-CPM. GPR55 in allen 12 bereitgestellten Genzeilen null; kein Beweis biologischer Abwesenheit, keine aussagekräftige LPS-Reaktionsanalyse möglich. CNR2-Kontrolle 4/4 positiv, 4 h 4/4, 24 h 3/4. Median CPM 0,788, 0,368, 0,312. Gegen Kontrolle bei 4 h alle vier Replikatlabels niedriger, bei 24 h drei niedriger, eines höher. Geringe Counts (Kontrollmedian 8), keine Inferenz, keine direkte Rezeptorperturbation. Kein unabhängiger regionaler SVZ–GFM-Test. Keine Entdeckung oder Kausalbehauptung.

EN: Only 12 human iMGL libraries analysed, mouse samples excluded; four replicate labels each at control, 4 h and 24 h LPS, not confirmed independent donors. Stable Ensembl IDs matched, GSM metadata matched; nonnegative integer counts summed to simple library CPM. GPR55 zero in all 12 supplied gene rows, not evidence of biological absence and no informative response contrast. CNR2 median CPM 0.788, 0.368, 0.312; four lower at 4 h and three lower/one higher at 24 h against matched control labels. Small counts, no inference, no direct perturbation, no independent regional test. No novelty claim or DOI.
Reproduce: python audit.py counts.tar family.soft.gz output_directory; executed successfully, 18 summary and 48 contrast rows. Original inputs not redistributed.
