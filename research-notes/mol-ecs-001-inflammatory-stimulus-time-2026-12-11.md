# MOL-ECS-001 — inflammatory stimulus × time Cnr2 expression

2026-12-11 · Exploratory graphical sensitivity analysis · Marcel Molitor / MOLITOR Research · AI-assisted · Not peer reviewed.

Grabon et al. 2024 [10.1186/s12974-024-03202-8](https://doi.org/10.1186/s12974-024-03202-8), Figures 6H, 7H. Murine BV2 cells, calibrated RT-qPCR, LPS or IFNγ, each 100 ng/ml in source experiment. Shared time points 8 and 24 h, n=3/condition according to captions. Figure graphical-summary estimates, not independent digitization or raw observations: LPS 0.42 and 0.45; IFNγ 2.05 and 0.40 fold relative to respective control. Source reports opposing associations between inflammatory index and CB2 mRNA under the two stimuli. 

Compute difference-of-differences (IFN24−LPS24)−(IFN8−LPS8) = −1.68 normalized fold-change units. Log2 ratio-of-ratios −2.457. Enumerate all 16 extreme perturbations of four point estimates at each assumed reading tolerance. 

| Tolerance each point | Linear contrast bounds | log2 ratio bounds |
|---:|---:|---:|
| ±0.05 | −1.88 to −1.48 | −3.019 to −1.919 |
| ±0.10 | −2.08 to −1.28 | −3.623 to −1.392 |
| ±0.20 | −2.48 to −0.88 | −5.055 to −0.314 |

Negative contrast direction survives tested tolerances. Not a confidence interval or interaction p-value; separate controls/experimental batches, individual data and variances not retrieved. The small late difference does not demonstrate a significant reversal. Different stimulus times are not CB2 ligand exposure times; outcome is receptor transcript, not downstream receptor function. 

DE: Die relative Cnr2-Expression hängt in diesem Zellmodell von Entzündungsreiz und Zeitpunkt ab. Dies ist ein mechanistischer Hinweis, keine Prüfung einer kausalen CB2-Wirkung. EN: This is a stimulus-by-time descriptive contrast for expression, not a CB2 perturbation × state × duration experiment. No direct validation or novelty claim. 
[Python](mol-ecs-001-inflammatory-stimulus-time.py) · [JSON](mol-ecs-001-inflammatory-stimulus-time-results.json).
