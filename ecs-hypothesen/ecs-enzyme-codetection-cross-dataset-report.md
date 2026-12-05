# Endocannabinoid enzyme transcript co-detection: cross-dataset follow-up of NAPEPLD–FAAH and DAGLB–MGLL

MOLITOR Research | 2026-12-05 | Exploratory research report draft; AI-assisted; not peer-reviewed.

## Summary
Positive depth-stratified co-detection excesses in GSE137444 were not corroborated in selected GSE204702 author-annotated microglia. Both pairs had negative full-sample excesses in all four follow-up settings. This does not establish a negative biological association or equivalence.

## Methods
Follow-up protocol recorded before joint enzyme extraction: [protocol](gse204702-enzyme-codetection-validation-plan.md). The discovery matrix is microglia-enriched, with seven sample prefixes and unverified UMI provenance. Follow-up comprises 18 previously QC-verified non-hashed donor libraries and author-annotated microglia. Conditional independence expectation is the sum of nA*nB/n across library/prefix and pair-excluded depth bins. Eligibility uses original total counts. Two thresholds and two bin grids; comparisons are dependent. Primary: NAPEPLD–FAAH, threshold 1000, coarse grid. Secondary: DAGLB–MGLL and sensitivity settings. No significance tests.

## Results
| Pair | Threshold | Grid | Discovery O/E | Follow-up O/E | Follow-up observed / expected |
|---|---:|---|---:|---:|---:|
| NAPEPLD–FAAH | 1000 | coarse | 1.4157 | 0.9289 | 14 / 15.072 |
| NAPEPLD–FAAH | 1000 | fine | 1.3643 | 0.9451 | 14 / 14.814 |
| DAGLB–MGLL | 1000 | coarse | 1.0294 | 0.9870 | 468 / 474.175 |
| DAGLB–MGLL | 1000 | fine | 1.0226 | 0.9798 | 468 / 477.627 |
| NAPEPLD–FAAH | 2000 | coarse | 1.3991 | 0.9766 | 13 / 13.311 |
| NAPEPLD–FAAH | 2000 | fine | 1.3478 | 0.9956 | 13 / 13.057 |
| DAGLB–MGLL | 2000 | coarse | 1.0260 | 0.9830 | 428 / 435.402 |
| DAGLB–MGLL | 2000 | fine | 1.0193 | 0.9761 | 428 / 438.488 |

Primary endpoint: discovery 218 observed versus 153.989 expected; follow-up 14 versus 15.072. Follow-up primary excess −1.072; 16 of 18 leave-one-library-out contrasts negative. At threshold 1000, coarse grid, follow-up chemistry-specific ratios for NAPEPLD–FAAH were 0.455 (v2, 2 observed) and 1.123 (v3, 12 observed). Sparse counts and donor/chemistry confounding preclude causal attribution.

## Interpretation and limitations
The prespecified descriptive corroboration rule was not met for either pair. Differences in populations, tissue selection, capture chemistry, depth, count provenance, sparse detection and unresolved cohort overlap limit cross-study comparisons. No pooled cross-study estimate, enzyme activity, substrate flux, causal effect, formal equivalence, or independent replication is claimed. Negative follow-up must be retained alongside discovery. This is not a new biological mechanism or established novelty claim.

## Reproducibility
- Discovery source blob 1f733f03e90e33212014ee92fe550398c74b6bb3; [results](gse137444-depth-codetection-results.json); workflow run 47455204421.
- Follow-up source blob 2237ee19a8f4263358e830bbdbccdd1c8f328c95; [results](gse204702-enzyme-codetection-results.json); workflow run 47455751425.
- [Frozen protocol](gse204702-enzyme-codetection-validation-plan.md), blob 7ed7e0c678b03b27a42d2eb4d8bcc9c9710e564e.
- Original data: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE137444 and https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE204702.

Draft for human author and rights review; no Zenodo deposit or DOI for this report.
