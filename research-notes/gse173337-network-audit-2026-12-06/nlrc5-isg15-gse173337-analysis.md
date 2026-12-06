# GSE173337 NLRC5–ISG15 and lysosomal module analysis

**MOLITOR Research · 6 December 2026 · exploratory re-analysis of supplied normalized matrix**

## Question

Does the NLRC5–ISG15 axis described by Xu et al. (2025) appear in the CB2-deficient primary microglia dataset GSE173337, and does it vary under LPS/IFN-γ stimulation?

## Data and method

Input: GEO-supplied `GSE173337_norm_count.txt.gz` and sample manifest. Values were transformed as log2(normalized count + 1). The analysis used ordinary least-squares models for the 2×2 subset (unstimulated vs LPS/IFN-γ; WT vs CB2−/−), with genotype, stimulus and their interaction. Interaction estimates are the difference in stimulus response between the knockout-labelled and WT-labelled groups. P values were BH-adjusted across a predeclared 20-gene panel.

A sensitivity model removed three additional WT unstimulated samples (IDs 2186–2188), leaving 3 samples in each of the four groups (n=12). This is a balanced sample-count sensitivity, not a strain-matched design. Genotype remains confounded with strain background (C57BL/6J vs B6.Cg-Cnr2tm1Zim). The normalized-count OLS analysis is exploratory and is not a replacement for raw-count DESeq2/edgeR analysis.

## Main finding: ISG15, not NLRC5, shows the robust interaction

| Gene | Interaction log2 units | 95% CI | P | BH q |
|---|---:|---:|---:|---:|
| Isg15 | −2.664 | −3.328 to −2.000 | 2.53×10⁻⁶ | 3.40×10⁻⁵ |
| Nlrc5 | −0.649 | −1.728 to +0.429 | 0.212 | 0.223 |
| Gpr18 | −1.261 | −2.704 to +0.182 | 0.0807 | 0.0950 |
| Ctsd | +0.632 | +0.090 to +1.173 | 0.0262 | 0.0403 |
| Ctsc | −0.510 | −0.909 to −0.111 | 0.0169 | 0.0282 |
| Cd63 | −1.178 | −1.712 to −0.644 | 0.000506 | 0.00169 |
| Npc2 | −0.593 | −0.848 to −0.339 | 0.000329 | 0.00132 |
| Ciita | −1.947 | −3.767 to −0.127 | 0.0382 | 0.0510 |
| Gbp2 | −3.413 | −4.360 to −2.465 | 7.12×10⁻⁶ | 4.75×10⁻⁵ |
| Gbp3 | −2.864 | −4.697 to −1.031 | 0.00553 | 0.0101 |
| Gbp5 | −3.450 | −5.505 to −1.395 | 0.00353 | 0.00707 |

The negative Isg15 interaction means that the LPS/IFN-γ-associated increase was smaller in the knockout-labelled group than in WT. This is not equivalent to lower absolute ISG15 expression in stimulated knockout samples: on the log2 scale, the balanced subset has mean Isg15 7.966 in WT unstimulated versus 10.793 in knockout unstimulated, and 13.229 in WT LPS/IFN-γ versus 13.412 in knockout LPS/IFN-γ. The interaction reflects the higher knockout baseline and smaller additional induction, with stimulated values converging.

By contrast, Nlrc5 does not show a statistically supported genotype-by-stimulus interaction in the main model (q=0.223). In the balanced n=3/group sensitivity, its interaction remains non-significant (estimate −0.294; 95% CI −1.069 to +0.481; P=0.407; BH q=0.407). The Isg15 interaction is robust in that sensitivity (estimate −2.644; 95% CI −3.153 to −2.136; P=2.16×10⁻⁶; BH q=4.31×10⁻⁵).

## Other module signals

The genotype-by-stimulus interaction is also observed for selected lysosomal-associated transcripts: Cd63 and Npc2 remain significant after BH correction in the main model and balanced sensitivity. Ctsd and Ctsc show interactions, but their direction is not uniform across genes. Lamp1 does not show a significant interaction. Therefore, the data do not support describing a single uniform lysosomal module response.

The IFN-associated genes Gbp2, Gbp3 and Gbp5 show strong interactions. This supports broad stimulus-response differences, but the pattern does not establish that NLRC5 mediates the ISG15 or lysosomal effects.

## NLRC5–ISG15 co-expression

Across all 27 samples, NLRC5 and ISG15 are positively correlated (Pearson r=0.830; P=8.33×10⁻⁸), but this pooled correlation is dominated by stimulus/genotype group structure and should not be interpreted as a direct within-state relationship. Within the six LPS/IFN-γ samples, the correlation is negative (Pearson r=−0.809; P=0.051), and within the nine unstimulated samples it is weakly negative (r=−0.215; P=0.579). These tiny within-condition subsets are underpowered; they provide no stable evidence for a positive NLRC5–ISG15 co-expression relationship in GSE173337.

## Interpretation for the NLRC5–ISG15 mechanism

Xu et al. (2025) demonstrated NLRC5–ISG15 protein interaction and ISG15-dependent lysosomal/autophagic effects in ischemia/OGD-R microglia. GSE173337 does not reproduce that mechanism at the transcript-interaction level: Isg15 has a robust genotype-by-LPS/IFN-γ interaction, while Nlrc5 does not, and the two transcripts do not show stable positive within-condition co-expression.

This does not refute the published protein mechanism. Transcript abundance, protein stability and autophagic degradation are different biological levels. It does mean that GSE173337 alone cannot be used to claim that CB2 loss changes the NLRC5→ISG15 axis. A direct test needs NLRC5/ISG15 protein abundance and half-life, plus lysosomal pH, mature CTSB/CTSD and autophagic-flux assays.

## Limitations

1. Genotype and strain background are confounded in GSE173337; effects cannot be uniquely attributed to CB2 deletion.
2. The OLS models use normalized counts transformed to log2(count+1), not raw integer counts; p-values are exploratory.
3. Group sizes are small. The balanced sensitivity uses n=3 per group.
4. The additional WT unstimulated samples 2186–2188 are omitted in the balanced sensitivity; their provenance should be checked against GEO sample records before a definitive batch interpretation.
5. The interaction is specific to the combined LPS/IFN-γ condition; this design cannot separate the individual contributions of LPS and IFN-γ.

## Reproducibility files

- `molitor_gse173337_nlrc5_isg15_module.py`: analysis script.
- `MOLITOR_GSE173337_NLRC5_ISG15_interactions.csv`: estimates, confidence intervals, P and BH q values for the 20-gene panel, including balanced sensitivity.

## Sources

- GSE173337 GEO series: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337
- Xu et al. 2025, NLRC5–ISG15 mechanism: https://doi.org/10.1186/s12974-025-03585-2
