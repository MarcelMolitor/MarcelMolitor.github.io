# MOL-ECS-001 — independent immunoproteasome context crosscheck

2026-12-11 · Exploratory secondary analysis · Marcel Molitor / MOLITOR Research · AI-assisted · Not peer reviewed.

Candidate panel after GSE173337: Psmb5–10, Psme1–4. Prespecified follow-up scores as mean log2 expression of Psmb8/9/10 (immune core), Psmb5/6/7 (constitutive core), their difference. Two independent source datasets, not exact replication.

1. [eLife 96523](https://doi.org/10.7554/eLife.96523) [source data](https://cdn.elifesciences.org/articles/96523/elife-96523-data1-v1.xlsx), SHA256 1f3be4e9fa15a7f2a311836acb5038b020f06ea56d2e321d0d32b727f20c53b1. 19 samples (KO DD 6, WT DD 3, KO UnD 5, WT UnD 5). Sample-level log2(TPM+0.5); contrast (KO DD−WT DD)−(KO UnD−WT UnD); four-group Welch-type inference conditional on independent sample units, unknown animal-lesion mapping. BH families ten genes and three scores separately. FPKM and pseudocount .1/.5/1 sensitivity.
2. [GSE252964](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE252964), [10.1172/JCI175205](https://doi.org/10.1172/JCI175205), archive SHA256 473130e21e20d1733de3e37dea43df38b7a4d14ece552ac462c962e15f4b105d. One pooled microglia library per genotype, day 14; descriptive KO/WT log2 CPM ratio, QC filters and pseudocount .1/.5/1. No inferential p values. Previously identified Cnr2 feature QC anomaly remains unresolved.

| Score | Lesion interaction (TPM .5) | BH q | Microglia pool main effect (QC200 CPM .5) |
|---|---:|---:|---:|
| Immune core | +0.003 | .9918 | −0.037 |
| Constitutive core | +0.102 | .9918 | +0.090 |
| Relative core | −0.099 | .9918 | −0.127 |

Lesion relative effect −0.099 to −0.098 in six variants; 0/10 gene tests and 0/3 score tests pass FDR. Pooled relative main effect −0.129 to −0.121 across nine variants. Differences in biological state, allele and endpoints prohibit quantitative pooling or replication claims. The original GSE173337 Poly I:C relative interaction was −0.341 (balanced q .0425) but is not tested in these distinct designs. 

DE: Beide Gegenproben liefern keinen unabhängigen Nachweis eines stimulusabhängigen Immunproteasom-Interaktionseffekts. Die negativen relativen Punktschätzer sind deskriptiv, keine Bestätigung. EN: Context transportability check completed; exact matched stimulus and duration replication still open. No novelty claim.
[Lesion code](mol-ecs-001-immunoproteasome-lesion.py) · [Results](mol-ecs-001-immunoproteasome-lesion-results.json) · [Pool code](mol-ecs-001-immunoproteasome-pool.py) · [Results](mol-ecs-001-immunoproteasome-pool-results.json).
