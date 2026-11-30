# MOL-ECS-002 — external exploratory result 01
2026-11-30. AI-assisted secondary analysis; not peer-reviewed.
Verified workflow https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/46399601129, commit 10d40a08d9232806c6feb49d0ded37a2c6c2039a. GSE162807.
All counts below at target threshold >=1 UMI. Marker OR selection uses TMEM119, ITGAM, CX3CR1; not original author cluster labels.
| Sample | Subset | n | CNR2 only | GPR55 only | Both | Neither | Median raw UMI |
|---|---|---:|---:|---:|---:|---:|---:|
| SC004 | All | 1394 | 3 | 2 | 0 | 1389 | 4893.5 |
| SC005B | All | 3211 | 6 | 0 | 0 | 3205 | 3569 |
| SC010 | All | 5510 | 5 | 12 | 0 | 5493 | 8480 |
| SC004 | Marker >=1 | 478 | 0 | 1 | 0 | 477 | 6301 |
| SC005B | Marker >=1 | 1087 | 1 | 0 | 0 | 1086 | 5005 |
| SC010 | Marker >=1 | 3076 | 2 | 6 | 0 | 3068 | 11310.5 |
| SC004 | Marker >=2 | 81 | 0 | 1 | 0 | 80 | 7662 |
| SC005B | Marker >=2 | 269 | 0 | 0 | 0 | 269 | 6230 |
| SC010 | Marker >=2 | 1555 | 2 | 6 | 0 | 1547 | 12729 |
All external target counts are below 2 UMI. Marker >=1 descriptive total: n=4641, CNR2=3, GPR55=7, both=0. Marker >=2 descriptive total: n=1905, CNR2=2, GPR55=7, both=0. All barcodes total n=10115, CNR2=14, GPR55=14, both=0.
Earlier GSE204702 ALS cohort: n=9568, CNR2=16, GPR55=21, both=0. Descriptive rates 0.1672% and 0.2195%; external marker >=1 rates 0.0646% and 0.1508%. These are not comparable disease-effect estimates: study, chemistry, selection and tissue handling confounded; no matched harmonized QC, no original external cell annotations verified, ALS positional mapping provisional. Donor clinical eligibility and study independence not reverified here. Sparse detection and ambient RNA limit interpretation. Expected overlap under within-sample independence of observed margins in external marker >=1: 2*6/3076=0.0039 cells. Zero overlap does not establish absence of receptor expression or interaction. Next apply identical marker selection and QC across both datasets, retain donor-level results and investigate original external labels. No pooled-cell significance testing.
