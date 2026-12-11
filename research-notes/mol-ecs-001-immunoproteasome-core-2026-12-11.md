# MOL-ECS-001 — immunoproteasome vs constitutive core

2026-12-11 · Exploratory candidate analysis · Marcel Molitor / MOLITOR Research · AI-assisted · Not peer reviewed.

Source [GSE173337](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337), [10.1002/glia.24089](https://doi.org/10.1002/glia.24089), normalized counts and SOFT metadata as in prior Psmb8 note. Canonical inducible catalytic subunits Psmb8/9/10 versus constitutive Psmb5/6/7; regulators Psme1–4. [Biological rationale](https://doi.org/10.1002/stem.1113). Candidate selection follows previous Psmb8 result (exploratory). Per sample average log2(normalized count+pseudocount) for each core; relative score = immune minus constitutive. Four-group Welch-type contrasts, 6 stimulus contrasts (3 vs baseline and 3 direct pairwise), BH separately over 60 gene tests and 18 score tests in each analysis variant. 27 full or 24 balanced libraries; pseudocount .5,1,5. Sample independence assumption and genotype/strain confounding remain.

| Stimulus | Immune core balanced effect (q) | Constitutive core effect (q) | Relative core effect (q) |
|---|---|---|---|
| LPS/IFNg | −0.839 (.0045) | −0.835 (.00023) | −0.004 (.979) |
| CpG | +0.575 (.0338) | −0.328 (.0332) | +0.904 (.0385) |
| Poly I:C | −1.435 (.00023) | −1.094 (.0121) | −0.341 (.0425) |

All three inducible catalytic genes have negative LPS/IFNg and Poly I:C interactions in balanced data. However, LPS/IFNg relative score is near zero; suppression is not selective for the immune core within this panel. Poly I:C relative score negative across six variants (−0.706 to −0.341, q < .05 in each); CpG relative score positive but significance depends on control selection (full q≈.126). Direct Poly I:C vs CpG relative contrast −1.245 (balanced q=.02091). Scores calculated per sample, not by treating genes as independent observations. No claim of biochemical proteasome assembly/function or genome-wide enrichment.

DE: Der PSMB8-Befund ist Teil eines größeren proteasomalen Musters. Besonders Poly I:C zeigt einen relativ zum konstitutiven Kern negativen Kontrast, während LPS/IFNg keine robuste relative Selektivität zeigt. Das ist eine explorative, dateninterne Hypothesenpräzisierung, keine unabhängige Replikation. EN: Relative transcriptional score is not protein activity. No duration axis; full hypothesis remains open, no novelty claim.
[Python](mol-ecs-001-immunoproteasome-core.py) · [JSON](mol-ecs-001-immunoproteasome-core-results.json).
