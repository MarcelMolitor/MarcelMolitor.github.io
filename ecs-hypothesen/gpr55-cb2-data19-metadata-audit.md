# DATA-19-M1 — Metadata and covariate audit

2026-12-01. Literature-based methodological audit; no new expression analysis.

Source: Panousis et al., Nature Communications (2025), https://doi.org/10.1038/s41467-025-61670-9. Authors' code: https://github.com/andersonlab/macromap_eqtl. The paper describes technical covariate adjustment in its expression analysis, including runID, donor, library preparation method, sex, purity, differentiation media, estimated cell diameter and differentiation duration. This does not establish that our selected 138 sample-name-derived keys correspond to 138 independent donors.

## Required reconciliation before inference

1. Obtain official library metadata and record source, version and checksum. The authors' repository documents a Data directory, but its contents could not be retrieved during this audit.
2. Join count matrix column IDs to official library identifiers exactly; report unmatched and duplicate identifiers, never silently discard them.
3. Cross-tabulate line IDs against donor IDs and condition/time; distinguish biological donors, cell lines and technical replicates.
4. Check missingness and confounding of run, preparation, sex, purity, media, diameter and differentiation duration with stimulation and time. Retain a documented complete-case cohort and compare its composition against the original cohort.
5. Resample at donor level, with all matched conditions preserved; if multiple lines per donor occur, specify aggregation or a hierarchical estimator before computing target outcomes. Do not copy donor fixed-effect regression from the original study without checking identifiability for our paired contrast.
6. Compare unadjusted, background-adjusted and prespecified technical-covariate-adjusted estimates with uncertainty and attrition. Report confounded or unidentifiable models rather than forcing estimates.

No new effect size, confirmed donor count, or independent replication is claimed. Metadata retrieval and actual reconciliation remain open. Prior protocol: [DATA-19](gpr55-cb2-data19-protocol.md).
