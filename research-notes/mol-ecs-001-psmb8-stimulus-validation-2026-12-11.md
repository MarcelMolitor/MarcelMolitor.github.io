# MOL-ECS-001 — Psmb8 stimulus-specific interaction audit

2026-12-11 · Exploratory secondary analysis · Marcel Molitor / MOLITOR Research · AI-assisted · Not peer reviewed.

Candidate panel selected from Sobue et al. [10.1038/s41419-024-07249-6](https://doi.org/10.1038/s41419-024-07249-6): Psmb8, Tnf, Cxcl10, H2-D1 (H2d proxy, nomenclature not proven equivalent). Source [GSE173337](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337), [10.1002/glia.24089](https://doi.org/10.1002/glia.24089), [matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE173nnn/GSE173337/suppl/GSE173337_norm_count.txt.gz), [metadata](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE173nnn/GSE173337/soft/GSE173337_family.soft.gz). Same original GSE173337 experiment, 16h RNA sampling. Independent from Sobue, but different species/cell outcome and intervention (mouse microglia genotype rather than astrocyte response to agonist-conditioned medium); no exact replication.

Compute KO response minus WT response on log2(normalized count+0.5). Conditional independent four-group Welch-type contrast; BH over 12 (4 genes × 3 stimuli). All 27 libraries vs balanced 24 excluding extra WT control 2186–2188; pseudocount 0.5,1,5. Donor independence not verified, strain confounded with genotype. 

| Psmb8 stimulus | Full effect | Balanced effect | Balanced q |
|---|---:|---:|---:|
| LPS/IFNg | −1.172 | −1.262 | .00154 |
| CpG | +.051 | −.039 | .848 |
| Poly I:C | −1.566 | −1.656 | .00154 |

Both LPS/IFNg and Poly I:C effects remain negative and BH-positive under all tested variants. CpG direction is unstable and not significant. To avoid comparing significance labels, direct stimulus comparisons performed in a separately labeled 12-test family (four genes × three pairs, 3 samples in each group):
| Psmb8 direct contrast | log2 effect | p | q |
|---|---:|---:|---:|
| LPS/IFNg vs CpG | −1.223 | .001013 | .00243 |
| Poly I:C vs CpG | −1.617 | .000755 | .00227 |
| Poly I:C vs LPS/IFNg | −.394 | .020922 | .02319 |

No claim of genome-wide FDR or independent replication. DE: Psmb8 ist ein neuer priorisierter Kandidat für stimulusabhängige Cnr2-assoziierte Transkriptomantworten; kein Nachweis kausaler Rezeptorfunktion oder Dauerinteraktion. EN: Candidate-level follow-up supports stimulus-specific patterns in this dataset, with the genotype/strain caveat. Different cell endpoints preclude calling this a replication of Sobue Psmb8. 
[Baseline code](mol-ecs-001-psmb8-stimulus.py) · [Baseline results](mol-ecs-001-psmb8-stimulus-results.json) · [Direct contrast code](mol-ecs-001-psmb8-pairs.py) · [Direct results](mol-ecs-001-psmb8-pairs-results.json).
