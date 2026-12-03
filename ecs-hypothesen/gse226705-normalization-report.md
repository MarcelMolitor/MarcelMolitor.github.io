# Cross-study normalization sensitivity: GSE226705 extension
2026-12-03 · MOLITOR Research · post hoc descriptive analysis.

Reprocess the nine samples in the prespecified iMG vs eight-week xMG contrast in [GSE226705](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE226705), applying the same four descriptive scaling conventions used in the [previous two-study union of results](microglia-transplant-robustness-report.md). No pooling. Row counts are author-reported, not asserted to be unique reads; library sums refer to supplied annotation rows. The median-ratio factors use 12,990 rows positive in all nine samples, with geometric centering; this is not a fitted DESeq2 model.

| Scaling | GPR55 median iMG → xMG | CNR2 median iMG → xMG |
|---|---|---|
| Raw | 0.500 → 1.000 | 122.500 → 0 |
| Library sum | 0.549 → 1.014 | 136.003 → 0 |
| Median ratio | 0.563 → 0.966 | 138.606 → 0 |
| Positive upper quartile | 0.555 → 1.110 | 131.982 → 0 |

Across the three bulk accessions GSE139192, GSE133432 and GSE226705 the selected sample-group medians show higher GPR55 and lower CNR2 after transplantation under all four scaling conventions. In GSE226705 only 11/18 cross-condition GPR55 pairs are positive under every method. The low counts and limited separation remain central limitations. CNR2 zeros cannot establish absence of receptor. The single-cell GSE139193 contrast does not reproduce the CNR2 direction; the opposing pattern is not universal. Methods and datasets are not independent tests; no pooled estimates, inference, causal or functional claims, or confirmed discovery.

[Code](gse226705_normalization.py) · [Results](gse226705-normalization-results.json) · [Primary validation](gse226705-validation-report.md) · [Earlier normalization results](microglia-normalization-results.json). Run `python3 gse226705_normalization.py raw.gz` using the source raw count table documented in the primary validation. Input SHA256 matches primary analysis; repeat execution produced identical output. NumPy version recorded.

Original report and derived aggregates CC BY 4.0; no relicensing of third-party materials or code.
