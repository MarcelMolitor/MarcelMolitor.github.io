# GSE306820 — independent stimuli-specific human iPSC-microglia audit

**Status:** GEO metadata inventory workflow added; sample count, sample-level design and supplementary file URLs will be confirmed from the GEO SOFT record before differential expression.

## Why this dataset is useful

This is a separate study and research group from GSE219284/GSE243243 and GSE293037. It provides human iPSC-derived microglia challenged with myelin debris, a TREM2 agonist antibody, control IgG, combinations of antibody plus myelin, and untreated controls. The paper reports bulk RNA-seq using four independently cultured microglia batches.

## Questions for MOLITOR

1. Does myelin induce a coordinated lipid-handling response involving ABCA1, ABCG1, PLIN2, PPARG, SREBF2 and cholesterol synthesis genes?
2. Does TREM2 agonism alter this myelin-response program?
3. Are ECS genes (CNR2, GPR18, GPR55, FAAH, MGLL, DAGLA/B, NAPEPLD) responsive to myelin or TREM2 agonism?
4. Do lysosomal/autophagy markers (TFEB, TFE3, LAMP1/2, CTSB/D, CTSS, NPC1/2, ATP6V subunits) move with or independently of lipid-handling markers?

## Published context — not a MOLITOR discovery

The authors report that myelin debris increased lipid efflux transporters ABCA1 and ABCG1 and the lipid-droplet-associated gene PLIN2, while reducing SREBF2 and several cholesterol synthesis genes (including HMGCR, MVK, MSMO1 and FDFT1). qPCR and PLIN2 protein/lipid-droplet imaging provided additional validation. The authors also report that TREM2 agonist antibody treatment reduced acute myelin phagocytosis and increased chemokines. These are author-reported findings; our proposed work is a secondary analysis focused on ECS/lysosome co-response and interaction patterns.

## Statistical plan

The source paper used DESeq2 on raw aligned counts. Our analysis must use the raw integer count matrix and sample-level metadata, not normalized CPM. Start with a design matrix that respects the actual experimental conditions and four independent culture batches. Confirm whether each treatment group has n=4 and whether batches are paired/blocked before selecting a model. Use prespecified contrasts (myelin vs untreated; TREM2 agonist vs IgG; TREM2 agonist + myelin vs IgG + myelin) and BH FDR correction. Do not infer a full factorial interaction unless all necessary control combinations and batch structure are present.

## Limitations

This is an in-vitro iPSC microglia model from two donor-derived lines in the broader study; the RNA-seq experiment's exact line/batch distribution must be verified from metadata. Transcript abundance does not establish receptor protein, ligand levels, signaling activity, phagocytic flux or lysosomal function. The dataset is independent of the GSE293037 GPR34/TREM2 knockout study but still shares limitations of iPSC-derived microglia.

## Provenance and reproducibility

- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE306820
- Publication: Haskell et al., Alzheimer's & Dementia (2026), DOI 10.1002/alz.71117; PMID 41639038.
- Inventory script: `audit_gse306820_inventory.R`
- Workflow: `.github/workflows/gse306820-inventory.yml`
- Workflow artifact retention: 90 days.

**No gene-level result is claimed until the GEO metadata and raw count matrix have been retrieved and validated.**
