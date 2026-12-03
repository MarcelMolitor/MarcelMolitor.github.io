# MOLITOR-GPR55-CB2-01 — GSE249315: frozen exploratory transfer contrast

Date: 2026-12-03. Recorded before computing the R848 versus LPS correlation contrast. Not independent confirmatory preregistration: the candidate was selected in prior exploratory MacroMap analysis; GSE249315 LPS marginal summaries have already been inspected.

## Question
Does the association of donor-level CNR2 and PTGS2 transcriptional responses differ between R848 and LPS stimulation in human microglia at the reported 6-hour time point? MacroMap iPSC-macrophage DATA-17 showed a more negative 6-hour CNR2–PTGS2 partial rank correlation for R848 than LPS. The present analysis transfers a narrower qualitative prediction to another cell model and a different estimator; it is not a direct replication of the time-by-stimulus contrast.

## Rule
Use GSE249315 original raw estimated counts and versioned GENCODE v30 gene IDs. Align matrix titles with series metadata (IFNgamma/IFNy spelling only); exclude treatment discordance and unknown region. Restrict to donor-region title keys having all three conditions (control, LPS, R848). Preliminary feasibility, without inspecting R848 expression: 33 complete region sets, 26 donor-title keys. Stop if fewer than 20 donor keys. These are provisional donor identifiers; official donor/region metadata still needs independent reconciliation.

For each gene and region calculate log2(CPM + 0.5) stimulus minus matched unstimulated value; average within each donor-title key across the common region sets. Compute Spearman correlation across donor keys for CNR2 versus PTGS2 separately for R848 and LPS. Primary contrast = rho(R848) - rho(LPS), expected negative based on prior 6h MacroMap exploratory result. Resample complete donor vectors jointly (5,000 bootstrap replicates, fixed seed 20261203), report percentile 95% interval and number of finite replicates. This is descriptive uncertainty, not a definitive significance test. Check pseudocount 0.1 and 1.0, plus leave-one-donor-out range; no alternative outcome selection after seeing results. No individual donor expression values will be published.

## Interpretation
Different correlation estimators, cell preparations, sample composition and stimulus context limit comparison. LPS/R848 responses are not direct CB2 receptor stimulation. Transcript correlation is not a functional receptor interaction, protein activity, COX-2 activity or PGE2 release. A nonnegative or imprecise contrast does not support the predicted transfer; no retrospective rescue by changing the endpoint. A negative result with uncertainty excluding zero would still need independent replication and novelty review.

Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315
