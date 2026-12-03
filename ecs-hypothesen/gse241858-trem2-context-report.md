# TREM2 genotype context of the short-time MGLL contrast
2026-12-03 · MOLITOR Research · post hoc descriptive extension.

[GSE241858](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE241858), PMID 37969043. Compare three complete WT and three R47H/+ title keys with identical suffix labels A_2, B_1, B_2; exclude A_1 in both for comparability. No assumption of independent donors or paired genotype samples. Count-row sum CPM; median within-title LPS–IFN log2 contrasts at p=0.5.

| Gene | WT median | R47H median | Difference of medians |
|---|---:|---:|---:|
| MGLL | +0.289 | +0.154 | -0.135 |
| ABHD6 | +0.509 | +0.315 | -0.194 |
| ABHD12 | +0.162 | +0.021 | -0.140 |

MGLL contrasts positive in all six selected title keys. All three mutant-group medians smaller, but tiny groups, line/batch factors and selection preclude genotype interaction or causal claims. This is not an independent model of the WT analysis or evidence of clinical effects. Sensitivity p=0.1,1.0 in JSON. No inferential tests or protein/lipid measurements.

[Code](gse241858_trem2_context.py) · [Results](gse241858-trem2-context-results.json). Same input as primary screen. Run `python3 gse241858_trem2_context.py counts.gz`. Own report and aggregates CC BY 4.0; source material and code not relicensed.
