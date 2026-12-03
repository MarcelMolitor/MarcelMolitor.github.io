# Baseline transcriptional context of the MGLL–ABHD6–ABHD12 pattern
2026-12-03 · MOLITOR Research · exploratory post hoc analysis.

Reuse 62 matched region sets and 38 donor-title keys from [GSE249315](gse249315-ecs-joint-triad-report.md). Baseline is untreated culture, not in vivo expression. Average region log2(CPM+p) values per key. Directional triad score is (MGLL minus ABHD6 minus ABHD12 LPS–IFNy contrasts)/3. Compare baseline of five candidate genes between keys exhibiting the joint sign pattern and remaining keys; quantify descriptive Spearman correlation with score. No model fitting or predictive validation.

| Gene | Median baseline log2(CPM+0.5), triad | Other | Spearman |
|---|---:|---:|---:|
| MGLL | 7.912 | 7.923 | +0.174 |
| ABHD6 | 4.324 | 3.457 | +0.350 |
| ABHD12 | 4.713 | 4.889 | -0.129 |
| CXCL10 | 3.878 | 4.178 | -0.119 |
| NFKBIA | 10.915 | 10.509 | +0.097 |

ABHD6 has the largest absolute descriptive association in this five-gene panel. Correlation 0.348–0.354 across pseudocounts; leave-one-key-out range 0.313–0.450 at p=0.5. Higher untreated ABHD6 is a candidate for future validation, not a predictor established by this analysis. ABHD6 participation in 2-AG hydrolysis has been described experimentally (https://pmc.ncbi.nlm.nih.gov/articles/PMC2970523/). Shared gene-specific regulation, tissue composition, region, donor mapping and sample selection can confound this association. No statistical tests, independent validation, biological mechanism, activity or novelty claim.

[Code](gse249315_triad_baseline.py) · [Results](gse249315-triad-baseline-results.json). Run with same inputs as joint triad study: `python3 gse249315_triad_baseline.py /path/to/files`. Own report and derived aggregates CC BY 4.0; source data and code not relicensed.
