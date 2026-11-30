# MOL-ECS-002 — exploratory pilot result 02: marker diagnostics
2026-11-30. AI-assisted secondary analysis, not peer-reviewed.
Verified workflow https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/46397442694 at commit f7a4acfb77eb9176ac8203b8376c4550077ff6bb. GSE204702, GSM6186059 PM052; 1904 author-annotated cells, provisional positional mapping. All 14 target symbols uniquely matched.
| Gene | >=1 UMI | >=2 UMI | Total UMI |
|---|---:|---:|---:|
| P2RY12 | 209 | 28 | 247 |
| TMEM119 | 199 | 32 | 239 |
| CX3CR1 | 450 | 165 | 761 |
| AIF1 | 1441 | 1195 | 9883 |
| CSF1R | 1084 | 605 | 2431 |
| TYROBP | 1285 | 994 | 5640 |
| C1QA | 1387 | 1105 | 8858 |
| C1QB | 1615 | 1385 | 16710 |
| C1QC | 1418 | 1152 | 10077 |
| SALL1 | 63 | 10 | 75 |
| ACTB | 1707 | 1511 | 14933 |
| GAPDH | 1573 | 1307 | 12765 |
| CNR2 | 1 | 0 | 1 |
| GPR55 | 5 | 0 | 5 |
Raw UMI per cell median 4010.5 (IQR 2520–6005.25), filtered median 3272 (IQR 2173.5–4584.75), mitochondrial percent median 5.5053 (IQR 3.4141–8.2743).
Marker detection supports compatibility with published microglial annotations, but does not independently verify cell identity or positional matching. General RNA detection does not rule out gene-specific dropout, ambient RNA, state effects or technical bias. Single sample; no donor-level generalization or receptor interaction inference. H002 (MOL-ECS-002, not food atlas H002) remains unresolved. Next: independent donor replication with exact sample metadata, QC and annotation compatibility; compare annotated and other QC-passing barcodes as a mapping diagnostic, not as ground-truth cell classes.
