# MOL-ECS-001 — AM1241 multiplicity audit / Mehrfachtestkorrektur

2026-12-08. Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC12484903/ (Figure 1, AM630 reversal contrasts). Exploratory secondary calculation; not a new experiment.

Input p-values (BV2 6h, BV2 24h, HMC3 6h, HMC3 24h): iNOS RNA: <0.0001, 0.0092, 0.0025, <0.0001; SOCS3 RNA: <0.0001, 0.0041, <0.0001, <0.0001; iNOS protein: 0.0348, 0.0155, 0.0384, 0.0391; SOCS3 protein: 0.0022, 0.0156, 0.0447, 0.0031.

Conservatively substitute 0.0001 for censored values. Within this selected family of 16 contrasts, 8 pass Bonferroni and 9 pass Holm at alpha 0.05. Holm stops at rank 10 (p=0.0092 > 0.05/7). This is not a correction across the entire publication; reported p-values may already reflect post-hoc adjustment.

Reproduction (Python): `from statsmodels.stats.multitest import multipletests; p=[.0001,.0092,.0025,.0001,.0001,.0041,.0001,.0001,.0348,.0155,.0384,.0391,.0022,.0156,.0447,.0031]; print(multipletests(p,method='holm')[0].sum())`

Interpretation / Einordnung: evidence for antagonist-sensitive AM1241 effects under the specific LPS/morphine model, not proof of treatment-by-time interaction. Different p-values cannot establish different effect sizes. Replicate-level data or appropriate group means, variance and covariance remain necessary. No independent replication or duration effect established. Status: partially supported / teilweise gestützt.
