# GPR18–NLRC5: specificity audit of the MHC-I interpretation

**MOLITOR Research · 6 December 2026**  
**Status:** secondary re-analysis of archived derived results; exploratory, not peer reviewed.

## Question

Does the strong GPR18–Nlrc5 co-expression signal in GSE173337 indicate a coordinated MHC-I antigen-presentation programme, or is the signal largely specific to Nlrc5?

## Existing analysis context

The GSE173337 analysis used 27 microglia samples across genotype/stimulus cells. Expression was centered within experimental cells before correlation. Two matrices (corrected and log-normalized) represent the same experiment and are not independent replications. The archived audit tested Nlrc5 and selected MHC-I pathway genes/modules. Reported q-values are those in the pre-existing restricted audit family, not genome-wide q-values.

## Results from the archived MHC audit

| Target | Corrected r | Corrected q | Log-normalized r | Log-normalized q |
|---|---:|---:|---:|---:|
| Nlrc5 | 0.807 | 0.000224 | 0.852 | 0.000049 |
| B2m | 0.486 | 0.260 | 0.223 | 0.533 |
| H2-K1 | 0.263 | 0.509 | 0.117 | 0.704 |
| H2-D1 | 0.287 | 0.509 | 0.169 | 0.620 |
| Tap1 | −0.283 | 0.509 | −0.409 | 0.382 |
| Tap2 | 0.151 | 0.622 | 0.028 | 0.908 |
| Tapbp | −0.150 | 0.622 | −0.092 | 0.757 |
| Psmb8 | −0.216 | 0.533 | −0.350 | 0.485 |
| Psmb9 | 0.197 | 0.553 | 0.252 | 0.509 |
| Psmb10 | 0.416 | 0.382 | 0.267 | 0.509 |
| Erap1 | 0.328 | 0.509 | 0.258 | 0.509 |
| MHC-I module | 0.379 | 0.430 | 0.212 | 0.533 |
| MHC-I module excluding Nlrc5 | 0.247 | 0.509 | 0.076 | 0.779 |

Leave-one-out ranges for Nlrc5 were 0.714–0.864 (corrected) and 0.792–0.891 (log-normalized). These ranges describe sensitivity to single-sample deletion, not confidence intervals.

## Interpretation

1. Nlrc5 is a strong, directionally stable co-expression candidate in this discovery dataset.
2. The broader MHC-I module does not pass its restricted BH threshold in either matrix.
3. When Nlrc5 is removed from the module, the association weakens further, especially in the log-normalized matrix (r=0.076; q=0.779).
4. The data therefore do **not** support the stronger claim that GPR18 tracks a coordinated MHC-I antigen-processing programme. The observed association may be driven predominantly by Nlrc5 itself or by a shared upstream transcriptional state.
5. The IFN/GPR65-adjusted analyses in the manuscript retain a positive Nlrc5 association (r=0.615/0.677), but residual confounding and the small discovery sample remain possible.

## Revised working hypothesis

**GPR18-associated microglial transcriptional state ↔ NLRC5**, with a possible but currently unsupported extension to coordinated MHC-I antigen presentation.

This is a co-expression hypothesis only. It does not show that GPR18 activates NLRC5, that NLRC5 is a direct receptor target, or that antigen presentation is functionally increased.

## Next tests

- Reanalyse the association in independent microglia datasets with a prespecified NLRC5 target and a prespecified MHC-I module excluding NLRC5.
- Use donor/animal-level pseudobulk where single-cell data are involved; do not treat cells as independent biological replicates.
- Model IFN response using a prespecified gene set that excludes NLRC5 and the outcome module; assess whether association remains after adjustment.
- Obtain official sample-level metadata for GSE249315 and reconcile the 69 parsed prefixes against the 67 donors reported in the study before calling human replication.
- If feasible, perturb GPR18 directly and measure NLRC5 RNA/protein plus surface MHC-I and antigen-presentation function. Correlation alone cannot establish receptor causality.

## Limitations

- Small GSE173337 sample size and possible genotype/strain confounding.
- Restricted, selected gene panel; q-values are local to the archived audit family.
- Two preprocessing matrices are not independent datasets.
- MHC-I module membership and weighting are analysis choices.
- No GPR18 perturbation or functional antigen-presentation assay.
- Human and external mouse results are provisional and context-dependent.

## Conclusion

The strongest current signal is GPR18–Nlrc5 co-expression, not a coordinated MHC-I programme. MOLITOR should retain NLRC5 as a candidate and avoid describing the finding as increased antigen presentation until independent transcriptomic and functional evidence supports that interpretation.

## Data provenance

Source: archived `MOLITOR_GPR18_MHC_audit.csv` in the MOLITOR GPR18 analysis package. Values reproduced from the supplied audit table; no new raw-count model was fitted in this update.


## Statistical follow-up: partial-correlation degrees of freedom

A separate code review identified an off-by-one error in the archived partial-correlation test degrees of freedom. The effect estimates are unchanged, but the p-values and q-values have been recalculated from the archived correlations using the conventional `n - rank(nuisance design) - 2` degrees of freedom. See the [correction note](gse173337-network-audit-2026-12-06/partial-correlation-df-correction.md) and [corrected analysis script](gse173337-network-audit-2026-12-06/molitor_gpr18_nlrc5_partial.py). The corrected script has been committed but still needs to be run against the original local matrices; the recalculated values are not yet a full raw-matrix reproduction.
