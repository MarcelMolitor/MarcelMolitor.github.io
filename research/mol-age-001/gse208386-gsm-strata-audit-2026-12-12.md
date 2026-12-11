# GSE208386 — GEO sample-stratum audit

- Checked: 2026-12-12
- Project: MOL-AGE-001
- Scope: metadata-only enumeration of GEO GSM titles exposed on the public GSE208386 accession page, with a follow-up check of individual GSM records.
- Evidence stage: dataset discovery / feasibility; not an expression result.

## Source

NCBI GEO Series GSE208386: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE208386  
Primary article: Li et al., Nature Aging (2023), DOI 10.1038/s43587-023-00479-x, PMID 37697166.  
GEO identifies 64 samples, Mus musculus, GPL23479 (BGISEQ-500), purified microglia from female and male mouse brains, ages 3–24 months.

## Enumerated GSM strata

Counts below are counts of GEO sample records (GSMs), not verified independent animals.

| Treatment | Sex | Age (months) | GSM count |
|---|---|---:|---:|
| PBS | Female | 3 | 4 |
| PBS | Female | 6 | 2 |
| PBS | Female | 9 | 3 |
| PBS | Female | 12 | 4 |
| PBS | Female | 14 | 5 |
| PBS | Female | 16 | 5 |
| PBS | Female | 24 | 3 |
| PBS | Male | 3 | 4 |
| PBS | Male | 6 | 4 |
| PBS | Male | 9 | 4 |
| PBS | Male | 12 | 2 |
| PBS | Male | 16 | 4 |
| PBS | Male | 19 | 5 |
| PBS | Male | 24 | 4 |
| LPS | Female | 3 | 3 |
| LPS | Female | 14 | 5 |
| LPS | Female | 24 | 3 |

Arithmetic check: PBS female 26 + PBS male 27 + LPS female 11 = 64 GSM records. No male LPS samples are listed on the accession page.

## Follow-up: individual GSM metadata spot-check

Two LPS records were opened individually to test whether GEO's title-level replicate labels and sample-level identifiers could be treated as interchangeable.

| GEO record | Title label | GEO Description field | BioSample | SRA experiment |
|---|---|---|---|---|
| GSM6342193 | female, LPS, 3 month, rep1 | F_03_LPS_2 | SAMN29795073 | SRX16315328 |
| GSM6342196 | female, LPS, 14 month, rep1 | F_14_LPS_1 | SAMN29795070 | SRX16315331 |

Both records are individually linked to BioSample and SRA experiment accessions. The internal Description strings are not identical to the title-level replicate label: the 3-month sample is titled rep1 but described as F_03_LPS_2; the 14-month sample is titled rep1 and described as F_14_LPS_1. This demonstrates that the display label rep1 is not a globally unique sample key and should not be used alone for provenance mapping. It does **not** establish whether each BioSample corresponds to a unique animal or whether any pooling/repeated measures occurred.

Individual GEO records also state that reads were filtered with SOAPnuke, mapped with HISAT2, quantified with RSEM, and batch-effect corrected with sva; the supplementary CSV is described as containing counts values for each sample. Because the series-level filename contains "after_combatseq", the precise relationship between the sample-level processing description and the series supplementary matrix still needs inspection. Do not assume the CSV contains raw integer counts.

Sources:
- GSM6342193: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM6342193
- GSM6342196: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM6342196

## Design implications

1. The PBS age series is unbalanced across sex and age; female PBS has no 19-month stratum, while male PBS has no 14-month stratum. A pooled-sex age contrast would risk confounding age with sex/composition. The primary article reports sex-related differences, so sex must be handled explicitly in any separately approved analysis.
2. LPS samples occur only in females at 3, 14 and 24 months. Treatment is therefore not crossed with sex, and LPS does not provide a complete age-by-sex-by-treatment factorial design. Do not interpret a treatment coefficient as sex-independent.
3. GEO labels each record rep1, rep2, etc.; this is not proof that each GSM is a distinct animal. Animal IDs, repeated measures and sample pooling remain unverified. The two spot-checked records show that GSM, BioSample, SRA experiment and title-level replicate labels must be mapped explicitly.
4. GEO lists the supplementary file GSE208386_all_bulk_RNAseq_data_after_combatseq_20220630.csv.gz (411.1 KB). Its name indicates ComBat-seq processing; it must not be presumed to be raw integer counts suitable for a raw-count likelihood model. Inspect file contents, scale, processing and annotation before choosing any statistical method.
5. Raw sequencing data are linked through SRA/BioProject PRJNA859785 (64 SRA experiments; GEO-linked BioProject reports 0.26 TB). A full raw-read download is not justified until animal-level provenance and the intended bulk analysis plan are resolved.

## Result and limitations

This audit establishes the displayed GSM stratum counts, reveals structural imbalance in the public sample listing, and spot-checks two individual GSM-to-BioSample/SRA links. It does not establish biological replicate counts, sample-to-animal mapping, batch, region consistency, raw-count availability, gene coverage for Cnr1, Cnr2, Dagla, Daglb, Napepld, Faah, Mgll, Abhd6 and Abhd12, or any gene-expression effect. No age model, differential-expression test, pseudobulk, p-value, confidence interval or FDR was run.

The GEO accession page and individual GSM records are the sources for the enumeration and metadata spot-check. No data matrix or raw sequencing file was downloaded in this audit; consequently no file checksum is claimed. GEO's sample listing is metadata evidence, not proof of cohort independence from any other study.

## Decision

**Continue only with bounded provenance/metadata retrieval; no-go for inferential bulk modeling.** Next decisive check: retrieve the family SOFT/MINiML or SRA run metadata and supplementary CSV, determine GSM-to-BioSample/SRA-run mapping and whether biological animals are unique, inspect matrix scale and annotation, and compute SHA-256 checksums. Bulk-specific modeling still requires prospective protocol coverage. The fixed nine-gene panel is unchanged.

## Rights and status

Technical working note only; no protocol amendment, external contact, deposit, website change or research-result announcement. Third-party GEO/SRA data terms must be checked separately; no blanket CC BY 4.0 assumption.


## Addendum — matched-age female LPS comparison (2026-12-12)

### New design observation from the complete GEO sample listing
The public GSE208386 listing contains 64 samples. Its female PBS and female LPS samples share three ages: 3, 14 and 24 months. The age-matched cells are:

| Age | Female PBS | Female LPS |
|---|---:|---:|
| 3 months | 4 (GSM6342140–GSM6342143) | 3 (GSM6342193–GSM6342195) |
| 14 months | 5 (GSM6342153–GSM6342157) | 5 (GSM6342196–GSM6342200) |
| 24 months | 3 (GSM6342163–GSM6342165) | 3 (GSM6342201–GSM6342203) |
| **Total** | **12** | **11** |

The GEO listing shows no male LPS samples. The dataset therefore does not support a male LPS treatment effect or a sex-by-treatment interaction. It does, however, provide a potentially analyzable **female-only, age-matched LPS-versus-PBS subset** at 3, 14 and 24 months.

### Revised feasibility decision
- **Conditional GO:** evaluate a female-only LPS-versus-PBS contrast within the three shared ages, once biological-unit provenance, batch structure, count matrix scale, gene annotation and treatment protocol are verified.
- **NO-GO:** pooled male/female treatment inference, sex-independent LPS claims, or sex-by-treatment interaction. Male samples are PBS-only.
- **NO-GO for a simple age-wide LPS claim:** LPS exists only at the three shared female ages; it cannot be extrapolated to all ages in the series.

A candidate design, only if the metadata support it, is a female-only model with age as a categorical factor and treatment plus age-by-treatment interaction. Batch may be included only if it is independently estimable and not confounded with age/treatment. Given 23 total samples and small cells (n=3–5), interaction estimates will be low-powered and should be treated as exploratory. No design formula should be finalized before the provenance and matrix audits.

### Remaining blockers
1. The GEO sample labels such as rep1 do not prove independent animals or clarify pooling.
2. The series supplementary matrix filename includes after_combatseq; inspect the actual file, scale, integer/count properties, annotation and processing before selecting a differential-expression model. Do not blindly apply a second batch correction.
3. Retrieve per-sample SRA run metadata and link each GSM to BioSample and run(s).
4. Confirm LPS dose, route, exposure interval and sample collection timing from the primary methods/SOFT records.
5. Check whether each biological unit is independent and whether there are hidden covariates or technical batches.

### Interpretation boundary
This is a **design-feasibility refinement**, not a gene-expression result. No expression values, Cnr2/Gpr55 effect, p-value, FDR or differential-expression model was calculated. The fixed nine-gene panel remains unchanged.


## Addendum — companion single-cell and ATAC-seq datasets (2026-12-12)

### A. Single-cell RNA-seq: GSE207932
The same publication links a companion GEO series, **GSE207932**, with six female microglia samples: one GEO sample each for PBS and LPS at 3, 14 and 24 months (GSM6323469–GSM6323474). GEO describes PBS or LPS administration for 1.5 hours before microglia purification. The processed data are deposited as 10x-style MTX/TSV files; one example sample record describes Cell Ranger v2.1.0, aggregation with CellRanger aggr without subsampling normalization, and Seurat v3.2.0 processing.

**Use:** a cell-state and cell-composition exploration layer to contextualize the female age-matched bulk RNA-seq comparison. The six GEO samples are not six biological replicates per condition; cell counts within a library must not be treated as independent animal replicates. The sample-level biological replication / pooling structure must be checked before inferential comparisons.

### B. ATAC-seq: GSE208346
The companion **GSE208346** series contains 12 female microglia ATAC-seq samples, with two GEO samples per age-treatment cell:
- 3 months: LPS GSM6341632–1633; PBS GSM6341634–1635.
- 14 months: LPS GSM6341636–1637; PBS GSM6341638–1639.
- 24 months: LPS GSM6341640–1641; PBS GSM6341642–1643.

GEO reports PBS or LPS administration for 1.5 hours. Processed data are bigWig and narrowPeak files; the sample record describes an Rsubread peak-count matrix, DESeq2 for differential accessibility, and mm10 annotation. The full supplementary archive is approximately 3.9 GB. The public series listing indicates two samples per age-treatment cell; this is a small replication base and does not establish that the same animals were used in bulk RNA-seq.

**Use:** an orthogonal chromatin-accessibility layer. Candidate regions near Cnr2, Gpr55 and the fixed nine-gene panel can be inspected, but peak overlap or motif enrichment is not by itself evidence of causal regulation or receptor activity.

### C. Cross-assay design and interpretation
These three accessions provide a potentially valuable multi-assay resource:
- GSE208386: female bulk RNA-seq has 12 PBS and 11 LPS samples at the three shared ages.
- GSE207932: female single-cell RNA-seq has six GEO sample libraries, one per age-treatment cell.
- GSE208346: female ATAC-seq has 12 GEO sample libraries, two per age-treatment cell.

All three belong to the same publication, but matching publication, ages and treatments does **not** prove that the assays used the same animals or biological pools. Do not call this matched multi-omics at the animal level unless BioSample, animal IDs and methods establish that link.

### D. Revised research opportunity
A defensible staged design is:
1. Bulk RNA-seq: after verifying biological-unit provenance and matrix scale, assess the female age-matched LPS/PBS contrast.
2. scRNA-seq: characterize cell-state composition and candidate gene expression descriptively, preserving sample/library as the biological unit.
3. ATAC-seq: inspect accessibility at candidate loci and published differential peaks, retaining the low n=2-per-cell limitation.
4. Integrate only at the level of concordant age-treatment patterns or genomic regions unless animal-level matching is documented.

### Boundary
This is a public-data resource/design discovery, not a new biological result. No expression counts, single-cell differential-expression tests, peak-level statistics, gene-set enrichment or cross-assay correlation were calculated in this checkpoint. The nine-gene panel is unchanged.


## Addendum — replication-aware design limits and ATAC processing details (2026-12-12)

### GSE207932 single-cell RNA-seq: inferential limit
The GEO series contains exactly six GSM libraries: one library for each of the six female age-by-treatment cells (3/14/24 months × PBS/LPS). The sample-level record GSM6323474 confirms 10x Chromium Single Cell 3' v2, Cell Ranger v2.1.0, aggregation using CellRanger aggr without subsampling normalization, and downstream Seurat v3.2.0. It also links one BioSample (SAMN29634838) and one SRA experiment (SRX16119367) for that GSM.

**Design consequence:** with one library per age-treatment cell, there is no biological replication within a cell in the public processed scRNA-seq design. Thousands of cells do not replace independent animals/libraries. Cell-level differential-expression tests treating cells as independent would be pseudoreplication. Use this dataset for descriptive cell-state annotation, marker patterns, and exploratory visualization; do not make confirmatory treatment-effect claims or conventional replicated differential-expression claims from the six libraries alone.

### GSE208346 ATAC-seq: processing chain clarified
The detailed GEO sample record GSM6341642 confirms:
- frozen tissue nuclei preparation; 50,000 nuclei entered the ATAC reaction;
- BGISEQ-500 sequencing;
- adapter trimming with Cutadapt 2.8;
- alignment to mm10 with Bowtie2 2.4.1;
- duplicate removal with samtools markdup; mitochondrial and ENCODE blacklist filtering; peak calling with Genrich;
- coverage visualization with deepTools 3.5.1;
- peak-count matrix generation with Rsubread 2.0.1;
- differential accessibility analysis with DESeq2 and region annotation with ChIPseeker using mm10 / org.Mm.eg.db;
- deposited processed sample files are bigWig and narrowPeak.

The series design has two GEO libraries per age-treatment cell (n=2). This is a small replication base: it can support a cautious exploratory reanalysis if independent biological units and sample metadata are confirmed, but effect estimates and dispersion are fragile. Do not treat peaks, genomic bins or reads as independent biological replicates.

### Cross-assay design consequence
- Bulk GSE208386: potentially strongest sample-level treatment design in the shared-age female subset (12 PBS, 11 LPS), conditional on unit provenance and matrix audit.
- scRNA GSE207932: descriptive single-cell context; n=1 library per cell.
- ATAC GSE208346: exploratory orthogonal chromatin evidence; n=2 libraries per cell.

No animal-level cross-assay pairing has been established. A defensible integration should compare patterns at the age-treatment group level and explicitly label the unequal replication, not merge cells, peaks or samples as if matched.

### Boundary
These are design and provenance findings from GEO sample/series records. No raw FASTQ, count matrix, peak count matrix, differential expression or differential accessibility was reanalyzed in this update.


## Correction addendum — distinguish GEO libraries from biological replicates (2026-12-12)

This correction supersedes the earlier inference that six scRNA-seq GSM records imply n=1 biological replicate per age-treatment cell.

### scRNA-seq: reporting summary states five mice per group
The Nature reporting summary states: **for scRNA-seq (except the separate 3xDR-versus-control brain-cell experiment), each group contains five biological replicates (mice)**. This applies to the microglia scRNA-seq experiment associated with GSE207932. However, the GEO series contains six GSM records—one per age-treatment cell—and the sample records alone do not show how the five mice per group map to the deposited library (e.g. pooled input, multiplexing, or another aggregation scheme).

**Correct interpretation:** the study reports five biological mice per group, but the public GEO sample/library representation does not yet expose five separately identifiable sample-level replicates per cell. Do not claim n=1 mouse per cell, and do not assume that individual mouse identities or replicate-level matrices are recoverable from the six GSMs. Before pseudobulk or differential-expression reanalysis, resolve the five-mouse-to-library mapping from the methods, raw SRA metadata and any sample/library design files. If mice were pooled into one library per cell, individual-mouse variance cannot be reconstructed from that pooled library. Cell-level tests still cannot be used as a substitute for biological replication.

### ATAC-seq: two pooled libraries, not two individual mice
The article explicitly states that microglia from **five mice were pooled into two ATAC-seq libraries**, with **2–3 mice per library**. Thus GEO's two libraries per age-treatment cell represent two pooled biological samples, not two single-animal replicates. This supports an exploratory library-level comparison, but animal-level variance is not estimable from the pooled material and the effective independent unit is the pool/library.

### LPS timing: distinguish the article from GEO wording
The article methods report systemic LPS at **0.5 mg/kg intraperitoneally** and euthanasia **2 hours after administration**. The GSE208346 GEO series overview describes PBS/LPS administration for **1.5 hours**. These descriptions are not identical; retain both source statements and resolve the exact interval used for each assay from the detailed protocol rather than silently harmonizing them.

### Bulk RNA-seq replication
The article's Fig. 4 reports n=3–5 mice for the female age-matched LPS/PBS bulk comparison. The exact GEO sample counts in the shared-age subset (PBS 4/5/3; LPS 3/5/3 at 3/14/24 months) align with that scale, but animal identity and any pooling must still be confirmed per GSM/BioSample/SRA record.

### Updated assay interpretation
- **Bulk:** strongest candidate for sample-level inference, subject to count-matrix scale, sample provenance and batch audit.
- **scRNA:** five biological mice per group are reported in the paper, but the public GEO six-library structure does not yet reveal replicate-level identities; resolve before inferential reanalysis.
- **ATAC:** two pooled libraries per group/cell, each representing 2–3 mice; exploratory pool-level evidence only.

No new expression or accessibility reanalysis was performed in this correction.
