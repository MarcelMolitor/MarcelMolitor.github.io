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


## Addendum — source-locator and endpoint verification (2026-12-12)

### Track A — FAAH population-specific LD endpoint check
- Rechecked the current Ensembl REST documentation. The pairwise endpoint accepts two rsIDs and an optional population_name; Ensembl separately exposes the LD-capable population list. The API documentation gives the query contract but does not itself provide the requested rs324420–rs2295632 values.
- Direct retrieval of the live endpoint through the available web reader failed, so **no EUR/AFR/AMR/EAS/SAS LD values were obtained**. This is a tooling/access limitation, not evidence that the variants are absent or in low LD.
- Next: query Ensembl using a direct HTTP client or LDlink in a session that can access the API; retain request URL, response body, timestamp, panel and population labels as provenance.

### Track B — GSE208386 design source recheck
- The live GEO Series record independently confirms the series title, mouse microglia, BGISEQ-500 platform, 64 samples, PRJNA859785, the processed ComBat-seq CSV, and the availability of SOFT, MINiML, Series Matrix and SRA Run Selector downloads.
- The sample-title listing itself confirms that the LPS series is female-only and includes three age strata (3, 14 and 24 months); PBS controls include both sexes and a broader but uneven age grid. The record's title-level rep labels remain insufficient to prove animal-level independence.
- Direct access to the MINiML archive was not available through the current retrieval path; no claim is made that the full XML metadata were parsed.

### Track C — GPR55 official supplementary package locator verified
- The PMC full-text record for the 2026 Nature Communications paper explicitly lists Supplementary Data 4 as 41467_2026_78538_MOESM6_ESM.xlsx and Source Data as 41467_2026_78538_MOESM10_ESM.xlsx.
- The official supplementary-file description identifies Data 4 as the HDX-MS data table for GPR55 and Gγ₂–Gα₁₃ peptides. It separately identifies Data 1 as GPR55 glycopeptide MS/MS spectra, Data 2 as receptor HDX plots, and Data 3 as Gγ₂–Gα₁₃ HDX plots.
- The PMC record therefore establishes that the numerical workbook is part of the article's supplementary package. However, the workbook bytes could not be retrieved through the current web reader; **no numerical peptide-level reanalysis has yet been performed**.
- The article methods specify six labeling time points (30, 100, 1,000, 10,000, 28,800 and 43,200 s), quadruplicate measurements, manual curation of peptide isotope profiles and 66% deuterium recovery correction. These details guide the planned parsing but do not replace inspection of the workbook itself.

### Current checkpoint decision
No new biological discovery or independent statistical result is claimed in this addendum. The work advanced source verification and narrowed the exact acquisition targets. The next decisive step is to obtain the original files in a direct-download-capable environment, checksum them, inspect their structure, and then perform reproducible analyses.


## Addendum 2 — HDX-MS analysis specification and GEO acquisition route (2026-12-12)

### GPR55 — methods detail verified against the article record
The published article states that:
- The HDX summary tables are Supplementary Tables 9 and 10; the underlying HDX tables are Supplementary Data 4.
- Peptide isotope profiles were manually inspected and curated after automated processing with HDExaminer v3.4.2.
- Back-exchange correction used an estimated 66% deuterium recovery based on maximally labeled model peptides.
- Between-construct uptake differences were assessed using 99% confidence intervals, software-generated volcano plots with p<0.01 significance limits, and delta-number-of-deuteriums values based on replicate variance using Welch's unequal-variances t-test.
- The article describes replicate measurements, but the independent biological replicate status of the HDX quadruplicates must not be assumed. The functional assays separately report at least three independent biological experiments; that statement must not be transferred to HDX-MS.
- The six time points and 66% correction remain article-method facts, not values recalculated by MOLITOR Research.

**Analysis plan refined:** first reproduce the article's reported peptide-level contrasts from Supplementary Data 4, including exact condition labels, peptide sequences, residue ranges, timepoints, missing observations, uptake units, confidence intervals and delta #D. Then independently test robustness to missingness and peptide coverage. Do not treat the article's 99% CI / p<0.01 threshold as a biological-replicate validation.

### GSE208386 — acquisition details
The GEO Series page confirms direct family downloads in SOFT and MINiML formats, Series Matrix and SRA Run Selector access, as well as a processed 411.1 KB CSV. NCBI's programmatic GEO access guide documents the standard series-family paths for SOFT and MINiML archives.
- Series family SOFT path pattern: `https://ftp.ncbi.nlm.nih.gov/geo/series/GSEnnn/GSE208nnn/soft/GSE208386_family.soft.gz`
- Series family MINiML path pattern: `https://ftp.ncbi.nlm.nih.gov/geo/series/GSEnnn/GSE208nnn/miniml/GSE208386_family.xml.tgz`
- Supplementary directory pattern: `https://ftp.ncbi.nlm.nih.gov/geo/series/GSEnnn/GSE208nnn/suppl/`

The web retrieval path did not expose the binary files in this session. These are documented acquisition paths, not confirmation that the files were downloaded. The next local acquisition should fetch the compact SOFT/MINiML metadata first, verify checksums, and parse all 64 records before considering the expression matrix.

### FAAH — LD method boundary
Ensembl's documented pairwise LD endpoint accepts rsIDs and an optional population_name; its population catalogue endpoint identifies populations with LD data. The documentation provides the API contract, not the pairwise results for rs324420 and rs2295632. No LD value is added in this checkpoint.

### Status
This addendum improves the reproducibility specification and acquisition plan. It does not report a new biological result, new statistical test, downloaded source workbook, or independent replication.


## Addendum 3 — GPR55 residue-level HDX exception (2026-12-12)

A focused re-read of the main article identified a specific local exception to the inactive construct's overall lower flexibility:
- Peptide F276–C281 (7.41–7.46), containing N278, showed markedly increased deuterium uptake in the inactive-state-stabilized construct relative to all other samples.
- The authors connect this to the structural model: N278 (7.43) forms a hydrogen bond with Y101 (3.32) in the active state, creating a lid over the peptide. In the inactive state the interaction is absent and ECL2 is displaced, potentially increasing extracellular solvent exposure.
- This is a reported qualitative HDX observation plus the authors' structural interpretation. No numerical uptake values were extracted in this checkpoint.

**New candidate question:** MOL-GPR55-005 — Is solvent exposure of F276–C281/N278 coupled to the Y101–N278 interaction and ECL2 position across ligand conditions? This remains unvalidated and requires peptide-level extraction from Supplementary Data 4 and structure-aware comparison.

**Interpretation consequence:** Do not summarize the inactive construct as uniformly protected. Its global low-flexibility pattern coexists with a locally more exposed extracellular peptide.

The detailed note is in `research/gpr55/gpr55-hdx-ms-cross-condition-analysis-2026-12-12.md`. No new biological discovery or independent statistical test is claimed.


## Addendum 4 — FAAH population-specific LD checkpoint (2026-12-12)

The current Ensembl REST documentation verifies:
- a population-list endpoint filtered to populations with LD data;
- a pairwise LD endpoint accepting two variant IDs and an optional population name;
- returned pairwise fields include population name, variant IDs, r² and D′.

The live API endpoints could not be retrieved through the current access route during this sprint. **No new LD number has been measured.** The previously published rs324420–rs2295632 r²=0.69 remains restricted to the German childhood-obesity family cohort described in the literature; it must not be generalized to other ancestry panels or metabolomics cohorts.

Next step: retrieve the current LD-capable population identifiers, execute and archive population-specific pairwise queries, normalize variant/build metadata, and keep reference-panel estimates distinct from study-cohort LD. A high reference-panel r² is not proof of cohort-specific LD or causality.


## Addendum 5 — GSE208386 has a narrow female-only LPS comparison window (2026-12-12)

The complete GEO sample listing reveals a useful refinement to the earlier feasibility assessment:

| Age | Female PBS | Female LPS |
|---|---:|---:|
| 3 months | 4 | 3 |
| 14 months | 5 | 5 |
| 24 months | 3 | 3 |
| **Total** | **12** | **11** |

These cells correspond to GSM6342140–2143, GSM6342153–2157, GSM6342163–2165 (female PBS) and GSM6342193–2195, GSM6342196–2200, GSM6342201–2203 (female LPS). The public series listing contains no male LPS samples.

**Revised decision:** conditional feasibility for a female-only, age-matched LPS-versus-PBS analysis at 3, 14 and 24 months, after checking unique biological units, batch, treatment protocol, matrix scale and annotation. No male treatment effect or sex-by-treatment interaction can be estimated from this dataset. A categorical age-by-treatment interaction is potentially specifiable but likely low-powered with n=3–5 per cell; it remains exploratory. The matrix filename indicates prior ComBat-seq processing, so its scale and provenance must be inspected before any model or additional batch correction.

No expression analysis or gene-level result was produced. This is a sample-design discovery, not a biological discovery. Details and sample accession ranges are in research/mol-age-001/gse208386-gsm-strata-audit-2026-12-12.md.


## Addendum 6 — expand MOL-AGE-001 into a three-assay resource map (2026-12-12)

A search of the source publication's data availability statement identified two companion GEO series in addition to GSE208386:

- **GSE207932 (single-cell RNA-seq):** six female microglia libraries, one PBS and one LPS sample at each of 3, 14 and 24 months; PBS/LPS exposure reported as 1.5 hours. Processed MTX/TSV data. Cell counts are not biological replicates; sample-level replication and pooling need verification.
- **GSE208346 (ATAC-seq):** 12 female microglia libraries, two per age-treatment cell at 3, 14 and 24 months; 1.5-hour PBS/LPS exposure. Processed bigWig/narrowPeak data, mm10; GEO describes Rsubread peak-count matrix and DESeq2 differential accessibility. The supplementary archive is ~3.9 GB.
- **GSE208386 (bulk RNA-seq):** 23 female samples in the shared-age subset (12 PBS, 11 LPS), subject to provenance and matrix-scale audit.

These series are from the same publication but animal-level matching across assays is not established by shared paper, age or treatment. The resource therefore supports staged, cautiously integrated analysis—not a claim of matched multi-omics.

**Priority:** verify biological units/pooling and sample-level metadata; then use bulk for the primary age-matched treatment contrast, scRNA-seq for descriptive cell-state context, and ATAC-seq for orthogonal locus accessibility. No new biological result or cross-assay test is claimed.


## Addendum 7 — MOL-AGE assay-level replication and processing audit (2026-12-12)

A detailed review of GEO sample records sharpens the analysis plan:

- **GSE207932 scRNA-seq:** exactly one GSM/library per female age-treatment cell (3, 14, 24 months × PBS/LPS). GSM6323474 documents 10x Chromium 3' v2, Cell Ranger 2.1.0, CellRanger aggr without subsampling normalization, Seurat 3.2.0, and a single BioSample/SRA experiment. Thus n=1 library per cell: use for descriptive cell states/markers only; cell-level tests cannot substitute for biological replication and would risk pseudoreplication.
- **GSE208346 ATAC-seq:** two GSM libraries per age-treatment cell. Detailed GSM6341642 processing: Cutadapt 2.8 → Bowtie2 2.4.1/mm10 → samtools markdup and mitochondrial/blacklist filtering → Genrich peaks → deepTools coverage → Rsubread peak counts → DESeq2; ChIPseeker annotation. This is exploratory n=2/cell, with fragile dispersion/effect estimates.
- **GSE208386 bulk:** the 23-sample female shared-age subset (12 PBS, 11 LPS) remains the strongest potential inferential branch, subject to unique biological units, batch and matrix-scale audit.

Cross-assay animal-level matching is not established. Do not use cells, peaks, reads or genomic bins as independent biological replicates. No expression or accessibility reanalysis has been performed; this is a design refinement, not a biological discovery.


## Correction addendum — MOL-AGE biological replication (2026-12-12)

The previous sprint note inferred n=1 biological replicate per scRNA age-treatment cell from the six GEO GSM records. That inference was too strong and is corrected here.

- The Nature reporting summary states **five biological mice per group** for scRNA-seq (excluding the separate 3xDR/control brain-cell experiment). GSE207932 nevertheless exposes six GSM/library records, one per age-treatment cell. The mapping of five mice to each deposited library is unresolved from the GEO records alone. Do not call this n=1 mouse per cell; do not assume five separately analyzable sample-level libraries either. Resolve pooling/multiplexing and mouse-to-library provenance before inferential reanalysis.
- For ATAC-seq, the article explicitly states five mice were pooled into two libraries (2–3 mice per library). Thus n=2 libraries means two pooled biological samples, not two individual mice; pool-level analysis is exploratory and cannot recover individual-animal variance.
- The article methods specify LPS 0.5 mg/kg i.p. and euthanasia 2 h after administration. The GSE208346 series overview uses 1.5 h wording. Preserve this source discrepancy until the assay-specific protocol resolves it.
- Bulk Fig. 4 reports n=3–5 mice in the age-matched female LPS/PBS comparison; GEO GSM counts align with this range, but BioSample/SRA and methods must still confirm sample-level identity and pooling.

**Updated decision:** bulk remains the primary inferential candidate after matrix/provenance checks; scRNA has five mice/group reported by the article but unresolved GEO library representation; ATAC has two pooled libraries per cell and remains exploratory. No new expression or accessibility analysis was performed.
