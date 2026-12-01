# DATA-19 — External validation eligibility protocol

2026-12-01. Protocol following exploratory DATA-17 and DATA-18; no new expression result.

## Primary endpoint
Independent human myeloid-cell donors measured at both 6 h and 24 h following R848, smooth LPS and time-matched controls. Freeze the DATA-18 CPM, working dispersion 0.1, median background adjustment specification before inspecting target results. Estimate the difference of changes in partial rank correlations of CNR2 and PTGS2 between R848 and sLPS. Resample independent donors jointly across conditions. Report effect and nominal 95% interval, donor count, missingness and all exclusions. A positive estimate with interval excluding zero supports the direction; otherwise report inconclusive or contradictory evidence. No causal inference.

## Eligibility screen
MacroMap (https://doi.org/10.1038/s41467-025-61670-9) contains the required conditions but is the discovery dataset, not independent validation. Supplementary Data 2 is a candidate source for sample metadata; reconcile exact library, cell line, donor, and batch before claiming independence of the 138 matched keys.

GSE249315 primary human microglia (https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315; example protocol https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM7933707) includes R848 and LPS stimulation at 6 h. This cannot validate the 6-to-24-hour temporal interaction. A six-hour contrast is a distinct secondary endpoint and must be labeled cross-cell-type comparison, with donor and brain region handled explicitly. The different LPS preparations and cell types constrain interpretation. Prior exploration of this dataset also prevents treating it as a wholly untouched holdout.

## Remaining blockers
No eligible independent dataset with the full matched temporal design established by this limited screen. Official MacroMap metadata not yet downloaded or reconciled. Do not label same-dataset sensitivity analyses as replication. Record negative and inconclusive outcomes; no discovery or priority claim.
