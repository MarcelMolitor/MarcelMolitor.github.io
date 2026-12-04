# GPR55 secondary descriptor comparison — 2026-12-04

Exploratory post-hoc reanalysis of all six previously archived descriptors in [activation benchmark](publication-data/gpr55_activation_benchmark.csv). No new coordinates were measured. Original groups: inactive reference 9TC7, 9TC8, 9IYA; comparison 9TC9, 9GE2, 9GE3, 8ZX4, 8ZX5, 9IY8. Signed gap is the larger of min(inactive)-max(comparison) and min(comparison)-max(inactive); positive means nonoverlap. Direction selected on development data and fixed for the C287 exclusion. Pearson correlations use all nine entries.

| Descriptor | Gap Å | Direction | r with M274–F239 | r with R119–Y288 | Gap excluding C287 substitutions Å |
|---|---:|---|---:|---:|---:|
| M274–F239 CA | 1.1194 | inactive higher | 1.0000 | 0.9633 | 1.1299 |
| R119–S231 polar | -1.1344 | inactive higher | 0.3486 | 0.3450 | -0.9843 |
| R119–S231 CA | 0.1254 | inactive lower | -0.6836 | -0.5880 | 0.2933 |
| R119–Y288 CA | 1.2410 | inactive higher | 0.9633 | 1.0000 | 1.7230 |
| Y101–N278 polar | -1.3063 | inactive higher | 0.6746 | 0.7597 | 1.2635 |
| Y101–S277 polar | 0.6547 | inactive lower | -0.8683 | -0.7709 | 0.7211 |

R119–S231 CA and Y101–S277 polar are secondary exploratory candidates if their positive gaps persist under exclusions; the latter is a different distance definition, not directly interchangeable with C-alpha distance. Lower absolute pooled correlation does not establish independent information or a mechanism. All descriptors were already present in the benchmark, and this analysis is not an independent discovery or validation. Small sample, shared provenance, construct differences, and post-hoc selection limit inference. No new threshold is proposed. Future work should verify polar atom definitions, missingness and local density before prospective evaluation. The original frozen thresholds remain unchanged.
