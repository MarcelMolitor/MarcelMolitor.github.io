# MOL-ECS-001-MODEL-19 — Independent decay calibration
2026-12-01 · AI-assisted synthetic analysis; not experimental or peer reviewed.

Extends [MODEL-18](MOL-ECS-001-MODEL-18.md). Same exact trafficking, true coefficients p=-1,q=-.6, k=.25/h, time designs, Gaussian Y noise and 181-point decay grid. Add hypothetical independent unbiased observation C=k+epsilon, Gaussian SD 0.1, 0.05 or 0.02/h, compared with no calibration. For each of 200 datasets per design/noise pair, use identical Y observations and standardized calibration error across scenarios. Fit p,q by unconstrained least squares conditional on each k, minimize RSS/SD_Y^2+(k-C)^2/SD_C^2 (omit second term for baseline). First minimum on ties. LCG seed 20261219, recurrence and Box-Muller as MODEL-18; iterate designs then Y noise then replicate, draw Y noise in time order followed by calibration error. No constraint on p,q. True k on grid.

## Results
Each cell contains pooled p/q RMSE; decay RMSE (/h); number of boundary fits out of 200.

| Times h | Y SD | No calibration | C SD .1 | C SD .05 | C SD .02 |
|---|---:|---|---|---|---|
| 0.5, 2, 6, 24 | 0.05 | 0.11404; 0.03954; 0 | 0.10415; 0.03568; 0 | 0.08941; 0.02953; 0 | 0.06278; 0.01671; 0 |
| 0.5, 2, 6, 24 | 0.2 | 0.46458; 0.16044; 30 | 0.29784; 0.07876; 2 | 0.23790; 0.04452; 0 | 0.20897; 0.01884; 0 |
| 1, 2, 4, 6 | 0.05 | 0.26226; 0.14667; 30 | 0.14963; 0.08224; 4 | 0.09439; 0.04660; 0 | 0.06175; 0.01929; 0 |
| 1, 2, 4, 6 | 0.2 | 0.50387; 0.24955; 145 | 0.26819; 0.09840; 13 | 0.22959; 0.05298; 0 | 0.21626; 0.02125; 0 |
| 12, 24, 48, 72 | 0.05 | 29.64429; 0.27593; 142 | 2.50378; 0.09431; 7 | 0.97121; 0.05217; 1 | 0.66070; 0.02110; 0 |
| 12, 24, 48, 72 | 0.2 | 62.23068; 0.26786; 171 | 7.70670; 0.09981; 5 | 3.20696; 0.05009; 0 | 2.32081; 0.02000; 0 |

1200 synthetic datasets, 4800 scenario-level selections sharing profile fits. All calculated in JavaScript. Calibration measures the exact same decay parameter by construction; real assays may not meet that assumption. Late-only designs remain potentially ill-conditioned. No empirical fitting, noisy trafficking, assay bias or donor variation. No independent reproduction or biological validation. Compare only within this benchmark, as MODEL-18 used a different seed. Next quantify uncertainty in trafficking estimates and compare joint versus plug-in fitting.

Deutsch: Gepaarte Simulation einer unabhängigen Abklingratenmessung. Hypothetische Genauigkeit, keine experimentelle Validierung.
