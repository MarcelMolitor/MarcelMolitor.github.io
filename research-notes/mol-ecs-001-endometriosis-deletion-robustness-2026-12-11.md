# MOL-ECS-001 — sample-deletion robustness / Stichprobenrobustheit

2026-12-11 · Exploratory secondary analysis, not peer reviewed · Marcel Molitor / MOLITOR Research · AI-assisted (ChatGPT).

Same published workbook from Lingegowda et al., [DOI 10.7554/eLife.96523](https://doi.org/10.7554/eLife.96523), [source file](https://cdn.elifesciences.org/articles/96523/elife-96523-data1-v1.xlsx), SHA256 1f3be4e9fa15a7f2a311836acb5038b020f06ea56d2e321d0d32b727f20c53b1. 19 relevant samples, four groups 6/3/5/5, 21 prior candidates. TPM log2(x+0.5), interaction (KO DD−WT DD)−(KO UnD−WT UnD). Enumerate every single deletion (19) and simultaneous one deletion per group (450) per gene. Not a bootstrap or confidence interval; scenarios overlap and are not independent. 

13/21 candidates retain sign in all single deletions; 10/21 retain sign across all 450 four-group deletions. Across all genes 376/399 single-deletion contrasts and 8282/9450 four-deletion contrasts retain the original sign. No probability interpretation.

| Gene | Full interaction | Range across 450 deletions | Same-sign scenarios |
|---|---:|---|---:|
| CTSD | −0.604 | −1.034 to −0.258 | 450 |
| NPC2 | −0.486 | −0.821 to −0.106 | 450 |
| GPR18 | −0.542 | −1.079 to −0.186 | 450 |
| TNF | −0.667 | −1.658 to −0.006 | 450 |
| LAMP1 | −0.307 | −0.499 to −0.127 | 450 |

Other fully direction-stable genes: Gbp5 and Gbp3 positive; Ctsb, Irf8, Cd63 negative. TNF and Cd63 approach zero in one or more scenarios. The prior all-sample analysis has zero BH-significant genes, and deletion robustness does not supersede multiplicity or uncertainty. No verified animal-to-lesion mapping, no exact microglial replication and no time contrast.

DE: CTSD, NPC2 und GPR18 behalten ihr negatives Vorzeichen unter allen definierten Stichprobenausschlüssen; das rechtfertigt Priorisierung, keine Bestätigung. EN: robustness is internal to this dataset, not independent biological validation. Full MOL-ECS-001 remains open.

[Python](mol-ecs-001-endometriosis-deletion.py) · [JSON](mol-ecs-001-endometriosis-deletion-results.json).
