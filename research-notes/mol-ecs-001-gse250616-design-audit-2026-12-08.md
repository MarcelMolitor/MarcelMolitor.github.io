# MOL-ECS-001 — Human GSE250616 design audit
Date: 2026-12-08. Metadata-derived design audit, no expression reanalysis.

Sources: [GEO GSE250616](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE250616), [Starr et al. 2025](https://doi.org/10.1007/s11481-025-10254-x), PMID 41075102. GEO sample listing retrieved via indexed record; direct GEO page returned a CAPTCHA.

## Sample manifest (source labels, not inferred pairing across cell types)

| Cell type | Source ID | Mock vehicle | HIV vehicle | HIV JWH-133 |
|---|---|---|---|---|
| MDM | ND224 | GSM7982922 | GSM7982921 | absent |
| MDM | ND410 | GSM7982925 | GSM7982924 | GSM7982923 |
| MDM | ND607 | GSM7982928 | GSM7982927 | GSM7982926 |
| iMg | WT6 | GSM7982930 | GSM7982929 | absent |
| iMg | WT10 | GSM7982933 | GSM7982932 | GSM7982931 |
| iMg | WT14 | GSM7982936 | GSM7982935 | GSM7982934 |

16 libraries: 6 mock vehicle, 6 HIV vehicle, 4 HIV agonist. Four complete within-source HIV treatment pairs, two per cell type. No mock agonist arm. Treatment starts 24 h after infection, replenished every 48 h; RNA collected on day 9 after infection. One RNA time point.

## Estimability audit
Primary exploratory contrast: (JWH133 minus HIV vehicle in iMg) minus (JWH133 minus HIV vehicle in MDM), on gene-wise log expression scale. Restrict primary analysis to eight matched HIV libraries. Use donor/source fixed effects nested in cell type and separate treatment effects per cell type, not an additional redundant cell-type intercept. Design columns: four source indicators plus MDM-treatment and iMg-treatment indicators. Rank 6 of 6, residual df 2 (verified algebraically: within-source untreated/treated pairs identify the two treatment columns independently of source intercepts). No assumption that the MDM and iMg sources are matched donors. Negative-binomial dispersion borrowing does not remove small biological sample limitations. Prespecify CNR2, GPR18, NPC2, TNF, NLRP3, ISG15, USP18, ABHD12, GPR55; report effect estimates, uncertainty, BH adjustment within stated test family; distinguish low expression from absent effect. Four unpaired HIV/mock libraries can inform baseline/infection analyses, not supply missing agonist observations. Use all six mock/HIV vehicle pairs for separate infection contrast. No treatment-by-infection interaction identifiable without mock agonist. No duration interaction identifiable. No causal CB2 specificity proven by agonist label alone.

## Interpretation
Published findings suggest cell-type differences in cytokine and transcriptional responses, providing contextual human evidence, not an exact replication of mouse genotype-by-TLR stimulus effects. The fixed-duration study cannot resolve the duration component. Raw archive GSE250616_RAW.tar (69.5 MB) listed by GEO; not downloaded or analyzed in this round. Verify actual counts, source identity, processing and receptor-specific controls before fitting.

## Deutsch
16 Bibliotheken, vier vollständige HIV-Behandlungspaare (je zwei pro Zelltyp). Der Zelltyp-mal-Behandlung-Kontrast ist unter dem angegebenen Modell schätzbar, aber mit nur zwei Paaren pro Zelltyp sehr unsicher. Ein Zeitinteraktionstest ist nicht möglich. Keine neuen Expressionsbefunde. Evidenzstatus MOL-ECS-001: teilweise gestützt; Interventionsdauer bleibt offen.
