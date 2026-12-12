# JHS GCP000239 summary-statistics retrieval protocol

**Project:** MOL-FAAH-002  
**Date:** 2026-12-12  
**Purpose:** Determine whether the public JHS whole-genome association summary statistics cited by Tanzo et al. can be retrieved and independently reanalysed for the four N-oleoyl amino-acid traits.

## 1. What the paper establishes

Tanzo et al. (JBC 2023; PMID 37121548; PMCID PMC10318452) explicitly state that whole-genome association summary statistics for JHS plasma metabolite levels were made publicly available through the NHGRI-EBI GWAS Catalog under the cited identifier **GCP000239**. The paper separately states that metabolomics-study summary statistics uploaded to the JHS dbGaP repository are available upon request from the respective cohort, potentially facilitated by the corresponding author.

The paper reports the following signals:
- rs324420 / FAAH: N-oleoylglycine (beta 0.54, p=5.7×10^-64, n=2,463).
- rs324420 / FAAH: N-oleoylserine (beta 0.38, p=3.6×10^-32, n=2,101).
- rs2108622 / CYP4F2: N-oleoylleucine (beta 0.44, p=5.7×10^-16, n=2,101).
- rs2108622 / CYP4F2: N-oleoylphenylalanine (beta 0.47, p=2.9×10^-19, n=2,099).

These are published discovery results, not an independent replication.

## 2. Important identifier and access caveat

The paper calls GCP000239 a GWAS Catalog accession. Current GWAS Catalog documentation describes study-page identifiers in the GCST format and documents summary-statistics FTP directories by GCST accession. The current Catalog documentation also states that the former summary-statistics API has been retired; files should be obtained from the study page or the summary-statistics FTP archive.

A direct current study-page lookup at `https://www.ebi.ac.uk/gwas/studies/GCP000239` was not verified in this review. Therefore:
- Do not silently convert GCP000239 into a GCST identifier.
- Do not assume a current downloadable file exists merely because the paper states public availability.
- Do not claim that raw data or summary statistics have been downloaded.
- Resolve the historical GCP identifier to the current Catalog study record or archive location before data acquisition.

## 3. Retrieval workflow

1. Search the GWAS Catalog interface and published-summary-statistics index for the exact identifier `GCP000239`, the JHS whole-genome metabolite GWAS, and the original paper's cited GWAS Catalog reference.
2. If a current GCST record is identified, record its study accession, trait names, ancestry/sample metadata, summary-statistics URL, license/usage terms and accompanying YAML metadata.
3. Download the original file and, if available, the Catalog harmonised file. Preserve both unchanged.
4. Record retrieval date, URL, file size and SHA-256 checksum. Retain the accompanying metadata and README.
5. Inspect headers and metadata before filtering. Identify genome build, variant ID, chromosome/position, effect allele, other allele, beta, standard error, p-value, sample size and phenotype transformation.
6. Extract the four metabolites and inspect rs324420 and rs2108622 plus local regional variants. Confirm whether the exact rows reproduce the published effect estimates within expected rounding/analysis differences.
7. Do not meta-analyse with CRIC, HCHS/SOL, ARIC or McGurk until effect alleles, phenotype scales, transformations, covariates, assay platforms and sample overlap have been checked.
8. Treat reanalysis of GCP000239/JHS as a reproducibility check of the discovery dataset, not an independent cohort replication.

## 4. Fallback if no public file can be resolved

- Contact the corresponding author or JHS data-access office for the relevant summary-statistics file and permitted use.
- Check whether the paper's cited source (reference 15) has a superseding Catalog identifier or archived FTP record.
- If access is request-only, document the request and do not imply that the data are open.
- Do not attempt to reconstruct genome-wide statistics from the four reported sentinel rows.

## 5. Current decision

**GO:** resolve the historical Catalog identifier and inspect the availability/metadata record.

**NO-GO:** download claims, independent-replication claims, allele harmonisation, fine-mapping or quantitative pooling until the actual files and metadata are obtained and audited.

## 6. Sources

- Tanzo et al. 2023, *Journal of Biological Chemistry* 299(6):104764, PMID 37121548, PMCID PMC10318452: https://pmc.ncbi.nlm.nih.gov/articles/PMC10318452/
- GWAS Catalog summary-statistics access and FTP guidance: https://www.ebi.ac.uk/gwas/docs/methods/summary-statistics/
- GWAS Catalog summary-statistics downloads: https://www.ebi.ac.uk/gwas/downloads/summary-statistics
- GWAS Catalog FAQ on study identifiers and summary-statistics access: https://www.ebi.ac.uk/gwas/docs/faq/

## 7. Provenance statement

This is a retrieval protocol based on the paper's data-availability statement and current Catalog documentation. No GWAS summary-statistics file was downloaded or reanalysed as part of this document.
