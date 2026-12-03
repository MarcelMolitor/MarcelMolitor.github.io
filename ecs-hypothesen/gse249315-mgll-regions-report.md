# Regional sensitivity of the matched MGLL stimulus contrast
2026-12-03 · MOLITOR Research · exploratory post hoc analysis of GSE249315.

Source [GEO](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315), [Snijders et al. 2025](https://doi.org/10.1016/j.bbi.2025.106095). The original publication already establishes regional heterogeneity of stimulation responses. Reuse the 62 common matched region sets and conservative exclusions from the [joint contrast](gse249315-mgll-joint-report.md). Stratify by title-derived region codes. Report all group sizes; suppress quantitative estimates for n<5 as a descriptive reporting choice. For each matched region set compute log2(CPM+0.5) differences and summarize median and signs per region. Each donor-title key contributes at most one set per region but can contribute to multiple regions.

| Region code | n | LPS vs control median | IFN vs control median | LPS vs IFN median | Positive LPS vs IFN |
|---|---:|---:|---:|---:|---:|
| CC | 7 | -0.007 | -0.129 | +0.024 | 5/7 |
| GFM | 18 | +0.289 | -0.155 | +0.239 | 11/18 |
| GFS | 1 | — | — | — | — |
| GTS | 8 | +0.407 | -0.011 | +0.288 | 8/8 |
| SVZ | 19 | +0.345 | -0.285 | +0.573 | 16/19 |
| THA | 9 | +0.157 | -0.260 | +0.365 | 7/9 |

The direct LPS–IFN median is positive in all five reported strata; largest observed median in SVZ, smallest in CC. CC does not show a positive median LPS/control contrast. These are descriptive values, not evidence of statistically different region effects. Unequal and overlapping donor groups, unresolved complete donor mapping, sampling and regional cell composition preclude causal or regional specificity claims. Same dataset and post hoc stratification, no independent validation or novelty claim.

[Code](gse249315_mgll_regions.py) · [Aggregates](gse249315-mgll-regions-results.json). Same inputs as prior analysis; run `python3 gse249315_mgll_regions.py /path/to/files`. Own report and derived aggregates CC BY 4.0; third-party material and code not relicensed.
