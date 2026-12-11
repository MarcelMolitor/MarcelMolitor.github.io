# GSE208386 — independent bulk microglia cohort feasibility note

Date checked: 2026-12-11  
Project: MOL-AGE-001 ECS Aging Clock  
Status: source-level candidate only; **no expression analysis and no age model authorized**  
Evidence stage: dataset discovery / technical feasibility (not E1 biological evidence)

## Source identity

- GEO accession: [GSE208386](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE208386)
- Organism: *Mus musculus*
- Assay: bulk RNA-seq of purified microglia
- GEO title: “Bulk RNA-seq of microglia at different ages”
- GEO design summary: microglia from female and male mouse brains, ages 3–24 months.
- Primary article: Peng et al., *Nature Aging* (2023), “Transcriptional and epigenetic decoding of the microglial aging process”, DOI [10.1038/s43587-023-00479-x](https://doi.org/10.1038/s43587-023-00479-x), PMID 37697166.
- GEO record reports 64 samples and platform GPL23479 (BGISEQ-500).

## What this establishes

GSE208386 is a distinct public bulk microglia aging resource and is therefore a plausible independent *bulk-level* comparator to the Buckley SVZ single-cell dataset. The primary article reports age- and sex-related analyses and describes the dataset as purified microglia RNA-seq. This is sufficient to retain it as a candidate for a future, separately specified bulk feasibility assessment.

## What is not established by this source-level check

- Exact sample-to-animal mapping and whether every sample is one unique animal.
- Per-age × sex sample counts, treatment composition, tissue/region consistency and any repeated measures.
- Availability and identity of raw integer count matrices versus normalized expression.
- Gene annotation release and stable-ID mapping for the fixed nine-gene panel: Cnr1, Cnr2, Dagla, Daglb, Napepld, Faah, Mgll, Abhd6, Abhd12.
- Batch, library-preparation, sequencing-run and other technical covariates.
- Whether the data are suitable for any specific prospective analysis plan.

The NCBI GEO accession page was discoverable, but direct page retrieval was blocked by an NCBI browser challenge during this check. No sample-level table or supplementary count file was downloaded or independently checksummed here. Accordingly, no group counts, checksum, gene coverage, effect size, p-value, confidence interval or FDR is reported.

## Decision

**Continue as a candidate; do not model yet.** The next decisive technical step is to retrieve the GSE208386 family SOFT / sample metadata and supplementary count files from GEO, record SHA-256 checksums, and verify sample-to-animal mapping, age, sex, region, treatment, batch, count scale and fixed-panel annotation. If the biological unit cannot be verified, stop before inferential analysis. Bulk results must remain explicitly bulk-level and cannot be described as cell-level detection or as independent single-cell replication.

## Reproducibility / rights

This note is a source-level working assessment, not a result or publication. No expression data were downloaded, no analysis was run, no protocol was amended, and no external service was contacted. GEO and article metadata remain subject to their source terms; do not assume CC BY 4.0 applies to third-party data.
