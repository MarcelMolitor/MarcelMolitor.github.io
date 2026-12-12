# MOL-AGE-001 — GSE278449 / GSE278451 metadata and ECS panel audit

**Audit date:** 2026-12-12  
**Status:** GEO series metadata and primary-paper design cross-checked. No expression matrix has been downloaded or analyzed in this audit.

## 1. Sources and study context

Balak CD et al. (2026), *Lysosomal dysfunction drives a transcriptional and epigenetic signature characteristic of disease-associated microglia in neurodegenerative diseases*. Immunity 59(8):2142–2163.e8. DOI: 10.1016/j.immuni.2026.07.008; PMID 42546694; PMCID PMC13510288.

The model is Sgsh deficiency (MPS-IIIA) in mice. This is a lysosomal storage disease model, not an ECS perturbation model. It is suitable as a comparator for lysosomal-stress and disease-associated microglial programs, not as direct evidence for CB2, FAAH or GPR55 mechanisms.

## 2. GSE278449 — bulk RNA-seq

GEO series title: “Lysosomal dysfunction drives a transcriptional and epigenetic signature found in disease-associated microglia in neurodegenerative diseases [RNA-seq]”. Public since 2026-08-13. GEO reports 58 samples and two platforms (GPL19057 Illumina NextSeq 500; GPL21103 Illumina HiSeq 4000).

### Time-course sample mapping

The GEO sample titles and the primary-paper Figure 2C biological n values align:

| Age | Genotype | GEO sample titles | Biological n reported in paper |
|---|---|---|---:|
| 3 weeks | WT | GSM8546775–GSM8546777, WT_3wks_rep1–3 | 3 |
| 3 weeks | SgshKO | GSM8546778–GSM8546781, SgshKO_3wks_rep1–4 | 4 |
| 4 months | WT | GSM8546782–GSM8546783, WT_4mo_rep1–2 | 2 |
| 4 months | SgshKO | GSM8546784–GSM8546785, SgshKO_4mo_rep1–2 | 2 |
| 8 months | WT | GSM8546786–GSM8546789, WT_8mo_rep1–4 | 4 |
| 8 months | SgshKO | GSM8546790–GSM8546796, SgshKO_8mo_rep1–7 | 7 |

The paper's figure legend explicitly reports n=3,4,2,2,4,7 mice for the corresponding groups. This is stronger than inferring n from GEO file counts because the primary paper supplies the biological sample sizes. Still, retain GEO-to-animal metadata and sample mapping in the eventual analysis manifest.

### Additional samples and processed files

GSE278449 contains 58 samples overall, not only the 23 time-course samples above. Its overall design also includes RNA-seq after ASO-mediated knockdown experiments targeting Mitf, Tfeb and Tfe3 in WT or Mitf+Tfe3 in SgshKO. Do not mix these experimental arms with the age time course.

GEO lists these processed files:
- GSE278449_WT_SgshKO_rnaseq_tpm.txt.gz (2.0 MB)
- GSE278449_WT_rnaseq_aso_norm_batchcorr.csv.gz (1.3 MB)
- GSE278449_WT_rnaseq_aso_raw.csv.gz (535.4 KB)

The file names suggest TPM for the time-course matrix and separate ASO matrices. Verify headers, gene identifiers, values, missingness and transformations before use. Do not treat TPM as raw counts or feed it directly into a count-based DESeq2 model. The paper's Supplementary Table S1 contains TPM values and DESeq2 statistics; this does not prove that the public TPM file is the original count matrix used for DESeq2.

## 3. GSE278451 — scRNA-seq and snRNA-seq

GEO reports 10 samples, two platforms (GPL21103 Illumina HiSeq 4000 and GPL34328 Illumina NovaSeq X), public since 2026-08-13, and a 680.4 MB GSE278451_RAW.tar archive containing H5 matrices.

The ten GEO sample records form two separate assay blocks:

### Sorted CD45+ scRNA-seq, 4 months
- GSM8546855: WT rep1
- GSM8546856: WT rep2
- GSM8546857: SgshKO rep1
- GSM8546858: SgshKO rep2

The primary-paper Figure 2A legend reports n=2 mice/genotype for this scRNA-seq comparison.

### Cortex snRNA-seq, 6 months
- GSM8546859: WT rep1
- GSM8546860: WT rep2
- GSM8546861: heterozygous rep1
- GSM8546862: heterozygous rep2
- GSM8546863: SgshKO rep1
- GSM8546864: SgshKO rep2

The primary-paper Figure 1I legend reports n=2 mice/genotype for this snRNA-seq experiment.

GEO describes Cell Ranger v7.2.0 against mm10-2020-A and processed raw/filtered feature-barcode H5 matrices. The scRNA-seq analysis used Seurat v4.4.0; snRNA-seq used scRNAsequest. These are cell-level datasets with only two biological mice per genotype in the stated comparisons. Cells are not independent biological replicates. Any inferential comparison must respect mouse-level replication and the original analysis design; descriptive cell-state visualization is more defensible than treating thousands of cells as independent n.

## 4. ECS / lysosomal gene-panel coverage — planned audit, not yet measured

The following panel is proposed for a targeted feature-presence and expression audit once the matrices are inspected. Presence in a reference genome or assay annotation is not equivalent to detectable expression in the samples.

### Core ECS / lipid signaling
Cnr1, Cnr2, Gpr55, Gpr18, Gpr119, Faah, Mgll, Napepld, Dagla, Daglb, Abhd4, Abhd6, Abhd12, Pld1, Pld2, Ptgs2, Alox5, Alox12, Alox15.

### Microglial identity / immune context
Aif1, Cx3cr1, P2ry12, Tmem119, Sall1, LST1 (human symbol; mouse orthologue should be checked), Trem2, Tyrobp, Apoe, Csf1r, Itgam, Cd68, Clec7a, Gpnmb, Lgals3, Cst7.

### Lysosomal / MITF-TFE axis
Sgsh, Mitf, Tfeb, Tfe3, Atp6v1a, Atp6v1b2, Lamp1, Lamp2, Ctsb, Ctsd, Ctsl, Hexa, Hexb, Npc1, Npc2, Gba, Cln3, Vps11, Vps18.

### Inflammatory / TLR signaling
Tlr2, Tlr4, Myd88, Ticam1, Nfkb1, Rela, Tnf, Il1b, Il6, Ifit1, Isg15, Stat1, Irf7.

### Required feature audit outputs
For each accession and each assay:
1. exact gene/feature identifier and symbol mapping (mm10-2020-A);
2. whether each target exists in the feature table;
3. raw and filtered cell-matrix presence where applicable;
4. nonzero detection fraction and expression summaries per biological sample, not only pooled cells;
5. cell-type and genotype labels as supplied by GEO / paper;
6. missing features distinguished from present-but-undetected genes;
7. no imputation of absent features or missing samples.

Do not claim panel coverage until this is computed from the actual feature tables.

## 5. Current decisions

**GO**
- Download/inspect the small GSE278449 processed matrices and verify their exact schemas and transformations.
- Inspect GSE278451 sample-level metadata and H5 feature tables; 680.4 MB archive size is manageable but should be inspected before full raw SRA downloads.
- Build a sample-level manifest preserving assay, genotype, age, platform, GSM, BioSample, SRA and biological unit.
- Compute the ECS/lysosomal feature-presence matrix only after verifying the feature annotation.

**NO-GO**
- Do not combine ASO samples with the age time course.
- Do not use TPM as raw counts.
- Do not treat cells as biological replicates.
- Do not infer ECS mechanism from Sgsh deficiency alone.
- Do not call this an independent replication of MOL-ECS-001 / CB2 or the GSE208386 age-by-LPS study.
- Do not claim that the proposed gene panel is already covered or expressed before inspecting the matrices.

## 6. Sources

- Primary article, full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13510288/
- DOI: https://doi.org/10.1016/j.immuni.2026.07.008
- GEO GSE278449: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278449
- GEO GSE278451: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278451
- BioProject PRJNA1167281: https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1167281

**Audit conclusion:** the two GEO accessions provide a useful, well-defined lysosomal-microglia comparator with different strengths: GSE278449 has a bulk time-course with biological n=2–7 across groups; GSE278451 has sc/snRNA-seq with n=2 mice per genotype in each assay block. The next valid step is feature/matrix inspection, not biological interpretation of a new ECS effect.


## 7. Source-file and BioProject cross-check — 2026-12-12

A second check of the live GEO Series pages resolves two points that must be preserved in the analysis manifest:

- GSE278449 is linked by GEO to **BioProject PRJNA1167285** (not PRJNA1167281). GEO lists both the submitter-supplied TPM matrix (2.0 MB) and a separate file named `GSE278449_WT_SgshKO_rnaseq_raw.txt.gz` (1.6 MB), in addition to four ASO-specific matrices. The word “raw” in the filename is not sufficient to establish that the file contains integer gene-level counts suitable for DESeq2; inspect headers, identifiers, numeric values, library-size properties and the source paper's methods first.
- GSE278451 is linked by GEO to **BioProject PRJNA1167281**. Its 680.4 MB RAW tar contains H5 files; an individual GSM record (GSM8546855) confirms that the per-sample processed files are Cell Ranger raw and filtered feature-barcode count matrices, using mm10-2020-A. GEO states that Cell Ranger v7.2.0 was used. This confirms the H5 matrix type, but the gene-feature list and actual ECS-panel presence/detection have not yet been computed.

The two GEO series therefore have distinct BioProject accessions. Do not treat PRJNA1167281 and PRJNA1167285 as a single shared run namespace, and do not assume shared animal identities or cross-series replicate matching without explicit BioSample/animal provenance.

**Source check:** GEO GSE278449; GEO GSE278451; GEO GSM8546855.  
**Status:** source metadata cross-checked; no matrix bytes parsed, no gene expression statistics computed.


## 8. GEO supplementary inventory reconciliation — 2026-12-12

The live GSE278449 GEO Series page lists **six** supplementary matrices, not only the three mentioned in the earlier inventory subsection. The complete listing is:

| File | GEO-listed size | Intended arm / note |
|---|---:|---|
| `GSE278449_WT_SgshKO_rnaseq_raw.txt.gz` | 1.6 MB | WT/SgshKO time-course candidate matrix; “raw” label is unverified |
| `GSE278449_WT_SgshKO_rnaseq_tpm.txt.gz` | 2.0 MB | WT/SgshKO time-course TPM matrix |
| `GSE278449_WT_rnaseq_aso_raw.csv.gz` | 535.4 KB | WT ASO arm, raw-labelled matrix |
| `GSE278449_WT_rnaseq_aso_norm_batchcorr.csv.gz` | 1.3 MB | WT ASO arm, normalized/batch-corrected matrix |
| `GSE278449_SgshKO_rnaseq_aso_raw.csv.gz` | 468.3 KB | SgshKO ASO arm, raw-labelled matrix |
| `GSE278449_SgshKO_rnaseq_aso_norm_batchcorr.csv.gz` | 1.1 MB | SgshKO ASO arm, normalized/batch-corrected matrix |

This corrects the incomplete three-file list in Section 2. File naming and GEO's inventory do not establish numerical scale, integer counts, normalization, batch correction provenance, or suitability for a particular statistical model. Those require parsing the actual files and matching columns to GSM/BioSample metadata.

**Sample-count reconciliation:** GSE278449 has 58 GEO samples overall. The six age/genotype groups in the time-course account for 22 samples (3 + 4 + 2 + 2 + 4 + 7); the remaining samples belong to additional ASO and other study arms. Do not describe the time-course as 23 samples.

**GSE278451 design reconciliation:** the ten GEO samples are four sorted CD45+ scRNA-seq libraries at 4 months (WT n=2, SgshKO n=2) and six cortex snRNA-seq libraries at 6 months (WT n=2, Het n=2, SgshKO n=2). The assay blocks are distinct and must not be pooled as though they were one matched experiment.

**Source:** live GEO Series records GSE278449 and GSE278451, plus GSM8546859 sample processing record.  
**Analysis boundary:** this is a source inventory/design correction only. No supplementary matrix was downloaded or parsed; no gene-panel coverage or expression statistic has been computed.


## 9. Reproducible matrix-audit utility added — 2026-12-12

A standard-library-only Python utility and run instructions have been added:

- [`tools/audit_geo_matrices.py`](https://github.com/MarcelMolitor/MarcelMolitor.github.io/blob/main/research/mol-age-001/tools/audit_geo_matrices.py)
- [`tools/README.md`](https://github.com/MarcelMolitor/MarcelMolitor.github.io/blob/main/research/mol-age-001/tools/README.md)

The utility is deliberately bounded to the two small WT/SgshKO time-course matrices (raw-labelled and TPM). It downloads and caches those files, then reports matrix dimensions, delimiter/header, row-width consistency, first-column identifier duplication, numeric range/integer-like fraction, and exact first-column matches against prespecified ECS, microglia/immune, and lysosome/autophagy gene panels.

**Important status:** the utility has been committed but has not been executed against the GEO files in this session. No matrix has yet been parsed, and no feature-coverage or expression result is claimed. A zero first-column gene match would remain inconclusive if the matrix uses Ensembl IDs or stores symbols in another column. The raw-labelled file is not certified as integer counts by its filename or by integer-like values alone.
