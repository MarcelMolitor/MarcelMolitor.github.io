# GPR18–NLRC5 partial-correlation inference correction

**MOLITOR Research · 6 December 2026**  
**Status:** statistical correction based on archived effect estimates; full matrix rerun remains pending.

## Finding

A code review of the archived `molitor_gpr18_nlrc5_partial.py` found that the partial-correlation test used:

`df = n - 8 - rank(D) - 1`

For a partial correlation between two residualized variables, the conventional residual degrees of freedom are:

`df = n - rank(full nuisance design) - 2`

The nuisance design contains the genotype × stimulus cell fixed effects and the additional adjustment covariates. With 27 samples and eight experimental cells, the corrected degrees of freedom are 17 for the group-only model, 16 for one additional covariate and 15 for two additional covariates.

The previous implementation therefore used one too many degrees of freedom in each test. The correlation coefficients themselves are unchanged by this correction; p-values and BH-adjusted q-values must be recalculated.

## Recalculated inference from archived r values

The following values were recalculated from the archived correlation coefficients and the corrected degrees of freedom. BH correction was applied jointly across the eight matrix × adjustment tests.

| Matrix | Adjustment | r | Corrected df | Corrected p | BH q (8 tests) |
|---|---|---:|---:|---:|---:|
| corrected | group only | 0.806854 | 17 | 0.0000299 | 0.0001197 |
| corrected | IFN proxy | 0.701173 | 16 | 0.0011865 | 0.0015820 |
| corrected | GPR65 | 0.744767 | 16 | 0.0003915 | 0.0006264 |
| corrected | IFN + GPR65 | 0.614554 | 15 | 0.0086647 | 0.0086647 |
| log-normalized | group only | 0.851831 | 17 | 0.00000370 | 0.0000296 |
| log-normalized | IFN proxy | 0.770694 | 16 | 0.0001817 | 0.0003634 |
| log-normalized | GPR65 | 0.788028 | 16 | 0.0001028 | 0.0002742 |
| log-normalized | IFN + GPR65 | 0.677456 | 15 | 0.0028093 | 0.0032107 |

## Interpretation

- The estimated positive GPR18–NLRC5 associations are unchanged.
- Under this corrected parametric test, all eight local tests remain below q=0.01.
- The result is still an exploratory co-expression result from one 27-sample discovery experiment. The corrected and log-normalized matrices are two representations of the same samples, not independent replications.
- The q-values control the eight tests in this local analysis family only. They do not correct for all analyses conducted across the wider research programme.
- Leave-one-out ranges in the original archived table are effect-size sensitivity ranges, not confidence intervals. They have not yet been recomputed from the raw matrices using the corrected code.

## Code correction

A corrected reproducible script has been added:

`molitor_gpr18_nlrc5_partial.py`

It constructs the complete nuisance design, computes its numerical rank, uses `df = n - rank(design) - 2`, and writes a new output file rather than overwriting the archived original:

`MOLITOR_GPR18_NLRC5_partial_corrected.csv`

The script has been committed but has **not yet been executed against the local matrices in this session**. The values above are a transparent recalculation from the archived r values and design ranks, not a claim that the full script has been rerun.

## Next validation

1. Run the corrected script in the original data environment.
2. Compare the newly calculated r values and leave-one-out ranges with the archived values.
3. Independently verify the 8-cell design rank and gene membership of the 77-gene IFN proxy.
4. Update the manuscript and all downstream summaries only after the matrix-level rerun matches.
5. Seek independent review before manuscript submission or Zenodo release.
