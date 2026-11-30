# BIO-012 — Cannabinoid Receptor Activation Fingerprint (working title)

2026-11-30. Exploratory method proposal, not a validated classifier.

## Existing methods
- Contact fingerprints already described in 2016: https://pmc.ncbi.nlm.nih.gov/articles/PMC5008462/
- Continuous residue-residue contact scores (RRCS) and activation changes: https://doi.org/10.7554/eLife.50279
- GPCR class-specific activation contact networks: https://doi.org/10.1038/s41594-021-00674-7
- GPCRdb comparative structure platform: https://doi.org/10.1038/s41594-021-00675-6
- Contact-map PCA for state separation: https://doi.org/10.1038/s41467-022-29609-6
- GPCRdb activation score documentation: https://docs.gpcrdb.org/structures.html

## Proposed benchmark
Use fixed ring geometry and matched-atom binary contacts at 4.0, 4.5, 5.0 Å as a transparent cannabinoid-specific baseline. Compare against ring angle alone, GPCRdb activation score and RRCS; document differences in coverage, state definition and missingness. Use only independently validated generic mappings. Store per-structure features before pair comparisons. No imputation of missing contacts as absence. Group evaluation by publication and shared constructs, avoid reuse of reference structures across training and test. State labels must be independently curated; agonist-bound without coupling partner remains a separate category. Report descriptive results when held-out state groups are insufficient. Current single inactive CB2 reference precludes meaningful independent CB2 state classifier validation.

## Decision
The general fingerprint concept is established, not novel. CRAF is a working label for a possible reproducible cannabinoid-focused benchmark. No performance estimates, new measurements or novelty claims. Search based on indexed literature excerpts and documentation; full-text appraisal pending.
