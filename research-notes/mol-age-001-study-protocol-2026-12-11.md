# MOL-AGE-001 — ECS Aging Clock

Status: prospective pilot protocol, novelty unresolved, no results. 2026-12-11.

## Hypothesis
Nine prespecified ECS genes distinguish 2-month and 18-month mouse donors better than expression- and detection-matched nine-gene panels.

Panel: Cnr1, Cnr2, Dagla, Daglb, Napepld, Faah, Mgll, Abhd6, Abhd12.

Discovery dataset: Jin et al., Nature, doi:10.1038/s41586-024-08350-8; https://alleninstitute.github.io/abc_atlas_access/descriptions/Zeng_Aging_Mouse_10Xv3.html .

Prior art: https://pubmed.ncbi.nlm.nih.gov/40707697/ ; https://www.nature.com/articles/s41586-026-10542-3 ; https://www.imrpress.com/journal/FBL/31/11/10.31083/FBL56787 . Initial search does not establish novelty. Complete targeted audit before claiming original discovery.

## Prospective design
Audit donor identity, age, sex, region, batch, pooling and overlap first. Require independent donors in both age groups; if age and batch are inseparable, report limitation and do not claim independent age effects. Use donor-level pseudobulk within prespecified cell classes and matched regions, raw count aggregation followed by library normalization. Never split cells of one donor between train and test. Fit regularized logistic regression with preprocessing and tuning confined to training folds; donor-grouped nested validation. Primary metric balanced accuracy on held-out donors; compare against 1000 nine-gene random panels matched on training-only expression and detection and identical folds; report empirical percentile, AUROC, donor-level uncertainty, and sex/region/batch sensitivity. Missing panel genes trigger feasibility failure rather than silent substitution. Fix random seed 42. Check sex/region-only baseline. Positive pilot requires balanced accuracy >=0.70 and above 95th percentile of matched panels; independent dataset replication required before claiming robust signal. These thresholds are design choices, not established standards. Audit sample size and freeze exact folds and matching implementation before inspecting outcomes. No biological age, causal, clinical, or longevity claims from two chronological ages. Negative results retained.

Cost: public data and free standard compute only; begin with metadata inventory and bounded subsets, avoid full atlas download until feasibility verified.
