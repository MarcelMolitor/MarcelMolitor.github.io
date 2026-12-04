# External validation source audit

- GSE135437: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE135437 ; https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4008962 explicitly describes binomial conversion of observed UMIs to transcript counts. Public TAR 24.6 MB, TSV. Cross-assay detection only pending annotation/donor mapping; no raw UMI rarefaction.
- Patel 2022 https://doi.org/10.1111/acel.13606 confirms v2 and v3 Chromium chemistry. Raw matrix availability and per-library metadata remain unresolved.
- MIT https://compbio.mit.edu/microglia_states/ lists processed count matrix of 152459 immune cells and selected/full metadata, alongside overlap tables for Mathys studies, including cell chemistry. Full human raw data and donor mapping require Synapse DUC. Separate single-nucleus assay; overlap with GSE204702 not established. Do not equate 194k multiomic profiles with count matrix size.

No target expression inspected, no confirmed independent replication. Prioritize a metadata-only inventory of public processed files and verify count scale and identifiers before target extraction.
