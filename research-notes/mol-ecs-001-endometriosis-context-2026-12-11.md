# MOL-ECS-001 — Independent tissue-context test / Unabhängiger Gewebekontext-Test

2026-12-11 · Exploratory secondary analysis, not peer reviewed · Marcel Molitor / MOLITOR Research · AI-assisted (ChatGPT).

Source: Lingegowda et al., [eLife 96523](https://elifesciences.org/articles/96523), [PMC11315450](https://pmc.ncbi.nlm.nih.gov/articles/PMC11315450/), Source data 1: [XLSX](https://cdn.elifesciences.org/articles/96523/elife-96523-data1-v1.xlsx), SHA256 1f3be4e9fa15a7f2a311836acb5038b020f06ea56d2e321d0d32b727f20c53b1. Bulk RNA-seq, mouse endometriosis-like lesions, day 7. Metadata sheet maps 30 samples: 11 CNR1 KO excluded; CNR2 KO DD 6, WT DD 3, CNR2 KO UnD 5, WT UnD 5. Genotype of both donor and recipient matched, not cell-specific. Independent groups reported, but lesion-to-animal identifiers not provided in workbook; inference conditional on sample independence.

## Methods
Preselected 21 genes from earlier MOL-ECS-001 immune/lysosomal candidate lists, before inspecting expression. Compute sample log2(TPM + 0.5). Interaction = (KO DD − WT DD) − (KO UnD − WT UnD). Welch-type independent four-group contrast, Satterthwaite df, two-sided t test, BH across 21 genes. Sensitivity pseudocount 0.1 and 1. Not DESeq2, not raw count inference. No time contrast. 

## Results
16/21 negative interactions at 0.5; not independent gene replicates. 1 nominal p<0.05 (Lamp1), 0/21 BH q<0.05 at all three pseudocounts.
| Gene | Interaction log2 | p | q |
|---|---:|---:|---:|
| Gpr18 | −0.542 | .2320 | .5412 |
| Npc2 | −0.486 | .0832 | .4368 |
| Tnf | −0.667 | .3378 | .6410 |
| Ctsd | −0.604 | .0566 | .4368 |
| Lamp1 | −0.307 | .0401 | .4368 |

Ctsd direction differs from the exploratory GSE173337 microglial stimulus interaction reported previously, but the state contrast and tissue are different; this is a transportability comparison, not an exact replication or a significant reversal. Bulk cell composition, constitutive KO compensation, small WT DD group, and unknown lesion-to-animal mapping limit interpretation. No universal direction established.

DE: Kein Kandidat besteht die FDR-Korrektur. Der Befund ist ein eigenständiger, negativer Kontexttest; er bestätigt weder eine kausale Zellzustandsinteraktion noch Interventionsdauer. EN: No candidate meets multiplicity-corrected significance; this is distinct biological material but not a matched microglial replication. The full hypothesis remains open.

[Analysis code](mol-ecs-001-endometriosis-context.py) · [All results](mol-ecs-001-endometriosis-context-results.json). Reproduce with Python, numpy, scipy and openpyxl, passing downloaded XLSX path.
