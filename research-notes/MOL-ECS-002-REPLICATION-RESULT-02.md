# MOL-ECS-002 — exploratory replication result 02
2026-11-30. AI-assisted secondary analysis, not peer-reviewed.
Verified workflow https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/46398561742 at commit 66e48657978969e0fceef4a4aae5f5181aea4540. Table S1 confirms five distinct published donor IDs ALS1–ALS5, region SC, diagnosis ALS, chemistry v3.
| Donor | Sample | n | CNR2 only | GPR55 only | Both | Neither |
|---|---|---:|---:|---:|---:|---:|
| ALS1 | PM039 | 992 | 0 | 1 | 0 | 991 |
| ALS2 | PM043 | 2656 | 7 | 9 | 0 | 2640 |
| ALS3 | PM048 | 3216 | 8 | 1 | 0 | 3207 |
| ALS4 | MA004 | 800 | 0 | 5 | 0 | 795 |
| ALS5 | PM052 | 1904 | 1 | 5 | 0 | 1898 |
| Descriptive sum | | 9568 | 16 | 21 | 0 | 9531 |
Threshold >=1 UMI. At >=2 UMI one GPR55-only cell in MA004, all other cells neither (9567). Prior four sample results from run 46397983066; MA004 and metadata verified in current run. All jobs completed successfully. MA004 median raw UMI 2931.5, filtered UMI 2248.5, mitochondrial fraction 7.2746%. Positional cell mapping remains provisional; no independent barcode identity proof. Expected joint detection under illustrative within-sample independence remains about 0.0288 cells. Zero overlap does not falsify receptor interaction. No matched non-ALS control identified among explicitly SC-labelled GEO titles in GSE204702. No disease-specific or population inference. Next: independent mapping verification and external matched control dataset selection. No clinical claims.
