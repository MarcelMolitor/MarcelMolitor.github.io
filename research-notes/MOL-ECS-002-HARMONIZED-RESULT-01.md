# MOL-ECS-002 — harmonized exploratory result 01
2026-11-30. AI-assisted secondary analysis, not peer-reviewed.
Verified workflow https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/46400077433 at commit 36bdc32917af9e5464788f2881d1b538591ed793. All eight jobs succeeded.
Common fixed QC: filtered UMI >500 and <10000; mitochondrial fraction <15%. Marker OR: TMEM119, ITGAM, CX3CR1 >=1 UMI. Sensitivity subset: 2000–6000 filtered UMI inclusive. All target counts in tables at >=1 UMI. No original cell labels used in this harmonized analysis.
| Sample | QC marker n | CNR2 only | GPR55 only | Both | Depth subset n | CNR2 only | GPR55 only | Both |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PM039 | 580 | 0 | 1 | 0 | 315 | 0 | 1 | 0 |
| PM043 | 2007 | 6 | 6 | 0 | 1314 | 4 | 3 | 0 |
| PM048 | 2752 | 8 | 0 | 0 | 1641 | 7 | 0 | 0 |
| MA004 | 396 | 0 | 3 | 0 | 225 | 0 | 0 | 0 |
| PM052 | 831 | 1 | 5 | 0 | 607 | 1 | 5 | 0 |
| SC004 | 460 | 0 | 0 | 0 | 263 | 0 | 0 | 0 |
| SC005B | 1037 | 1 | 0 | 0 | 715 | 1 | 0 | 0 |
| SC010 | 1723 | 0 | 3 | 0 | 533 | 0 | 1 | 0 |
| ALS descriptive sum | 6566 | 15 | 15 | 0 | 4102 | 12 | 9 | 0 |
| External descriptive sum | 3220 | 1 | 3 | 0 | 1511 | 1 | 1 | 0 |
| All | 9786 | 16 | 18 | 0 | 5613 | 13 | 10 | 0 |
At target >=2 UMI only MA004 has one GPR55-only detection in QC marker subset; none in depth subset. Stricter marker >=2 UMI with QC: ALS n=3976, CNR2=12, GPR55=8, both=0; external n=1043, CNR2=0, GPR55=3, both=0. All six selection variants across eight samples have zero co-detection at both target thresholds. These are overlapping subsets, not independent replicates. Fixed QC and common marker selection are exploratory choices; marker-positive barcodes not guaranteed microglia. Restricted UMI range is not exact depth matching or random downsampling. Study and diagnosis remain confounded; no disease-effect estimate, pooled-cell significance or receptor function inference. Rare single-UMI counts may reflect ambient RNA. Next: donor-level descriptive sensitivity, independent annotation verification, targeted protein/functional evidence. Hypothesis remains unresolved.
