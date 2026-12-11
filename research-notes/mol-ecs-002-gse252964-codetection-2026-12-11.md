# MOL-ECS-002 — Cnr2/Gpr55 co-detection in murine microglial pools

2026-12-11 · Exploratory secondary analysis · Marcel Molitor / MOLITOR Research · AI-assisted · Not peer reviewed.

Hypothesis: CB2 and GPR55 activity may interact in microglia. Prior human fixed-QC data: 9786 barcodes, zero co-detection, expected .02395. New source [GSE252964](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE252964), [10.1172/JCI175205](https://doi.org/10.1172/JCI175205), [archive](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE252nnn/GSE252964/suppl/GSE252964_RAW.tar), SHA256 473130e21e20d1733de3e37dea43df38b7a4d14ece552ac462c962e15f4b105d. Day 14 transplant, sorted microglia pools, 5 brains per pool, one library per genotype. Previously identified KO Cnr2 feature QC flag unresolved.

Same sparse matrices, QC >=200 detected genes <=20% mitochondrial UMI; core5 subset detects P2ry12/Tmem119/Sall1/Hexb/Gpr34. Count marginals and observed overlap at thresholds >=1 and >=2 UMIs. Hypergeometric fixed-margin reference, not biological inference; sensitivity stratifies by depth quartiles within each pool.

| Subset | n | Cnr2+ | Gpr55+ | both | expected overlap | P(zero) reference |
|---|---:|---:|---:|---:|---:|---:|
| WT QC200 >=1 | 3137 | 952 | 6 | 0 | 1.821 | .1140 |
| WT QC200 >=2 | 3137 | 400 | 2 | 0 | .255 | .7612 |
| WT core5 >=1 | 2390 | 795 | 1 | 0 | .333 | .6674 |
| KO QC200 >=1 | 2716 | 1001 | 8 | 1 | 2.948 | .0251 |
| KO QC200 >=2 | 2716 | 513 | 3 | 0 | .567 | .5335 |
| KO core5 >=1 | 1925 | 811 | 3 | 0 | 1.264 | .1936 |

WT depth-stratified expectation 2.355, P(zero) .04546; this exploratory reference depends on marker selection and threshold, is not a corrected inferential test. KO depth expectation 3.710; observed 1, so P(zero) is not the tail probability of observed count. The one KO double-positive is not retained at >=2 UMI or core5. Neither transcript detection nor library labels establish intact receptor proteins, cell origin or functional interaction. No biological significance tests, no pooled-cell p values; no absence claim.

DE: Gpr55 bleibt äußerst selten, auch bei relativ häufigem Cnr2. Erstmals in diesem neuen Datensatz ein schwaches Doppel-Signal im KO-Pool, ohne Bestätigung im strengen Filter. Kein Nachweis einer CB2–GPR55-Interaktion. EN: Prioritize protein localization and factorial receptor perturbation over additional sparse transcript filters. MOL-ECS-002 remains unresolved.
[Python](mol-ecs-002-gse252964-codetection.py) · [JSON](mol-ecs-002-gse252964-codetection-results.json).
