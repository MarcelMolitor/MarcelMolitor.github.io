# MOL-GPR18-002 — exploratory prioritization of the GPR18-associated microglial network

**MOLITOR Research · 6 December 2026**  
**Status:** secondary analysis of an archived 15,936-target discovery table; exploratory prioritization, not independent validation.

## Question

Beyond NLRC5, which biological themes appear among genes positively associated with Gpr18 after centering expression within the eight genotype/stimulus cells in GSE173337?

## Data and statistical context

The archived table `MOLITOR_GPR18_global.csv` contains 15,936 annotated targets with correlations from two representations of the same 27-sample experiment: batch-corrected and log2-normalized expression. Expression was centered within genotype/stimulus cells before Pearson correlation. BH-adjusted values were calculated jointly over 31,872 tests (15,936 targets × two representations), as confirmed by the recovered generating script and numerical audit on 2026-12-08. See [FDR reproduction audit](gpr18-fdr-reproduction-2026-12-08.md). The two matrices are not independent replications.

The table is a ranking of co-expression, not differential expression, pathway activation or receptor signaling. A positive correlation does not establish that GPR18 regulates a target.

## Selected candidates from the archived global table

| Gene | Rank | Corrected r | Log-normalized r | q corrected | q lognorm |
|---|---:|---:|---:|---:|---:|
| Nlrc5 | 1 | 0.807 | 0.852 | 0.0499 | 0.0200 |
| Ifi213 | 2 | 0.810 | 0.768 | 0.0499 | 0.0910 |
| Ifitm1 | 10 | 0.760 | 0.705 | 0.0918 | 0.1146 |
| Rnf213 | 14 | 0.741 | 0.716 | 0.0963 | 0.1038 |
| Nod2 | 21 | 0.785 | 0.622 | 0.0687 | 0.1828 |
| Ptger4 | 24 | 0.794 | 0.602 | 0.0586 | 0.2034 |
| Mcoln2 | 33 | 0.690 | 0.685 | 0.1332 | 0.1348 |
| Epsti1 | 46 | 0.802 | 0.543 | 0.0537 | 0.2587 |
| Vmp1 | 51 | 0.665 | 0.671 | 0.1484 | 0.1471 |
| Tlr1 | 70 | 0.666 | 0.632 | 0.1484 | 0.1705 |
| Pparg | 126 | 0.602 | 0.614 | 0.2039 | 0.1920 |
| Il1b | 149 | 0.714 | 0.482 | 0.1038 | 0.3265 |
| Clcn7 | 186 | 0.567 | 0.602 | 0.2315 | 0.2039 |

These are selected examples from a post hoc biological panel, not a new multiple-testing family. Their q-values are inherited from the genome-wide table.

## Negative/weak lysosomal and ECS pattern

Several canonical lysosomal genes are not prominent positive candidates in this screen:

| Gene | Rank | Corrected r | Log-normalized r | q corrected | q lognorm |
|---|---:|---:|---:|---:|---:|
| Lamp1 | 4,996 | 0.295 | −0.024 | 0.616 | 0.980 |
| Ctsb | 5,683 | 0.235 | −0.031 | 0.709 | 0.972 |
| Ctsd | 6,504 | 0.264 | −0.138 | 0.663 | 0.850 |
| Lamp2 | 8,063 | 0.179 | −0.198 | 0.793 | 0.764 |
| Cnr2 | 2,051 | 0.540 | 0.084 | 0.261 | 0.918 |

Mcoln2 (rank 33) and Clcn7 (rank 186) merit follow-up, but they are not significant in both representations and do not establish a coherent lysosomal programme. The contrast between these two candidates and the weak canonical lysosomal markers argues against describing the current GPR18 screen as a lysosomal signature.

## Interpretation

The exploratory ranking suggests an immune/interferon-associated co-expression neighbourhood around GPR18: NLRC5, Ifi213, Ifitm1, Rnf213, Nod2, Ptger4, Epsti1 and Tlr1 are among the higher-ranked candidates. This could reflect a shared microglial activation state, stimulus-dependent cell state, or residual structure not removed by within-cell centering.

The data do **not** show:
- direct GPR18 control of NLRC5 or any listed gene;
- a coordinated, statistically established MHC-I or lysosomal programme;
- increased antigen presentation or lysosomal function;
- CB2-dependent regulation.

The archived manuscript reports that only NLRC5 and Aars met q<0.05 in both preprocessing representations across the 15,936-target discovery family. Ifi213 is significant in the corrected matrix but not in log-normalized expression.

## Revised working hypothesis

**MOL-GPR18-002:** GPR18-associated microglial transcriptional variation may be embedded in a broader interferon/innate-immune state, with NLRC5 as the strongest candidate; a coordinated lysosomal programme is not supported by the current discovery ranking.

## Next analysis

1. Re-run the genome-wide screen from source matrices in a clean environment and audit all 15,936 targets.
2. Use a prespecified IFN module excluding NLRC5, GPR65 and the target being tested; compare partial correlations with and without cell-state covariates.
3. Test a small, prespecified innate-immune panel in GSE90046 and GSE249315, clearly separating planned primary models from QC sensitivity models.
4. For the lysosomal question, test a prespecified gene set as a set-level statistic, not by selecting the best individual genes; use external datasets and independent sample-level metadata.
5. Keep GPR18 perturbation and functional antigen-presentation/lysosome assays as future causal tests.

## Data provenance

Source: archived `MOLITOR_GPR18_global.csv` in the user's MOLITOR GPR18 analysis files. The CSV was programmatically inspected for this report. No raw-data re-fit, new enrichment test, or independent replication was performed in this update.
