# Partial sample metadata audit — 2026-12-06

Status: release gate remains open. Four previously reported GEO mappings are listed below; the current direct GEO retrieval returned a browser verification page, so none were freshly independently verified in this round.

| Matrix ID | Expected group in archived code | Previously reported GEO accession |
|---|---|---|
| 3018 | CpG WT | GSM5266041 |
| 3019 | CpG WT | GSM5266042 |
| 3020 | CpG WT | GSM5266043 |
| 2054 | CpG KO | pending |
| 2055 | CpG KO | pending |
| 2056 | CpG KO | GSM5266055 |
| 3021 | PolyIC WT | GSM5266044 |
| 3022 | PolyIC WT | pending |
| 3023 | PolyIC WT | pending |
| 2057 | PolyIC KO | pending |
| 2058 | PolyIC KO | GSM5266057 |
| 2059 | PolyIC KO | pending |

Source to verify: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337
Alternative official source: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE173nnn/GSE173337/soft/GSE173337_family.soft.gz

Do not infer missing accession IDs from numerical adjacency. Verify sample title, genotype, stimulus, biological source and independence against the SOFT metadata and original publication. Until then retain draft status. No new expression statistics calculated.

## Additional indexed GEO cross-check
The indexed official series record explicitly lists GSM5266041 3018_CpG_wt, GSM5266042 3019_CpG_wt and GSM5266043 3020_CpG_wt. Two additional sample-title mappings are therefore supported; six of twelve mappings are now documented, including the four previously reported. Direct page retrieval still returned browser verification. SOFT metadata and biological independence are not yet verified. No new expression calculations. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337

## Resolution: supplied official SOFT metadata, 2026-12-06
The user supplied GSE173337_family.soft.gz. Parsed all 27 SAMPLE records directly, including title, genotype, agent and strain. All twelve contrast sample identifiers match the expected genotype/stimulus labels. See [sample_manifest.csv](sample_manifest.csv). SOFT SHA256: 1ce19ab648965591127394465702ec15dbe402b28623be8c71054f09ef35aa56. Group counts: controls WT 6, KO 3; LPS/IFNg, CpG and Poly_IC each WT 3, KO 3. Source names are microglia, neonatal brain. WT strain C57BL/6J and KO strain B6.Cg-Cnr2tm1Zim; possible genetic-background confounding merits consideration. Individual animal or culture independence is not established by these labels. Sample-label gate resolved; biological independence and release review remain open. No new expression computation.
