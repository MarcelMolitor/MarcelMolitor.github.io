# MOLITOR-GPR55-CB2 — DATA-17-R1: Computational reproducibility check

Date: 2026-12-01. Exploratory secondary analysis, not a confirmed discovery.

## Data and execution

MacroMap human iPSC-derived macrophage RNA-seq, Panousis et al., Nature Communications (2025), https://doi.org/10.1038/s41467-025-61670-9. Original expression archive: https://doi.org/10.5281/zenodo.11563707. File: MacroMap_raw_expression.txt.gz. Locally calculated MD5: 3e585dfeb097368db7eaab9889f76f58; SHA-256: eb9dd32b6f25ae9912e47dcc5e1f5170a98af919a42d48a4bca3a680fc5353d9.

The existing DATA-17 Python analysis and its DATA-15 dependency were copied to a separate directory and rerun against the original matrix. The newly generated JSON was byte-for-byte identical to the previously stored JSON. This establishes computational reproducibility with the same input and method, not independent validation.

## Result

138 matched sample-name-derived cell-line keys; 18,965 background genes; 3,000 joint bootstrap resamples; 11 exploratory gene comparisons with CNR2. CPM offsets, fixed working dispersion alpha=0.1, median background-response adjustment, rank-based partial correlations of variance-standardized count contrasts. Seed 20261217. Complete cases across R848, sLPS, P3C, PIC and controls at 6 and 24 hours. Not a fitted negative-binomial regression.

| CNR2–PTGS2 comparison | Partial rank correlation |
|---|---:|
| R848 6h | -0.246018 |
| R848 24h | -0.091786 |
| sLPS 6h | 0.028884 |
| sLPS 24h | -0.296969 |

Difference of temporal changes (R848 minus sLPS): 0.4800852358. Exploratory 95% bootstrap percentile interval [0.1813351861, 0.7539019438]; approximate Bonferroni percentile interval across the 11 panel comparisons [0.0590675625, 0.8739264892]. This adjustment does not cover the broader sequence of exploratory analyses or adaptive candidate selection.

## Interpretation and limitations

A positive contrast does not mean positive co-expression in either stimulus. The result concerns RNA count contrasts, not CB2 receptor activity, COX-2 enzyme activity, direct binding or causality. Sample-name-derived identifiers have not been independently reconciled against official donor and batch metadata. These are macrophages, not primary microglia. The prior selection of genes and methods was exploratory. The original analysis scripts are now publicly archived ([DATA-17](macromap_data17.py), [DATA-15 dependency](macromap_data15.py)). Their Git blob hashes match the local originals: `a6c97261a7cce0ee97c0d4bb03ebc0d0189d8d62` and `8801fb3a86808c8d1b8020169364fdc88af73f0a`, respectively. The complete [result JSON](macromap_data17_results.json) is now publicly archived, including all 11 comparisons. The locally stored original and rerun outputs were byte-identical. All 11 archived contrast values were checked against their four constituent correlations. PTGS2 alone has an approximate panel-adjusted interval excluding zero; this does not correct for earlier exploratory selection. No independent external rerun has been established.

## Next steps

Reconcile official metadata, test sensitivity to normalization and working dispersion, benchmark against expression-matched gene pairs, perform an explicit novelty screen and freeze an independent validation protocol before examining a new dataset. Known time-dependent LPS regulation of COX-2 in human macrophages is not novel (https://pubmed.ncbi.nlm.nih.gov/10395693/). MacroMap stimulus definitions: https://www.macromapqtl.org.uk/eqtl/. No claim of priority or independent replication.

## Reproduction instructions

Place both Python scripts in the same directory. Obtain the original gzip count matrix from the Zenodo archive linked above; verify its checksum before execution. Use Python with NumPy 2.3.5 and SciPy 1.17.0 (versions observed in the local environment when preparing the code release). Run:

```bash
python macromap_data17.py /path/to/MacroMap_raw_expression.txt.gz
```

This writes `macromap_data17_results.json` beside the script (overwriting an existing result with that filename). The archived DATA-17 script executes the initialization portion of DATA-15, so both files are required. The exact original scripts are preserved rather than refactored. This instruction is not a new independent validation.
