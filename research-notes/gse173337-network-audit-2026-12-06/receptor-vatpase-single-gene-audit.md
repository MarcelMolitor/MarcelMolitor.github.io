# Comparative receptor V-ATPase single-gene audit — 2026-12-06

Recomputed from original GSE173337 batch-corrected and normalized count matrices (log2(count+1)) and existing sample manifest, 27 samples. Retained the preceding acidification panel: Atp6v1a, Atp6v1b2, Atp6v1c1, Atp6v1d, Atp6v1e1, Atp6v1f, Atp6v1g1, Atp6v1h, Atp6v0a1, Atp6v0c, Atp6v0d1. Atp6v0e1 unmatched by unique protein-coding symbol filter. Center expression within genotype/stimulus cells, scale by population SD, Pearson correlations of Gpr18, Gpr55 and Cnr2 with each of 11 targets. Approximate two-sided t tests, 18 df, BH across all 66 tests.

| Pair | Corrected r | Log2 r | Corrected q | Log2 q |
|---|---:|---:|---:|---:|
| Gpr55–Atp6v0c | -.517985 | -.593795 | .345969 | .345969 |
| Gpr55–Atp6v1c1 | .422384 | .463754 | .345969 | .345969 |
| Gpr18–Atp6v1d | -.415941 | -.352294 | .345969 | .468094 |
| Cnr2–Atp6v1c1 | -.353134 | -.353547 | .468094 | .468094 |

0/66 tests pass BH q<.05; opposite signs are descriptive and not evidence of between-receptor differences or functional regulation. Panel chosen previously, exploratory follow-up, one biological experiment in two representations; approximate residual inference and uncertain sample independence. No functional lysosomal measurements or independent replication. GSE319753 not analyzed. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337.
