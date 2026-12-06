# Genome-wide GPR18 residual coexpression audit

2026-12-06. Recomputed from the two GSE173337 expression matrices and sample manifest (27 samples). Restrict to protein-coding annotated entries with unique nonmissing symbols, excluding Gpr18 itself and targets with undefined correlations in either matrix. Center each transcript within eight genotype/stimulus cells. Pearson correlations, nominal two-sided t tests with 18 residual degrees of freedom; BH over 31,872 tests (15,936 targets × two representations). Rank by mean signed correlation.

| Target | Corrected r | Log2 r | Mean r | Rank | Corrected q | Log2 q |
|---|---:|---:|---:|---:|---:|---:|
| Nlrc5 | .806854 | .851831 | .829342 | 1 | .049862 | .020024 |
| Aars | -.911389 | -.879606 | -.895498 | 15936 | .000736 | .005155 |

Only these two targets meet q<.05 in both representations. Nlrc5 is the highest positive mean correlation; Aars the lowest signed mean correlation. This is exploratory pooled residual coexpression, not genotype-specific correlation or causal evidence. Anchor selected after prior analyses; BH family does not cover the entire research program. Annotation is taken from source table, not independently curated. Both matrices represent one experiment; approximate residual assumptions, uncertain biological independence and potential strain confounding remain limitations. No external replication. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337.
