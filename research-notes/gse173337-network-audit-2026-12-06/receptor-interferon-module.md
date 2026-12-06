# GPR18, GPR65 and GPR55 association with a type-I interferon expression module

2026-12-06. Exploratory secondary analysis of GSE173337. Reused the previously archived local GO:0034340 membership table (78 matched genes; source membership not freshly verified). Center each gene and each receptor within eight genotype/stimulus cells, scale each centered module gene by its across-sample population standard deviation, and average the standardized residuals to construct a module score. Pearson correlation with each centered receptor across 27 samples. Nominal two-sided t tests with 18 degrees of freedom; BH across six tests. Recalculate centering and scaling for each sample exclusion (162 receptor correlations across the two matrices).

| Matrix | Receptor | r | p | BH q | Leave-one-out min | max |
|---|---|---:|---:|---:|---:|---:|
| corrected | Gpr18 | .643776 | .002192 | .006575 | .574950 | .686268 |
| lognorm | Gpr18 | .657446 | .001632 | .006575 | .540849 | .736400 |
| corrected | Gpr65 | .225564 | .338970 | .508455 | .142607 | .365653 |
| lognorm | Gpr65 | .255558 | .276821 | .508455 | -.033598 | .444295 |
| corrected | Gpr55 | -.097457 | .682722 | .819266 | -.156681 | .107579 |
| lognorm | Gpr55 | .027130 | .909605 | .909605 | -.175322 | .181865 |

Gpr18 meets the exploratory BH threshold in both representations and remains positive under every single-sample exclusion. This is pooled residual coexpression, not a genotype interaction test, direct regulation, or formal comparison of receptor correlations. The anchor and gene-set choice follow prior screening of the same experiment. The two matrices are not independent; approximate tests assume independent homoscedastic residual coordinates. The six-test BH family does not account for the broader research program. No independent biological validation or functional interferon measurement. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337.

Deutsch: GPR18 zeigt positive gruppenbereinigte Koexpression mit einem Typ-I-Interferon-Expressionsmodul. Die Genotypabhängigkeit und direkte Regulation sind nicht nachgewiesen.
