# GPR55 detection in human microglia: an exploratory research brief

MOLITOR Research — open data secondary analysis, not peer reviewed.

## Findings
In 18 selected non-hashed donor libraries from GSE204702, 32 of 24,673 annotated microglia barcodes with at least 1,000 RNA UMIs contained GPR55 transcripts (v2: 1/11,410; v3: 31/13,263). Exact fixed-depth rarefaction and shared-support cluster standardization with equal within-cluster donor weighting preserved the descriptive direction. At 1,000 UMIs, combined standardized ratios ranged from 6.52 to 7.49 across four exploratory support thresholds. All 144 leave-one-out contrasts across two depths and four support thresholds retained the same direction. These are dependent sensitivity analyses, not independent replications or significance tests.

## Limitations
Rare single-UMI signals, possible ambient RNA, chemistry/donor confounding, unequal cluster coverage, post-outcome analysis choices and potential cohort overlap limit interpretation. Transcript detection is not receptor protein or function. The original prospective endpoint had fewer than five eligible donors and remained feasibility only. No causal chemistry effect or novel biological mechanism established.

## Reproducibility
[Combined results](gse204702-donor-cluster-gpr55-summary.json), [workflow](../.github/workflows/ecs-gse204702-donor-cluster.yml), [external validation plan](gpr55-external-validation-plan.md), [external inventory](gpr55-external-inventory-summary.json). Original study: https://doi.org/10.1038/s41593-024-01764-7 . External matrix inspection and independent donor verification pending.

## Invitation
We welcome methodological critique and collaboration on matched-donor chemistry comparisons and orthogonal validation of GPR55 detection in human microglia.
