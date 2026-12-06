# Human GPR18–NLRC5 matched stimulus contrast with IFN proxy adjustment — 2026-12-06

Recomputed from user-supplied GSE249315 raw counts. 69 matched donor-prefix/region combinations, 42 donor prefixes, 138 samples, 69 per stimulus, no duplicate donor-region-stimulus cells. Log2(CPM+1). Within each stimulus demean all eight transcripts and region indicators by donor prefix, regress on demeaned region indicators, standardize six IFN proxy residuals by population SD and average (IRF7, ISG15, IFIT1, IFIT3, MX1, OAS1). Residualize GPR18 and NLRC5 against this condition-specific score and compute Pearson r. Joint donor-prefix bootstrap with refitting of region effects and IFN score at every draw, 5000 finite draws, seed 20261206.

| Contrast | Estimate | 95% percentile interval |
|---|---:|---|
| LPS | .698111 | [.479512,.859517] |
| IFNy | .281662 | [-.258862,.662949] |
| LPS minus IFNy | .416449 | [-.014092,1.033700] |

Prior unadjusted matched difference .443147, interval [.009655,.928037]. The adjusted interval includes zero. The positive point estimate persists but does not establish a robust stimulus difference. The condition-specific six-gene score is an exploratory proxy, not a functional interferon measurement. Donor prefixes remain unreconciled with reported donor count; post-selected contrast and no multiplicity correction or independent replication. No mediation, causal or CB2-specific inference. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315.
