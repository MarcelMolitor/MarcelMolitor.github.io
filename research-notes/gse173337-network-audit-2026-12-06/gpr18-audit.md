# GPR18 stimulus and residual coexpression audit — 2026-12-06

New local analysis of GSE173337 using both original matrices and sample manifest. Unique protein-coding Gpr18 (ENSMUSG00000050350.8); 27/27 nonzero normalized values. KO minus WT mean differences:

| Stimulus | Corrected | Log2 |
|---|---:|---:|
| Control | .169025 | .535289 |
| LPS/IFNg | -.683047 | -.725736 |
| CpG | -.582131 | -.496830 |
| PolyIC | -2.498661 | -3.301695 |

CpG minus PolyIC genotype contrast 1.916530 and 2.804865; existing genome-wide BH q=.006708 and .027035. Individual stimulus means descriptive, not separately tested.

New within-genotype/stimulus cell centered Pearson correlations, pooled across eight cells, 27 samples; approximate two-sided t tests with 18 df, BH across 20 tests. 540 leave-one-out recalculations.

| Target | Corrected r | Log2 r | Corrected q | Log2 q |
|---|---:|---:|---:|---:|
| Tbk1 | .50582 | .58152 | .05721 | .05102 |
| Gpr65 | .51711 | .52686 | .05586 | .05586 |
| Irf7 | .47728 | .36517 | .06667 | .17443 |
| Stat1 | -.03239 | .26400 | .89217 | .34761 |
| Ifih1 | .45126 | .56018 | .07636 | .05102 |
| Stat2 | .49320 | .56659 | .06028 | .05102 |
| Gpr55 | .03941 | .24885 | .89217 | .36257 |
| Trex1 | .61735 | .46885 | .05102 | .06736 |
| Cnr2 | .53952 | .08354 | .05586 | .80691 |
| Il18bp | .09870 | .27132 | .79869 | .34761 |

No new correlation passes q<.05. Tbk1, Trex1, Gpr65, Stat2 and Ifih1 remain positively correlated across all leave-one-out calculations in both matrices. Panel and anchor selected exploratorily after prior screen; both matrices represent one experiment. Pooled correlations are not genotype interaction tests. No direct receptor regulation, protein expression, pathway activation or independent replication established. Biological independence and strain confounding remain limitations.

Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337
