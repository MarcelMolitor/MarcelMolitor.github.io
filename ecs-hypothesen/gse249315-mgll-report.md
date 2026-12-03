# Stimulus-dependent MGLL transcript response in primary human microglia
2026-12-03 · MOLITOR Research · descriptive secondary analysis.

[Plan](gse249315-mgll-plan.md), commit 6a267c6a4d5dad0f250cc9462b2b36eab619bc36 before MGLL inspection. [GSE249315](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315), primary human brain-derived microglia, 6h stimulation. Unique stable Ensembl MGLL ID ENSG00000074416. Use supplied count-row sum CPM, matched donor-region title keys, GEO treatment reconciliation and conservative prior QC exclusions ([details](gse249315-transfer-report.md)). Mean within-region log2(CPM+p) change per donor-title key, then median across keys. No individual records released.

| Contrast, p=0.5 | Region sets | Donor-title keys | Median log2 change | Positive | Negative |
|---|---:|---:|---:|---:|---:|
| LPS vs control | 106 | 52 | +0.1486 | 36 | 16 |
| IFNy vs control | 68 | 38 | -0.1487 | 10 | 28 |
| LPS, common matched sets | 62 | 38 | +0.1997 | 26 | 12 |
| IFNy, common matched sets | 62 | 38 | -0.1816 | 8 | 30 |

Directions and sign counts stable at pseudocounts 0.1, 0.5 and 1.0. These observations descriptively support the prior separate-stimulus iPSC screen ([GSE255658](gse255658-mgll-report.md)), despite differences in model and duration. They do not establish statistical significance, functional MGLL activity, net 2-AG, causal or universal effects, or interaction of combined stimuli. Title-derived donor identities are not fully reconciled with official corrected metadata. Common-set analysis does not constitute independent replication. No p-values or person-level records.

[Code](gse249315_mgll_response.py) · [Aggregate results](gse249315-mgll-results.json). Inputs and download links as in the previous transfer report; counts.gz and series.gz only. SHA256 matches previous QC analysis. Run `python3 gse249315_mgll_response.py /path/to/files` with NumPy and SciPy. Identical repeat output verified. Own report and derived aggregates CC BY 4.0; third-party material and code not relicensed.
