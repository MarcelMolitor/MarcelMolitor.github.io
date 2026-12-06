# GPR18 integrated stress response panel audit — 2026-12-06

New computation from GSE173337 original matrices, 27 samples and sample manifest. Manually selected 13 genes: Eif2ak1, Eif2ak2, Eif2ak3, Eif2ak4, Eif2s1, Atf4, Atf3, Ddit3, Ppp1r15a, Ppp1r15b, Asns, Trib3, Chac1. All matched unique protein-coding entries. Center within eight genotype/stimulus cells, standardize by population SD, calculate Pearson correlation with Gpr18. Output module is mean of standardized Atf3, Ddit3, Ppp1r15a, Asns, Trib3 and Chac1. Approximate two-sided t tests with 18 df, BH across 28 tests.

| Target | Corrected r | Log2 r | Corrected q | Log2 q |
|---|---:|---:|---:|---:|
| Trib3 | -.652580 | -.650323 | .026690 | .026690 |
| Eif2ak2 | .539695 | .614028 | .063372 | .037111 |
| Eif2s1 | -.569392 | -.304019 | .049173 | .458860 |
| Chac1 | -.334801 | -.590197 | .417337 | .043081 |
| Atf4 | -.063029 | -.100784 | .910061 | .855855 |
| Eif2ak4 | -.164332 | -.110829 | .720239 | .855751 |
| ISR output module | -.299100 | -.531645 | .458860 | .063372 |

Only Trib3 passes both restricted q thresholds. Neither module test passes. Exploratory manually selected panel after earlier Aars screening; correction does not cover the whole research program. Both matrices represent one experiment. No independent replication, causal regulation, functional ISR activation, protein phosphorylation or genotype interaction established. Approximate residual inference, small samples, uncertain biological independence and possible strain confounding remain limitations. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337
