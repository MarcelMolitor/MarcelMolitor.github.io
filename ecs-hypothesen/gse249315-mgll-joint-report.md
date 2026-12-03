# Joint MGLL stimulus contrast in matched human microglia
2026-12-03 · MOLITOR Research · post hoc sensitivity of the same GSE249315 study.

Source: [GEO](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315), [Snijders et al. 2025](https://doi.org/10.1016/j.bbi.2025.106095). Reuse the [previous QC and matched regions](gse249315-mgll-report.md). Select only region/title-key sets with both LPS and IFNy plus untreated control; assert unique treatment per key. Average log2(CPM+p) differences equally within each donor-title key. Compare LPS directly with IFNy, and classify joint signs relative to control. No donor-level records released.

At p=0.5, 62 matched region sets, 38 donor-title keys:

| Joint response | Keys |
|---|---:|
| LPS higher, IFNy lower | 19 |
| LPS lower, IFNy higher | 1 |
| Both higher | 7 |
| Both lower | 11 |

Direct LPS minus IFNy median log2 difference +0.3383, positive in 31/38 keys, negative in 7/38. Leave-one-key-out median range +0.3317 to +0.3449. All sign counts unchanged at p=0.1 and 1.0. Median contrast stays positive. Only half the keys exhibit the predicted opposite signs relative to control; a universal switch is not supported.

Same dataset, post hoc and title-derived donor assignments, not independent replication or statistically validated effect. No combined treatment, enzyme activity or lipid concentrations measured. No causal interpretation or novelty claim.

[Code](gse249315_mgll_joint.py) · [Results](gse249315-mgll-joint-results.json). Run with the same inputs as the prior report: `python3 gse249315_mgll_joint.py /path/to/files`. Own report and derived aggregates CC BY 4.0; third-party data and code not relicensed.
