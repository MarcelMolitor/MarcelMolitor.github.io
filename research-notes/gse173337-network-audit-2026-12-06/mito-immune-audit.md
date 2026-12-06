# Mitochondrial–immune residual coexpression audit — 2026-12-06

GSE173337, 27 samples, eight genotype/stimulus cells. Unique protein-coding symbols selected from normalized count annotation. Pearson correlations before and after within-cell centering for Pink1 and Bak1 against Trex1, Tbk1, Irf7 and Il18bp. Two representations of one experiment; nominal t tests with 18 degrees of freedom, BH across 16 tests; 432 leave-one-sample-out recalculations.

| Pair | Corrected r | Log2 r | Corrected q | Log2 q |
|---|---:|---:|---:|---:|
| Pink1–Trex1 | .4154 | .2131 | .3836 | .7340 |
| Pink1–Tbk1 | -.1648 | -.3755 | .7798 | .4110 |
| Pink1–Irf7 | .4109 | -.0141 | .3836 | .9529 |
| Pink1–Il18bp | .2316 | -.1747 | .7340 | .7798 |
| Bak1–Trex1 | .0670 | .0310 | .9529 | .9529 |
| Bak1–Tbk1 | .4596 | .1398 | .3836 | .8097 |
| Bak1–Irf7 | .2176 | .0338 | .7340 | .9529 |
| Bak1–Il18bp | .0767 | -.2913 | .9529 | .6805 |

No comparison passes q<0.05. Bak1–Il18bp raw correlations .9540 and .9233 attenuate or reverse after group centering. Pink1–Trex1 remains positive and Pink1–Tbk1 negative in all single-sample exclusions across both matrices, but neither passes FDR. Exploratory selected pairs, approximate inference, small groups, no independent replication. Pooled within-cell correlations are not tests of genotype-dependent association, mitochondrial DNA release or causal regulation.

Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337

Deutsch: Kein Test besteht die Mehrfachtestkorrektur. Die starke unbereinigte BAK1–IL18BP-Korrelation ist nach Gruppenkorrektur nicht robust.