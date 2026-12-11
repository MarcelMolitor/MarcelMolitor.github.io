# MOL-ECS-001 — human immunoproteasome transportability

2026-12-11 · Exploratory secondary analysis · Marcel Molitor / MOLITOR Research · AI-assisted · Not peer reviewed.

Source [GSE250616](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE250616), [10.1007/s11481-025-10254-x](https://doi.org/10.1007/s11481-025-10254-x). Same actual public featureCounts archive and HGNC mapping as prior HIV audit. Eight matched RNA-seq libraries, two MDM donors ND410/ND607 and two iPSC microglia lines WT10/WT14, infected + vehicle versus infected + JWH133 1 µM in each type. No matched mock+agonist condition or duration series. This is a ligand intervention, not genetically established CB2-specific causality. Cell types distinct sources.

All ten panel genes mapped, minimum count 31. Median-ratio normalization across all positive-in-eight features, or CPM; log2(normalized count+pseudocount .1/.5/1). Paired within-source drug minus vehicle changes, mean immune core PSMB8/9/10 minus constitutive PSMB5/6/7, Welch comparison iMg minus MDM (n=2 sources per type); BH across three score tests per variant. 

| Score | Median-ratio .5 contrast | q |
|---|---:|---:|
| Immune core | +0.382 | .290 |
| Constitutive core | +0.122 | .259 |
| Relative core | +0.260 | .290 |

Relative score CI conditional on independent sources −1.340 to +1.860. All six variants positive (+0.189 to +0.262), none significant; all four one-source-per-type comparisons positive in primary variant (0.124 to 0.396). Extremely small sample size, no proof of source equivalence or generalization. Contrast direction differs from mouse Poly I:C genotype-by-stimulus contrast; cannot directly equate drug-vs-vehicle/cell-type with genotype-by-stimulus, no pooled inference.

DE: Humaner Gegencheck zeigt keinen gesicherten Effekt. Positiver Punktschätzer, keine Replikation der murinen negativen Interaktion. EN: No evidence of transferable universal direction. Target specificity and exposure duration remain unvalidated. No novelty claim.
[Python](mol-ecs-001-human-immunoproteasome.py) · [JSON](mol-ecs-001-human-immunoproteasome-results.json).
