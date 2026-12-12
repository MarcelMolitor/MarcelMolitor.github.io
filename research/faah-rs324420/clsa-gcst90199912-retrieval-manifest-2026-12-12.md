# MOL-FAAH-001 — CLSA GCST90199912 source-retrieval manifest

- Created: 2026-12-12
- Workstream: FAAH rs324420 / N-oleoyltaurine
- Purpose: make the pending original-file audit reproducible without treating a secondary derived resource as a substitute for the GWAS Catalog submission.
- Status: retrieval route identified; original summary-statistics file and metadata not yet downloaded or checksum-verified.

## Target dataset

| Field | Current record |
|---|---|
| GWAS Catalog accession | GCST90199912 |
| Study | Chen et al. 2023, CLSA metabolome GWAS |
| Trait | N-oleoyltaurine levels |
| Reported trait sample size | 7,375 |
| Candidate variant | rs324420 |
| Secondary derived numerator estimate | Effect allele A; reference allele C; beta +0.239; SE 0.019; MAF 0.213 |
| Secondary derived position | 1:46,870,761 (older-build representation; do not compare directly with GRCh38) |
| GRCh38 reference position | chr1:46,405,089 |
| Original file status | Not downloaded / not checksum-verified |
| Harmonised file status | Availability not yet confirmed |

The beta, SE, effect allele and MAF above are transcribed from a secondary metabolite-ratio resource's numerator-metabolite fields. They are provisional source-discovery information, not a substitute for the original GWAS-SSF file. The ratio beta is a different phenotype and must not be used as the N-oleoyltaurine beta.

## Accession-specific retrieval location

The GWAS Catalog documentation states that summary-statistics accessions are grouped into directories covering ranges of 1,000 accessions. GCST90199912 therefore maps to the bucket:

`GCST90199001-GCST90200000`

Expected accession directory:

`https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90199001-GCST90200000/GCST90199912/`

This is the accession directory, not a claim that a particular filename or harmonised subdirectory has been verified. Use the actual directory listing and/or study-page download links to discover the exact filenames.

## Required retrieval and audit sequence

1. Open the GWAS Catalog study page: https://www.ebi.ac.uk/gwas/studies/GCST90199912
2. Follow the actual full-summary-statistics download link to the accession directory above.
3. Record every returned filename, file size, retrieval timestamp and URL. Do not guess filenames.
4. Retrieve the original summary-statistics file and its adjacent `-meta.yaml` metadata file, plus any author readme.
5. Check metadata fields including accession, trait, genome assembly, sample information, adjusted covariates, file type, harmonisation status and the declared MD5 checksum.
6. If a `harmonised/` directory exists, retrieve its harmonised summary-statistics file, index, log and metadata. Record pipeline/version information where supplied.
7. Verify the downloaded original file against the metadata MD5. Record a locally computed SHA-256 as an additional provenance checksum.
8. Extract rs324420 by rsID where available. Otherwise identify the exact chromosome/position/build and verify strand/allele representation before matching.
9. Preserve the original and harmonised rows separately. Record effect allele, other allele, effect-allele frequency, beta, SE, p-value, sample size, phenotype transformation and units.
10. Compare the direct file to the secondary numerator record. Do not substitute any ratio-level beta for the numerator-metabolite association.

## Harmonisation decision rules

- The CLSA estimate may be compared directionally with other cohorts only after the coded allele is verified from the original metadata/file.
- A coordinate at 1:46,870,761 must not be matched to GRCh38 1:46,405,089 without explicit genome-build conversion.
- Do not pool the CLSA beta with HCHS/SOL or ARIC until effect allele, phenotype definition, transformation/scale, covariates and cohort/sample provenance have been reviewed.
- A GWAS Catalog harmonised file, if present, is useful for standardized genome build and forward-strand allele representation; it does not by itself make different metabolomics platforms or phenotype scales equivalent.
- If the original file or metadata cannot be retrieved, retain the CLSA association as secondary-source-supported and mark direct harmonisation as blocked.

## Current retrieval outcome

The public browser route used for this work could not open the accession directory or study page directly. The official GWAS Catalog documentation confirms the accession-bucket convention and describes the expected original file, metadata YAML and optional harmonised subdirectory. This is a tooling/access limitation in this work session, not evidence that the files are absent.

## Sources

- GWAS Catalog study: https://www.ebi.ac.uk/gwas/studies/GCST90199912
- GWAS Catalog summary-statistics access and metadata documentation: https://www.ebi.ac.uk/gwas/docs/methods/summary-statistics/
- GWAS Catalog summary-statistics index: https://www.ebi.ac.uk/gwas/downloads/summary-statistics
- Chen et al. 2023: https://pmc.ncbi.nlm.nih.gov/articles/PMC7614162/
- Secondary metabolite-ratio resource (numerator and ratio fields are distinct): https://metabolite-ratio-app.unil.ch/ratio/GCST90199912_GCST90200459

## Release status

This manifest is an internal reproducibility aid. It does not certify that the CLSA source file has been retrieved, does not constitute a new analysis, and does not authorize external publication or outreach.
