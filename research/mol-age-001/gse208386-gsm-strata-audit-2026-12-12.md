# GSE208386 — GEO sample-stratum audit

- Checked: 2026-12-12
- Project: MOL-AGE-001
- Scope: metadata-only enumeration of GEO GSM titles exposed on the public GSE208386 accession page.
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

## Design implications

1. The PBS age series is unbalanced across sex and age; female PBS has no 19-month stratum, while male PBS has no 14-month stratum. A pooled-sex age contrast would risk confounding age with sex/composition. The primary article reports sex-related differences, so sex must be handled explicitly in any separately approved analysis.
2. LPS samples occur only in females at 3, 14 and 24 months. Treatment is therefore not crossed with sex, and LPS does not provide a complete age-by-sex-by-treatment factorial design. Do not interpret a treatment coefficient as sex-independent.
3. GEO labels each record rep1, rep2, etc.; this is not proof that each GSM is a distinct animal. Animal IDs, repeated measures and sample pooling remain unverified.
4. GEO lists the supplementary file GSE208386_all_bulk_RNAseq_data_after_combatseq_20220630.csv.gz (411.1 KB). Its name indicates ComBat-seq processing; it must not be presumed to be raw integer counts suitable for a raw-count likelihood model. Inspect file contents, scale, processing and annotation before choosing any statistical method.
5. Raw sequencing data are linked through SRA/BioProject PRJNA859785 (64 SRA experiments; GEO-linked BioProject reports 0.26 TB). A full raw-read download is not justified until animal-level provenance and the intended bulk analysis plan are resolved.

## Result and limitations

This audit establishes the displayed GSM stratum counts and reveals structural imbalance in the public sample listing. It does not establish biological replicate counts, sample-to-animal mapping, batch, region consistency, raw-count availability, gene coverage for Cnr1, Cnr2, Dagla, Daglb, Napepld, Faah, Mgll, Abhd6 and Abhd12, or any gene-expression effect. No age model, differential-expression test, pseudobulk, p-value, confidence interval or FDR was run.

The GEO accession page and primary article are the sources for the enumeration. No data file was downloaded in this audit; consequently no file checksum is claimed. GEO's sample listing is metadata evidence, not proof of cohort independence from any other study.

## Decision

**Continue only with bounded provenance/metadata retrieval; no-go for inferential bulk modeling.** Next decisive check: retrieve the family SOFT/MINiML or SRA run metadata and supplementary CSV, determine GSM-to-BioSample/SRA-run mapping and whether biological animals are unique, inspect matrix scale and annotation, and compute SHA-256 checksums. Bulk-specific modeling still requires prospective protocol coverage. The fixed nine-gene panel is unchanged.

## Rights and status

Technical working note only; no protocol amendment, external contact, deposit, website change or research-result announcement. Third-party GEO/SRA data terms must be checked separately; no blanket CC BY 4.0 assumption.
