# Statistical design note: interpretation of the GSE173337 unbalanced LPS/IFN-γ subset

**MOLITOR Research · 6 December 2026 · methodological clarification**

## Verified source design

The original GSE173337 study reports WT unstimulated N=6, CB2−/− unstimulated N=3, WT LPS/IFN-γ N=3 and CB2−/− LPS/IFN-γ N=3. GEO lists the six WT unstimulated libraries explicitly, including samples 2186–2188, and describes WT as C57BL/6J and CB2−/− as B6.Cg-Cnr2tm1Zim. The 15-sample subset is therefore the source-reported design, not a missing-data accident that should automatically be balanced by discarding observations.

## Clarification of the previous balanced sensitivity

The previous sensitivity analysis removed WT unstimulated samples 2186–2188 solely to create n=3 in each cell of the 2×2 design. This is a useful diagnostic showing that the large ISG15 interaction estimate does not depend solely on those three extra WT controls, but it is not the preferred primary analysis. It discards valid source-reported observations, reduces precision and changes the estimand's sample composition. It should not be described as a superior balanced design or as an independent replication.

The primary descriptive/inferential model should retain all 15 source-reported samples. Because the cell sizes are unequal, report group sizes and confidence intervals, inspect residuals and variance assumptions, and add heteroskedasticity-robust (HC3) standard errors or an appropriate permutation/sensitivity approach if raw data and design permit. A raw-count negative-binomial model (DESeq2/edgeR) is preferable for formal differential-expression inference, but strain/genotype confounding remains regardless of model.

## Updated interpretation

In the all-sample OLS analysis, Isg15 has an interaction estimate −2.664 log2 units (95% CI −3.328 to −2.000; P=2.53×10⁻⁶; BH q=3.40×10⁻⁵ across the 20-gene panel). Nlrc5 does not show a significant interaction (estimate −0.649; 95% CI −1.728 to +0.429; P=0.212; BH q=0.223). The downsampled n=3/group result may be retained as a secondary robustness diagnostic only.

The genotype comparison is still confounded with strain background (C57BL/6J versus B6.Cg-Cnr2tm1Zim), and the combined LPS/IFN-γ treatment cannot isolate LPS from IFN-γ effects. Thus this analysis identifies an exploratory genotype-labelled difference in the combined stimulus response; it does not establish a causal CB2 effect.

## Sources

- GSE173337 series design and sample list: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337
- Original paper, Figure 1 sample sizes and results: https://onlinelibrary.wiley.com/doi/full/10.1002/glia.24089
- WT unstimulated samples GSM5266059–GSM5266061: GEO series record.
