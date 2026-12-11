# MOL-AGE-001 — GSE208386 validation protocol record

Protocol record v1.0 | 2026-12-12  
Status: **in progress — blocked before inferential analysis**  
Scope: metadata, sample provenance and feasibility for the female age-matched bulk RNA-seq comparison. This is a working validation record, not a completed analysis or an independent replication.

## 1. Research question

Does the microglial response to LPS differ across age in female mice, and do the pre-specified ECS-related candidate genes or lysosomal/immune programmes follow that pattern?

The candidate model is exploratory until biological units, matrix scale, annotation and batch structure are verified. No expression effect is claimed in this record.

## 2. Source identity

- GEO series: GSE208386
- Organism: *Mus musculus*
- Platform: GPL23479 / BGISEQ-500
- Primary publication: Li et al., *Nature Aging* (2023), DOI: 10.1038/s43587-023-00479-x; PMID: 37697166
- GEO-linked BioProject: PRJNA859785
- Scope of current audit: GEO sample records and two individual GSM metadata spot-checks; no expression matrix or FASTQ was downloaded in this audit.
- Companion resources: GSE207932 (scRNA-seq) and GSE208346 (ATAC-seq); animal-level matching across assays is not established.

## 3. Design and experimental units

### Bulk RNA-seq age-matched female subset

| Age | Female PBS GSMs | Female LPS GSMs |
|---|---:|---:|
| 3 months | 4 | 3 |
| 14 months | 5 | 5 |
| 24 months | 3 | 3 |
| **Total** | **12** | **11** |

These are counts of GEO sample records. The publication reports n=3–5 mice for the female age-matched bulk comparison. The exact mapping of each GSM to an individual mouse, any pooling, and any repeated-measures structure still require confirmation.

No male LPS samples are listed in GSE208386. A male LPS effect, pooled-sex treatment effect, or sex-by-treatment interaction is not estimable from this series design.

### Companion scRNA-seq

GSE207932 contains six GEO library records, one per female age-treatment cell. The publication reporting summary states five biological mice per group for the microglia scRNA-seq experiment. The mapping of those mice to the six GEO libraries (including possible pooling or multiplexing) is unresolved. Do not equate one GSM with one mouse, and do not treat cells as independent biological replicates.

### Companion ATAC-seq

GSE208346 contains two libraries per age-treatment cell. The publication states that microglia from five mice were pooled into two ATAC-seq libraries, with 2–3 mice per library. The independent analysis unit is therefore the pool/library, not each mouse. Animal-level variance cannot be reconstructed from pooled material.

## 4. Data provenance and quality audit

| Check | Current evidence | Status |
|---|---|---|
| GEO accession and 64 GSM records | Series listing enumerated | Complete for listing |
| GSM-to-BioSample/SRA mapping | Two LPS GSMs spot-checked | Partial |
| GSM-to-individual-mouse mapping | Not established | Blocked |
| Pooling / repeated measures | Bulk unresolved; scRNA mapping unresolved; ATAC pooling reported | Partial |
| Bulk matrix contents and scale | Supplementary CSV identified by filename only | Blocked |
| Gene annotation and genome build | Not yet inspected in the matrix | Blocked |
| Batch structure and estimability | GEO descriptions mention sva; exact matrix processing unresolved | Blocked |
| Raw FASTQ provenance/checksums | No raw files downloaded | Not started |
| Fixed nine-gene panel coverage | Not rechecked in current matrix | Pending |

GEO supplementary file identified: `GSE208386_all_bulk_RNAseq_data_after_combatseq_20220630.csv.gz` (reported size 411.1 KB). Its filename suggests ComBat-seq processing, but the actual matrix scale, integer properties, processing steps and annotation have not been inspected. Do not assume it is raw integer counts or apply a second batch correction without evidence.

Two spot-checked records:
- GSM6342193 → BioSample SAMN29795073 → SRA experiment SRX16315328.
- GSM6342196 → BioSample SAMN29795070 → SRA experiment SRX16315331.

The title-level replicate label is not a unique provenance key. These two records do not establish unique animal identity or pooling.

## 5. Planned analysis — not yet executed

Only after the provenance and matrix gates pass:

- Restrict primary bulk comparison to females at the three shared ages.
- Treat age as a categorical factor.
- Consider treatment and age-by-treatment interaction only if the biological-unit mapping and sample size support the model.
- Include batch only if it is independently estimable and not confounded with age/treatment.
- Define the primary outcome family and multiple-testing correction before examining candidate-gene results.
- Report effect sizes, uncertainty intervals, raw and adjusted p-values, diagnostics and sensitivity analyses.
- Keep the fixed nine-gene panel unchanged; report the panel definition and coverage before analysis.
- Label low-powered interaction estimates as exploratory.

No model formula is finalized, and no differential-expression model has been run.

## 6. Cross-assay boundaries

- Bulk RNA-seq: strongest candidate for sample-level inference, conditional on provenance and matrix audit.
- scRNA-seq: cell-state and cell-composition context; inferential replicate structure unresolved at library level.
- ATAC-seq: exploratory pool-level chromatin evidence; n=2 pools per cell and no animal-level variance.
- Cross-assay integration: compare age-treatment patterns or genomic regions only. Do not call the assays animal-matched without explicit sample linkage.

The primary article reports LPS 0.5 mg/kg intraperitoneally and euthanasia two hours after administration. The GSE208346 GEO overview describes a 1.5-hour interval. These source statements differ and must remain distinct until the assay-specific timing is resolved.

## 7. Statistical, biological and reporting safeguards

- Biological replicate = verified animal or independently assembled pool, as appropriate; never cells, reads, peaks or technical measurements.
- Do not use GEO GSM count as a substitute for biological n without provenance.
- Distinguish the paper's published result from our planned reanalysis.
- Record exclusions, missing metadata, batch limitations and all deviations.
- Report null and contradictory results.
- Do not claim causal regulation from expression/accessibility associations.
- Do not call a computational rerun of the same data independent replication.

## 8. Review checklist

| Review item | Status |
|---|---|
| Source identity | Complete |
| GSM stratum enumeration | Complete |
| Individual sample provenance | Partial |
| Biological unit and pooling | Blocked / partial by assay |
| Bulk matrix scale and annotation | Not started |
| Batch structure | Not started |
| Analysis plan finalized | Blocked |
| Statistical analysis executed | Not started |
| Independent review | Not started |
| Public scientific conclusion | Not ready |

## 9. Current decision

**NO-GO for inferential bulk modeling at this checkpoint.**  
**GO for bounded metadata and matrix inspection.**

Next decisive tasks:
1. Retrieve the complete SOFT/MINiML or SRA run metadata and resolve GSM-to-BioSample/run mapping.
2. Inspect the supplementary CSV contents, scale, integer/count properties, annotation and processing provenance.
3. Confirm bulk animal-level independence, pooling and batch.
4. Verify gene coverage and the fixed nine-gene panel.
5. Freeze the analysis plan before fitting models.
6. Have a second reviewer inspect provenance, model specification and output before any public conclusion.

## 10. Release and rights

This protocol record is public for transparency but is not a validated result. GEO/SRA source data remain subject to their own terms; no blanket CC BY 4.0 license is asserted for third-party data. No raw third-party data are redistributed here. No Zenodo deposit, external contact, or result announcement is implied.

## Source audit

The detailed GEO sample-stratum and companion-assay audit is maintained at:
`research/mol-age-001/gse208386-gsm-strata-audit-2026-12-12.md`.
