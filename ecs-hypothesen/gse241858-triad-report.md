# Independent short-time MGLL–ABHD6–ABHD12 transfer screen
2026-12-03 · MOLITOR Research · descriptive secondary analysis.

[Plan](gse241858-triad-plan.md), commit 57f736ccc74ed91b5865acfe5ccd95977f88fbaa before target inspection. [GSE241858](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE241858), PMID 37969043. Cytokine matrix, WT only, 2h separate LPS/IFN. Three complete title keys CTRL_A_2, CTRL_B_1, CTRL_B_2; one incomplete CTRL_A_1 excluded as planned. No assumed donor independence; R47H excluded. Unique gene symbol rows and expected columns verified against GEO titles. Count-row sum CPM; within-title log2((LPS CPM+p)/(IFN CPM+p)).

| Gene | Median contrast p=0.5 | Positive/3 | Predicted direction |
|---|---:|---:|---|
| MGLL | +0.289 | 3 | agrees |
| ABHD6 | +0.509 | 3 | contradicts |
| ABHD12 | +0.162 | 3 | contradicts |

Expected joint pattern +/−/− occurs in 0/3, unchanged for p=0.1 and 1.0. All three genes show positive LPS–IFN contrasts in all three title keys. Full raw counts and CPM, including untreated, in JSON. The prior [human cross-model pattern](gse249315-ecs-joint-triad-report.md) does not generalize to this 2h model. MGLL direction remains consistent. Different studies, doses, cell lines, time and normalization prevent attribution to time alone. No causal, functional, statistically validated or novelty claim. Small sample and title matching are limitations.

[Code](gse241858_triad.py) · [Results](gse241858-triad-results.json). Download GSE241858_TREM2_cytokine_RNAseq_countsfile.txt.gz from GEO, rename counts.gz; run `python3 gse241858_triad.py counts.gz`. Identical repeat output verified. Own report and derived aggregates CC BY 4.0; third-party material and code not relicensed.
