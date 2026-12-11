# MOLITOR Research — multi-track research sprint

**Date:** 2026-12-12  
**Mode:** Multi-track literature and provenance audit  
**Status:** Internal research checkpoint; no new wet-lab or independent statistical result.

## Track A — FAAH rs324420: population-specific LD

### What is established
- The rs324420–rs2295632 pair has a published **r² = 0.69** in a combined German childhood-obesity family sample (603 families). The association with childhood obesity was nominal and the authors reported no adult-obesity/BMI association in their population-based analyses; the result was not corrected for multiple testing. This is not a lipid-association replication and must not be generalized to other ancestry groups.
- LDlink uses 1000 Genomes reference haplotypes and reports population-specific r² and D'. Its documentation emphasizes that r² is allele-frequency-sensitive.
- Ensembl REST documents a pairwise LD endpoint: `GET /ld/:species/pairwise/:id1/:id2`, with optional `population_name`. The available population names can be retrieved from the Ensembl variation-populations endpoint filtered for LD.

### What remains unmeasured
No population-specific LD value for rs324420–rs2295632 was successfully retrieved in this sprint. Do not populate EUR/AFR/EAS/AMR/SAS r² values from inference or from the German family cohort.

### Next exact analysis
1. Resolve rs324420 and rs2295632 against dbSNP/Ensembl and confirm both are biallelic in the selected build.
2. Retrieve supported 1000 Genomes population IDs from Ensembl.
3. Query pairwise LD separately for EUR, AFR, AMR, EAS and SAS (where both variants are present).
4. Record r², D', sample/population identifier, assembly, reference panel/version, and missing-variant errors.
5. Compare the results only as reference-panel LD; do not substitute them for LD in the British, JHS, HCHS/SOL, ARIC or CRIC study cohorts.

## Track B — MOL-AGE-001 / GSE208386: metadata design

### New source verification
The GEO Series page confirms 64 bulk RNA-seq samples, mouse microglia, BGISEQ-500, the processed file `GSE208386_all_bulk_RNAseq_data_after_combatseq_20220630.csv.gz`, the SRA-linked BioProject PRJNA859785, and downloadable SOFT/MINiML family records. The GEO listing uses labels such as rep1–rep5 in sample titles.

### Interpretation boundary
A rep label is a submitted sample label, not sufficient evidence on its own that samples represent independent animals. The GEO format specification distinguishes biological replicates from technical replicate categories, but the actual GSE208386 MINiML/SOFT repeat annotations and animal-level mapping still need extraction. Do not infer independence from title suffixes.

### Design constraint remains
The LPS groups listed on the Series page are female-only. This prevents a balanced sex-by-treatment analysis from this series alone. Age coverage is also uneven. No expression-level test is performed in this checkpoint.

### Next exact analysis
1. Retrieve the full SOFT or MINiML family file and parse all 64 GSM records.
2. Extract title, source, characteristics, treatment, age, sex, individual/animal ID, replicate factor, extraction/batch and BioSample/SRA accessions.
3. Compare title rep suffixes with explicit repeat annotations and SRA metadata.
4. Inspect the processed CSV header, dimensions, gene identifiers, value scale and normalization/ComBat-seq description.
5. Only then specify estimable contrasts and a model; do not run differential expression until sample independence and design rank are established.

## Track C — GPR55: HDX-MS and glycopeptide evidence

### Supplementary file map verified from the official supplementary-file description
- **Supplementary Data 1:** MS/MS spectra of GPR55 glycopeptides, with site-specific glycosylation across expression systems and receptor mutants.
- **Supplementary Data 2:** HDX-MS deuterium-uptake plots for GPR55 receptor peptides across six experimental conditions.
- **Supplementary Data 3:** HDX-MS uptake plots for the Gγ₂–Gα₁₃ portion across six conditions.
- **Supplementary Data 4:** underlying HDX-MS data table for GPR55 and Gγ₂–Gα₁₃ peptides.
- **Supplementary Movie 1:** morph between inactive and active BI-6229-bound GPR55 structures, highlighting the VII/VIII switch.

The plot description specifies missing peptide entries where peptides were not observed in some samples and 99% confidence intervals from quadruplicate measurements at each time point. Those quadruplicates must not automatically be called biological replicates.

### Analytical consequence
The receptor HDX plots (Data 2), Gα13 HDX plots (Data 3), numerical HDX table (Data 4), and glycopeptide MS/MS spectra (Data 1) are distinct evidence layers. Integrate them by mapped region and condition, not by treating them as one assay. The absence of glycosylated ECL2 peptides from HDX is a coverage limitation; glycopeptide MS/MS can establish glycan evidence but does not itself supply HDX dynamics for those glycosylated peptides.

### Next exact analysis
1. Obtain Supplementary Data 4 and Source Data workbook.
2. Parse peptide sequences, residue ranges, condition, timepoint, uptake, confidence intervals, missingness and back-exchange handling.
3. Map peptides onto the receptor sequence and structural models; flag overlaps and uncovered residues.
4. Separately map Data 1 glycopeptide evidence onto the N171/ECL2 region and expression systems.
5. Test condition contrasts only where peptide coverage and comparability permit; retain N171Q mutation, construct engineering and ligand identity as confounders.

## Cross-track priority

The most useful near-term work is **data acquisition and provenance**, not additional speculative hypothesis generation:
1. GPR55: obtain and parse the compact supplementary HDX table and source workbook.
2. GSE208386: obtain and parse the 64-sample SOFT/MINiML design.
3. FAAH: execute actual Ensembl population-specific LD queries once supported population identifiers are resolved.

## Sources
- FAAH German family LD study: https://doi.org/10.1186/1471-2350-11-2
- LDlink documentation: https://ldlink.nih.gov/help
- Ensembl pairwise LD API: https://rest.ensembl.org/documentation/info/ld_pairwise_get
- Ensembl LD API population endpoint: https://rest.ensembl.org/documentation/info/variation_populations
- GEO GSE208386: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE208386
- GEO MINiML specification: https://www.ncbi.nlm.nih.gov/geo/info/MINiML.html
- GEO download documentation: https://www.ncbi.nlm.nih.gov/geo/info/download.html
- GPR55 supplementary-file description: https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41467-026-78538-1/MediaObjects/41467_2026_78538_MOESM2_ESM.pdf
