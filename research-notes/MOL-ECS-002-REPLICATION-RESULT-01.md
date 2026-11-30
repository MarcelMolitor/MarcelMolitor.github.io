# MOL-ECS-002 — exploratory replication result 01
2026-11-30. AI-assisted secondary analysis; not peer-reviewed.
Verified GitHub Actions run https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/46397983066, commit 7b5c2a868cb8a422ef0dcbce231be9719ec6462b. Three replication jobs and pilot completed successfully. GSE204702.
| Sample | n | Neither | CNR2 only | GPR55 only | Both |
|---|---:|---:|---:|---:|---:|
| PM039 | 992 | 991 | 0 | 1 | 0 |
| PM043 | 2656 | 2640 | 7 | 9 | 0 |
| PM048 | 3216 | 3207 | 8 | 1 | 0 |
| PM052 | 1904 | 1898 | 1 | 5 | 0 |
| Descriptive sum | 8768 | 8736 | 16 | 16 | 0 |
Threshold >=1 UMI. At >=2 UMI all 8768 cells had neither target detected. All annotation positions passed reproduced QC. Each additional sample had one matching metadata sheet 1 row and zero sheet 3 rows. Exact donor labels, region and independence require direct metadata verification. Positional mapping remains provisional.
Expected joint detection under illustrative within-sample independence with observed margins: 0*1/992 + 7*9/2656 + 8*1/3216 + 1*5/1904 = approximately 0.0288 cells across samples. Zero overlap is unsurprising, not evidence against interaction. No pooled-cell significance testing; no disease or population inference. Sparse counts, ambient RNA and gene-specific dropout remain limitations. No protein or functional interaction inference. Hypothesis unresolved. Next: verify donor and region metadata, compare controls and assess marker detection across samples. 
