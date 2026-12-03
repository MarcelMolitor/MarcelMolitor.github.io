# GPR55/CNR2 RNA detection across three human microglia datasets
2026-12-03 · Exploratory secondary analysis; no universal model claim and no independent novelty or receptor function validation.

A follow-up screen of [GSE255658](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE255658) used the public processed workbook, with sample annotations, raw counts and supplied normalized CPM. Seven targets were retained from earlier work, and the 15 wild-type samples alone were screened (five per untreated, LPS and IFN condition, 24 h design). No assumption of independent donors or inferential tests. This was a follow-up prompted by the GSE221013 result, not a preregistered cross-study test.

| Dataset | Cell preparation | GPR55 positive raw/estimated counts | CNR2 positive counts |
|---|---|---:|---:|
| GSE249315 | Human enriched microglia, multiple donor-title groups, different conditions | 334/398 | 376/398 |
| GSE221013 | Human iPSC-derived microglia-like cells, one named line | 0/12 | 11/12 |
| GSE255658 | Human iPSC-derived microglia, WT samples | 7/15 | 6/15 |

In GSE255658 the GPR55-positive counts are 3/5 untreated, 1/5 LPS and 3/5 IFN; author-normalized median CPM respectively 0.18, 0 and 0.18. PTGS2 had positive counts in all 15 and a median author-normalized CPM of 28 in LPS versus 1.9 untreated.

The apparent difference is model- and dataset-specific, not a formal cross-study comparison. Sequencing technology, read depth, preprocessing, culture, treatment, line and cell composition differ. Positive low counts are not evidence of protein or receptor function; zero counts do not prove biological absence. Known general transcriptional differences between iPSC-derived and primary microglia motivate the question (https://pmc.ncbi.nlm.nih.gov/articles/PMC6079257/). The novelty of the exact target-gene pattern has not been established.

## Reproducibility
[Script](gse255658_detection.py) · [Aggregate JSON](gse255658-detection-results.json) (input checksum, all targets). Input: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE255nnn/GSE255658/suppl/GSE255658_processed_counts.xlsx. Run `python3 gse255658_detection.py /path/to/processed.xlsx` with openpyxl (version in JSON).
Earlier datasets: [GSE249315](gse249315-transfer-report.md) and [GSE221013](gse221013-time-profile-report.md).

Decision: candidate model selection requires orthogonal receptor-expression/function checks before the GPR55 × CB2 experiment. An independent matched design is required before a biological generalization or discovery claim.
