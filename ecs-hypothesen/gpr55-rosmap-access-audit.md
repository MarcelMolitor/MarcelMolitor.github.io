# ROSMAP external comparison access audit

Sources: https://compbio.mit.edu/microglia_states/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10644954/ ; https://www.nature.com/articles/s41593-024-01764-7

Sun et al. 2023 uses ROSMAP; Tuddenham et al. 2024 also reports ROSMAP connections. Donor overlap among the selected 18 libraries is unresolved. Treat the Sun dataset as complementary cross-assay evidence, not independent replication. No attempt to reidentify deidentified participants.

Public resource URLs from the authors:
- https://personal.broadinstitute.org/cboix/sun_victor_et_al_data/ROSMAP.Microglia.6regions.seurat.harmony.selected.deidentified.metadata.txt
- https://personal.broadinstitute.org/cboix/ad427_data/MIT_ROSMAP_Studies_Overlap/Individual_Cells_Across_Studies_v2.csv
- https://personal.broadinstitute.org/cboix/sun_victor_et_al_data/ROSMAP.ImmuneCells.6regions.snRNAseq.counts.rds?dl=0

All three direct file retrievals failed in the web reader. This does not establish that the files are unavailable to other clients. No matrix or metadata contents verified. The published overlap tables address MIT studies, not necessarily GSE204702. Full human metadata requires authorized Synapse access and DUC. Do not circumvent access controls. Prefer documented distinct recruitment cohort for independent validation. No external expression outcome computed.
