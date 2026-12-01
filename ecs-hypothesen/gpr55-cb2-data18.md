# DATA-18 — CNR2–PTGS2 sensitivity analysis

2026-12-01. Exploratory same-dataset follow-up to DATA-17-R1, not independent replication.

The local MacroMap raw count matrix was analyzed with a variant of macromap_data15.py: add PTGS2 (ENSG00000073756) to ids, change target count assertion to 5, replace the analyzed pair CNR2/PTGES with CNR2/PTGS2, and use macromap_data18_results.json as output. This retains the DATA-15 seed 20261215 and its background selection (18,971 genes), rather than DATA-17's larger excluded target panel and seed. 138 sample-name-derived matched keys, 3,000 joint bootstrap resamples per specification. Official donor and batch metadata remain unverified.

| Normalization | Working dispersion | Background adjustment | Contrast | Nominal 95% percentile interval |
|---|---:|---|---:|---|
| CPM | 0 | No | 0.457569 | [0.167326, 0.720108] |
| CPM | 0 | Yes | 0.472619 | [0.168424, 0.755009] |
| CPM | 0.1 | No | 0.495159 | [0.214926, 0.763078] |
| CPM | 0.1 | Yes | 0.479986 | [0.186760, 0.755490] |
| CPM | 1 | No | 0.484816 | [0.207096, 0.751678] |
| CPM | 1 | Yes | 0.464545 | [0.178718, 0.749773] |
| MR | 0 | No | 0.517218 | [0.225356, 0.774888] |
| MR | 0 | Yes | 0.590434 | [0.300647, 0.842756] |
| MR | 0.1 | No | 0.516036 | [0.234768, 0.779353] |
| MR | 0.1 | Yes | 0.549849 | [0.261876, 0.812284] |
| MR | 1 | No | 0.498483 | [0.219074, 0.766411] |
| MR | 1 | Yes | 0.514527 | [0.225989, 0.786222] |

All 12 point estimates and nominal intervals are positive. All 3000 bootstrap contrasts per specification were finite. These are correlated sensitivity analyses of a previously selected pair, not 12 independent experiments. Intervals do not account for exploratory selection or multiplicity. Working dispersion values are not fitted NB regressions. The positive contrast means a difference in temporal changes of rank associations, not positive coexpression, receptor activity, direct binding or causation. The data are iPSC-derived macrophages, not primary microglia.

Next: reconcile official metadata and test a frozen protocol in independent data. Source: MacroMap archive https://doi.org/10.5281/zenodo.11563707. Previous report: [DATA-17-R1](gpr55-cb2-data17-r1.md).
