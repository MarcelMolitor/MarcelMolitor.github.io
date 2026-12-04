# GPR55 transcript detection in human microglia-enriched single-cell datasets: exploratory technical sensitivity and cross-dataset comparison

MOLITOR Research | 2026-12-05 | Draft research report, not peer reviewed or deposited on Zenodo.

## Abstract
We reanalyzed public single-cell expression data to investigate rare GPR55 detection and its sensitivity to technical and population-level variation. In 18 selected GSE204702 donor libraries, 32 of 24,673 annotated microglia barcodes with at least 1,000 RNA UMIs were GPR55-positive. Detection was higher in v3 than v2 libraries, including after exploratory fixed-depth and donor/cluster standardization. In the external GSE137444 microglia-enriched matrix, 172 of 25,689 eligible barcodes were GPR55-positive. An initially positive TMEM119 detection contrast reversed after standardization by sample prefix and count-depth strata. These observations highlight the limitations of unadjusted rare-transcript comparisons. Neither a causal chemistry effect nor a biological association or independent replication is established.

## Data and methods
GSE204702 (https://doi.org/10.1038/s41593-024-01764-7): selected non-hashed donor libraries, author-annotated microglia, exact barcode/QC mapping. Exploratory pooled thresholds, hypergeometric fixed-UMI rarefaction, common cluster support and equal donor weights within clusters. Pilot and follow-up are drawn from the same study. The initial prespecified contrast between microglia and other annotated cells had only four eligible donors of ten selected; it remained feasibility-only, with one opposite direction and three ties.

GSE137444 (Mancuso et al., https://doi.org/10.1038/s41593-019-0525-x): public human patient matrix, seven sample prefixes, 28,062 unique barcodes, 27,891 unique features, nonnegative integer values. Matrix SHA256 1267549983737e83a7ad37c1ae5632b12380f88dd66e73984095e7a5b02548cd. Treat as microglia-enriched, not exclusively annotated microglia. Count units are not assumed to be verified raw UMIs. Exact gene symbols; positive means count greater than zero. Marker comparisons standardize GPR55-negative rates to the positive-barcode distribution within sample prefix and depth strata; depth excludes both tested genes. Two bin grids, three minimum positive supports, minimum 20 negative barcodes, full sample and leave-one-prefix-out. These are exploratory dependent comparisons, not independent tests.

## Results
### GSE204702
At >=1000 UMIs: v2 1/11410 (0.00876%), v3 31/13263 (0.23373%); pooled ratio 26.67. Fixed-depth plus donor/cluster standardization at 1000 UMIs produced ratios 6.523–7.491 across four support thresholds. At 2000 UMIs the v2 estimate was zero; ratios undefined. Donor and chemistry remain confounded.

### GSE137444
| Count threshold | Barcodes | GPR55 | CNR1 | CNR2 |
|---|---:|---:|---:|---:|
| Nonzero | 28062 | 173 | 30 | 465 |
| 1000 | 25689 | 172 | 28 | 460 |
| 2000 | 22573 | 169 | 27 | 440 |

At threshold 1000, GPR55 detected in six of seven prefixes; equal-prefix mean 0.55466%, pooled 0.66955%. Excluding RM102 yields 76/20467 (0.37133%). 169 of 172 positives have one count. The higher observed detection in this v2 enriched matrix than in GSE204702 v2 annotated microglia cautions against attributing differences to chemistry alone; cross-study denominators and selection are not directly comparable.

### Marker context
| Marker | Crude difference (percentage points) | Coarse standardized difference (pp) |
|---|---:|---:|
| TMEM119 | 20.418 | -2.857 |
| P2RY12 | 9.477 | 1.340 |
| AIF1 | 13.512 | 1.185 |
| CNR1 | -0.110 | -0.309 |
| CNR2 | 1.124 | 0.0055 |

TMEM119 fine-bin contrast -3.087 pp; both primary descriptive settings retain 172 positives in six prefixes. All six full-sample variants negative, 45/48 total variants negative. Three positive exceptions occur after excluding RM102 and requiring stricter support (28–62 positive barcodes). Full range -5.709 to +4.283 pp. The crude positive association is not supported after adjustment. No statistical significance or negative biological regulation inferred.

## Limitations
Sparse counts, possible ambient RNA, cell selection and state composition, residual depth confounding, sample/donor differences, exploratory selection, and unresolved external annotation and cohort independence. No causal effect, receptor protein abundance, activity or clinical conclusion. No established novelty claim. Direction counts are not probabilities. No formal independent replication.

## Reproducibility
- [GSE204702 prospective results](gse204702-prospective-results.json)
- [Chemistry/depth summary](gse204702-chemistry-depth-summary.json)
- [Donor-cluster sensitivity](gse204702-donor-cluster-gpr55-summary.json)
- [External matrix audit](gse137444-matrix-audit-results.json)
- [External expression results](gse137444-expression-results.json)
- [Marker depth results](gse137444-marker-depth-results.json)
- [Complete sensitivity audit](gse137444-marker-depth-complete-audit.json)
- Workflows: https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47449804713 and https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47450282189.

## Publication status
Draft for author review and eventual Zenodo deposition. AI-assisted analysis/code and drafting; human author must verify and approve final release. Intended CC BY 4.0 for eligible original report and derived aggregates only; preserve third-party terms. No new DOI assigned.
