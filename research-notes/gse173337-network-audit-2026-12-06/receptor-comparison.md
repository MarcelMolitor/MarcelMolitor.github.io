# GPR18, GPR55 and GPR65 comparative transcript audit — 2026-12-06

Recomputed genotype-specific mean differences from the two original GSE173337 matrices using the local sample manifest, 27 samples. Unique protein-coding symbols. All six CpG-minus-PolyIC genotype contrasts matched the existing genome-wide table (numpy.isclose). Existing BH q-values reused; no new inferential tests.

| Gene | Nonzero normalized counts | Median normalized count | Corrected contrast | Log2 contrast | Corrected q | Log2 q |
|---|---:|---:|---:|---:|---:|---:|
| Gpr18 | 27 | 373.475591 | 1.916530 | 2.804865 | .006708 | .027035 |
| Gpr55 | 19 | 1.845843 | 1.435269 | 3.819443 | .111512 | .265859 |
| Gpr65 | 27 | 402.632323 | -.976171 | -1.329623 | .019267 | .115871 |

PolyIC KO-minus-WT differences (corrected, log2): Gpr18 (-2.498661,-3.301695); Gpr55 (-1.707030,-3.468381); Gpr65 (1.065393,1.294990). These individual group differences are descriptive, not separately tested. Gpr18 alone meets both existing q thresholds among these three selected receptors. This is not a formal between-receptor significance comparison. Low Gpr55 counts limit interpretation. Both matrices represent one experiment; no independent replication, causal regulation or receptor activity established.

Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337
