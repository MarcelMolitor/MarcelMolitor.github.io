# Validation round 02 — statistical provenance gate

2026-12-08. Source revision c07708c8ff4344af55754735af78490f1d997d1e.

## Open discrepancy
[gpr18-global-network-prioritization.md](gpr18-global-network-prioritization.md) describes separate BH families of 15,936 per representation. [gpr18-genomewide-coexpression.md](gse173337-network-audit-2026-12-06/gpr18-genomewide-coexpression.md) describes one family of 31,872 tests. Neither wording can be chosen solely from the reported rounded q-values. The inspected molitor_genomewide.py computes a different genotype-by-stimulus contrast with separate BH correction and cannot settle the coexpression provenance. The exact global coexpression CSV is not present in the inspected repository tree. Do not cite the disputed q-values as verified. Retrieve exact original table and generating script, verify p-values and recalculate both families, preserving missing-value rules and matching exact rows. Compare archived q-values with both candidate outputs; if neither matches, report failure. No reproduction claimed.

## Documentation status
All 23 hypotheses have now received a follow-up note or prior audit; this is documentation coverage, not scientific validation. The two recovered notes are reconstructed plans, not recovered original reports. Next priority: acquire original GPR18 coexpression table, then verify independent datasets and biological-unit designs. No new Zenodo deposit or ORCID update.

## Resolution of FDR discrepancy — 2026-12-08

The original CSV and generating script were recovered from the research file library. All 31,872 archived q-values were reproduced from stored correlations with joint BH correction within absolute tolerance 1e-10. See [reproduction report](gpr18-fdr-reproduction-2026-12-08.md). This is a statistical reproduction from stored correlations, not a source-matrix reanalysis. Independent biological validation remains outstanding.

## Expression-level reproduction — 2026-12-08

Original script executed with both recovered expression matrices and sample manifest. All 15,936 rows and six numeric columns reproduced exactly after parsing. See [reproduction report](gpr18-expression-reproduction-2026-12-08.md). No independent biological validation.

## External count-matrix reproduction — 2026-12-08

Recomputed baseline and QC models in GSE90046 and GSE249315 from stored count files. Human NLRC5 association attenuates after QC adjustment; mouse association strengthens. See [gpr18-external-reproduction-2026-12-08](gpr18-external-reproduction-2026-12-08.md). Donor identity and independent confirmatory validation remain open.

## Human PCA sensitivity rerun — 2026-12-08

See [gpr18-human-pca-reproduction-2026-12-08](gpr18-human-pca-reproduction-2026-12-08.md). Baseline/QC correlations reproduced; PCA estimates differ slightly, qualitative conclusion unchanged. No robust human confirmation; exact PCA reproducibility and donor mapping remain open.

## Matched stimulus QC rerun — 2026-12-08

See [gpr18-matched-stimulus-qc-2026-12-08](gpr18-matched-stimulus-qc-2026-12-08.md). LPS minus IFNy residual-correlation difference attenuates from 0.4431 to 0.1321 after QC. Descriptive only, uncertainty not yet estimated.
