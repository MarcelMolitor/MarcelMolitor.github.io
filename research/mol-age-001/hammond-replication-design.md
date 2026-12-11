# MOL-AGE-001 — Hammond replication design

Status: prospective analysis plan, not completed replication. 2026-12-11.

Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE121654 ; BioProject https://www.ncbi.nlm.nih.gov/bioproject/498043 ; Hammond et al., Immunity 2019, doi:10.1016/j.immuni.2018.11.004.

Public GEO metadata confirm P100 and P540 samples and digital expression matrices aligned to mm10. Example sample records GSM3442033 and GSM3442037 respectively. Do not treat these examples as the complete cohort. Full GEO landing page access was blocked by CAPTCHA during verification; full manifest and original matrices not retrieved.

Primary contrast: untreated P540 versus P100 male microglia, conditional on verifying individual animal identifiers, treatment, sex, pooling and batch. Exclude injury and saline intervention samples. Do not infer independence from GSM IDs alone. Compare with Buckley only after verifying anatomical and technical differences. Whole brain versus SVZ is a cross-context comparison, not exact replication.

Preselected ECS panel: Cnr1, Cnr2, Gpr55, Gpr18, Dagla, Daglb, Napepld, Faah, Mgll, Abhd6, Abhd12. Context markers: Trem2, P2ry12, Aif1, Tmem119. Keep context markers separate from primary tests. Verify gene identifiers and counts provenance. Sum raw counts across microglia within each verified independent biological replicate; use all genes for library normalization, then estimate age effects with a suitable count-based model and report log2 fold changes, confidence intervals, detection and BH-adjusted p-values across the prespecified panel. If age and batch are inseparable or sample independence is unresolved, report descriptive results only. Missing genes are not zero expression. Require direction concordance and prespecified evidence threshold before calling replication; report null results and uncertainty. RNA abundance does not establish ligand concentrations or receptor activity.

Next step: retrieve full sample manifest and raw count matrices from GEO or author-supported alternative. No expression effects calculated yet.
