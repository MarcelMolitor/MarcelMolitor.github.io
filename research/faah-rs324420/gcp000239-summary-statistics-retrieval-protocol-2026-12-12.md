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

The paper prints **GCP000239** as a GWAS Catalog accession. Current GWAS Catalog documentation describes study-page and summary-statistics directory identifiers in the **GCST** format; the old summary-statistics API has been retired.

A relevant earlier JHS whole-genome association study is Tahir et al. 2022 (DOI 10.1038/s41467-022-32275-3; PMID 35995766; PMCID PMC9395431). It analysed 2,291 metabolite peaks in 2,466 JHS participants and reports the summary-statistics accession **GCST90104476**. This is a plausible source resource for the 2023 paper's cited prior JHS WGAS methods, but it is not yet verified as the exact file or accession intended by the 2023 paper. The current GWAS Catalog page inspected on 12 December 2026 displays “Full Summary Statistics: Not available” and no populated metadata, despite the 2022 paper's data-availability statement. The superficially similar GCST000239 does not currently resolve as a matching JHS N-acyl amino-acid study.

Therefore:
- Do not silently convert GCP000239 into GCST000239 or GCST90104476.
- Treat GCST90104476 as a candidate source requiring trait-level validation; the current study page does not expose a full summary-statistics file.
- Do not assume that N-oleoylglycine or N-oleoylserine are present in that summary-statistics file until inspected.
- Do not claim that any summary-statistics file has been downloaded.
- Preserve the 2,351-person targeted N-acyl amino-acid cohort separately from the broader 2,466-person WGAS cohort until their sample/trait relationship is documented.

## 3. Retrieval workflow

1. Resolve the printed identifier GCP000239 and inspect the candidate JHS WGAS accession GCST90104476, without assuming they are equivalent.
2. For GCST90104476, record its study accession, trait names, ancestry/sample metadata, summary-statistics URL, license/usage terms and accompanying YAML metadata, if the file is available.
3. Download the original file and, if available, the Catalog harmonised file. Preserve both unchanged.
4. Record retrieval date, URL, file size and SHA-256 checksum. Retain the accompanying metadata and README.
5. Inspect headers and metadata before filtering. Confirm whether the four N-acyl amino-acid traits are actually represented. Identify genome build, variant ID, chromosome/position, effect allele, other allele, beta, standard error, p-value, sample size and phenotype transformation.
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

**NO-GO:** claim that GCP000239 equals GCST90104476, claim data download, or perform allele harmonisation, fine-mapping or quantitative pooling until the actual files and metadata are obtained and audited.

## 6. Sources

- Tanzo et al. 2023, *Journal of Biological Chemistry* 299(6):104764, PMID 37121548, PMCID PMC10318452: https://pmc.ncbi.nlm.nih.gov/articles/PMC10318452/
- GWAS Catalog summary-statistics access and FTP guidance: https://www.ebi.ac.uk/gwas/docs/methods/summary-statistics/
- GWAS Catalog summary-statistics downloads: https://www.ebi.ac.uk/gwas/downloads/summary-statistics
- GWAS Catalog FAQ on study identifiers and summary-statistics access: https://www.ebi.ac.uk/gwas/docs/faq/

## 7. Provenance statement

This is a retrieval protocol based on the paper's data-availability statement and current Catalog documentation. No GWAS summary-statistics file was downloaded or reanalysed as part of this document.


## 7. Provenance update — 12 December 2026

A separate technical addendum records the candidate accession and denominator interpretation: `jhs-gwas-accession-denominator-provenance-addendum-2026-12-12.md`. The current working model is that 2,351 refers to the targeted N-acyl amino-acid clinical-analysis cohort, while 2,463/2,101 are reported genetic-association sample sizes potentially drawn from a broader WGAS resource (Tahir et al. 2022, N=2,466). This remains a hypothesis until the actual summary-statistics rows and metadata are checked.


## 2026-12-12 update — prioritize dbGaP phs002369 for targeted metabolomics provenance

A public dbGaP record identifies phs002369.v1.p2 (“Metabolomic Predictors of Insulin Resistance and Diabetes”) as a JHS metabolomics substudy. Its description states that the study includes participants with metabolomics profiling and that metabolomics datasets and GWAS summary statistics are among the available data. The JHS cohort/substudy index lists phs002369; the SSTR listing reports 2,697 overlapping subjects for phs002369.v2.p2.

This is a stronger repository-level lead for the targeted N-acyl metabolomics than phs000964, which is the TOPMed JHS WGS study. However, the exact four analytes (N-oleoylglycine, N-oleoylserine, N-oleoylleucine, N-oleoylphenylalanine) have not yet been confirmed in the phs002369 public variable catalogue or file manifest. The v2.p2 manifest and access conditions also remain unverified.

**Next retrieval steps:** inspect current phs002369 phenotype datasets, variable dictionaries and released file manifest; search exact analyte names and aliases; determine whether the relevant summary data are public or controlled/request-based. Do not request controlled access or contact investigators without explicit user approval. Do not interpret the 2,697 repository overlap as the Tanzo targeted LC-MS cohort size.

Study record: https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/study.cgi?study_id=phs002369.v1.p2
JHS substudy index: https://ega-archive.org/studies/phs000286


## 2026-12-12 update — public metadata check and next exact retrieval route

The phs002369.v1.p2 public study page reports 2,706 consented subjects and says the study will include metabolomics datasets and GWAS summary statistics. The SSTR report for phs000964.v5.p1 lists 2,697 overlapping subjects with phs002369.v2.p2. Neither number is the analyte-specific n for the four Tanzo phenotypes.

dbGaP documentation explains that phenotype datasets have associated data dictionaries and public variable summaries; individual-level values may require Authorized Access. The current phs002369 dataset list, variable report, data dictionary and file manifest have not been inspected: direct legacy-page retrieval was blocked by browser verification and the FTP directory could not be read by the available web reader.

**Next exact route:** dbGaP Advanced Search → search phs002369 → choose Phenotype Datasets → open Variable Report and Data Dictionary; inspect N-oleoylglycine, N-oleoylserine, N-oleoylleucine, N-oleoylphenylalanine and aliases. No controlled-access request, author contact or data download without explicit user approval.

Sources:
- https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/study.cgi?study_id=phs002369.v1.p2
- https://www.ncbi.nlm.nih.gov/gap/sstr/report/phs000964.v5.p1
- https://dbgap.ncbi.nlm.nih.gov/beta/search/
- https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/GetZip.cgi?zip_name=dbGaP_SubmissionPackage.zip


## 2026-12-12 update — verified modern Advanced Search workflow

The dbGaP Advanced Search help page documents this retrieval route:
1. Search for phs002369.
2. Select Phenotype Datasets as the result type and filter by the phs002369 study.
3. Open the Variable Report and Data Dictionary for each dataset.
4. Search the exact target names under Variables with the Study facet set to phs002369.

Search terms: N-oleoylglycine / oleoylglycine / 18:1-Gly; N-oleoylserine / oleoylserine / 18:1-Ser; N-oleoylleucine / oleoylleucine / 18:1-Leu; N-oleoylphenylalanine / oleoylphenylalanine / 18:1-Phe. Alias strings are exploratory search terms, not confirmed variable names.

The current public FTP directory for phs002369 could not be retrieved by the available web reader. This is a retrieval limitation and must not be interpreted as evidence that the directory or files are absent. The dataset list, variable summaries, data dictionaries and manifest remain uninspected.

No controlled access, author contact, download or reanalysis has been initiated.

References:
- https://dbgap.ncbi.nlm.nih.gov/beta/search/help/
- https://ncbiinsights.ncbi.nlm.nih.gov/2026/09/16/dbgap-modernization-update/
- https://www.ncbi.nlm.nih.gov/gap/docs/submissionguide/


## 2026-12-12 update — identifier resolution boundary and independent catalogue cross-check

The current official GWAS Catalog Submission FAQs explicitly state that the **GCP submission ID is not the identifier used to find a study on the public Catalog website**. The submitter must obtain the corresponding **GCST study accession from the submission page**. Therefore, repeated public searches for GCP000239 are not an appropriate retrieval strategy, and GCP000239 must not be transformed into GCST000239 or equated with GCST90104476.

This changes the practical route: the GCP-to-GCST mapping can only be resolved from the relevant submission record or by clarification from the submitter/Catalog team. The latter is a contact action and remains on hold unless the user explicitly approves it. GCST90104476 remains a plausible related JHS WGAS resource because Tanzo et al.'s reference 16 is Tahir et al. 2022, but it is not proven to be the GCST accession corresponding to GCP000239.

An additional public catalogue cross-check was completed through the European Genome-phenome Archive (EGA): its JHS cohort page explicitly lists **phs002369 Metabolomics Insulin Resistance** as a JHS substudy. This independently confirms the repository relationship, but EGA's catalogue page does not expose the analyte-level dbGaP variable report or establish the presence of the four target N-acyl amino acids.

The dbGaP study record itself exposes navigation categories for Phenotype Datasets and Variables, and its description says the study will include metabolomics datasets and GWAS summary statistics. However, the current dataset list, variable report, data dictionaries and manifest still have not been successfully retrieved. No analyte-presence claim is made.

**Decision:** stop searching for GCP000239 as if it were a public GCST study accession. Keep the mapping unresolved pending access to the original submission record or approved submitter clarification. Continue the independent public-data route through phs002369 Phenotype Datasets → Variable Report/Data Dictionary. No controlled-access request, author contact, download or reanalysis has been made.

Sources:
- GWAS Catalog Submission FAQs (GCP is not the public study-search identifier; find GCST on submission page): https://www.ebi.ac.uk/gwas/docs/submission-faqs/
- EGA JHS cohort page (lists phs002369 as a substudy): https://www.ega-archive.org/studies/phs000286
- dbGaP phs002369 public study record: https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/study.cgi?study_id=phs002369.v1.p2
- dbGaP Advanced Search help: https://dbgap.ncbi.nlm.nih.gov/beta/search/help/


## 2026-12-12 correction — separate Catalog WGAS from targeted N-acyl metabolomics

A closer reading of Tanzo et al.'s data-availability and methods statements requires two resources to be tracked separately:

1. **WGS-based metabolite GWAS / GWAS Catalog:** the paper describes the whole-genome association analysis and cites the Catalog submission identifier **GCP000239**. Official GWAS Catalog guidance says GCP is a submission ID, not the public study accession; the corresponding GCST must be read from the submission record. Do not infer a GCST by replacing the prefix. The public page at the numerically similar URL GCST000239 does not establish a mapping to GCP000239 or to JHS.
2. **Targeted N-acyl amino-acid metabolomics:** the paper's data-availability statement separately says the targeted metabolomics summary statistics were uploaded to the JHS dbGaP repository and are available upon request through the respective study cohorts/corresponding author. The public dbGaP study record phs002369 identifies a JHS metabolomics substudy and says metabolomics datasets and GWAS summary statistics are among the available data, but its analyte-level variable list and manifest have not yet been inspected.

This means that resolving GCP000239 to a GCST accession would not, by itself, prove access to the four targeted N-acyl amino-acid summary-statistics files. For the current question (N-oleoylglycine, N-oleoylserine, N-oleoylleucine and N-oleoylphenylalanine), the next useful public-metadata task is to inspect phs002369 phenotype datasets, variable reports and dictionaries. No controlled-access request or investigator contact is authorised or initiated.

### Denominator interpretation — keep unresolved

The article reports 2,351 participants with targeted N-acyl amino-acid profiling, while selected genetic association results report n=2,463, 2,101 and 2,099. The broader Tahir et al. JHS WGAS reports 2,466 participants. These figures are distinct published analysis denominators. The relationship between the targeted cohort, the WGAS resource and each trait-specific N remains unverified. Do not call n=2,463 a typo, do not assume it belongs to the targeted 2,351-person set, and do not infer sample overlap from similar counts.

### Retrieval decision

- **GO:** inspect public phs002369 dataset/variable metadata for the exact four analytes and aliases.
- **GO:** independently resolve the GCP000239 submission-to-GCST mapping only if a public submission record can be found.
- **HOLD:** all sample-set linkage and exact trait-level summary-statistic provenance.
- **NO-GO:** equating GCP000239 with GCST000239 or GCST90104476; claiming the targeted traits are present in either resource without inspecting the actual metadata/files; requesting controlled access or contacting authors without explicit user approval.

Sources checked 2026-12-12:
- Tanzo et al. 2023: https://pmc.ncbi.nlm.nih.gov/articles/PMC10318452/
- GWAS Catalog Submission FAQs: https://www.ebi.ac.uk/gwas/docs/submission-faqs/
- dbGaP phs002369 public study record: https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/study.cgi?study_id=phs002369.v1.p2
- dbGaP Advanced Search help: https://dbgap.ncbi.nlm.nih.gov/search/help/


## 2026-12-12 update — dbGaP interface migration affects retrieval route

The classic phs002369 study record now explicitly states that classic study record pages will be discontinued and replaced by modernized pages on **31 March 2027**. Its modernized record URL is https://dbgap.ncbi.nlm.nih.gov/study/phs002369.v1.p2/ . The page is accessible, but the current web text extraction exposes only the application shell/navigation and not the phenotype dataset or variable contents. The modernized Public Files page likewise exposes its shell without a searchable listing in the current text extraction.

This does not change the evidence status: phs002369 remains a confirmed JHS metabolomics substudy, but the exact target analytes, dataset accessions, dictionaries and public file manifest remain unverified. For the next attempt, use the modernized dbGaP search interface and filter by phs002369; do not treat an empty extracted page as evidence that no datasets or files exist.

Sources:
- Classic study record and migration notice: https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/study.cgi?study_id=phs002369.v1.p2
- Modernized study record: https://dbgap.ncbi.nlm.nih.gov/study/phs002369.v1.p2/
- Modernized public files page: https://dbgap.ncbi.nlm.nih.gov/ftp/


## 2026-12-12 update — version-specific JHS overlap counts

A further public SSTR cross-check found that the reported overlap count depends on which version of the comparison study is used:

- SSTR for **phs000286.v3.p1** (JHS Cohort) reports **2,697** overlapping subjects with **phs002369.v2.p2**.
- SSTR for **phs000964.v5.p1** (TOPMed JHS) also reports **2,697** overlapping subjects with **phs002369.v2.p2**.
- SSTR for **phs002463.v1.p1** (Natural Genetic Variation in the Human Genome) reports **2,594** overlapping subjects with **phs002369.v2.p2**.

These are pairwise overlap counts between different dbGaP study sets, not three estimates of the metabolomics sample size. The difference (2,697 versus 2,594) reflects different comparator study sets and should not be treated as a contradiction or used as an analyte-specific N. It also does not establish that the N-acyl targeted profiling cohort or any individual GWAS trait contains that many observations.

The currently inspected public study record remains version **phs002369.v1.p2** (2,706 consented subjects); SSTR cross-links refer to **phs002369.v2.p2**. Do not mix version numbers or assume the consented-subject count is the same as the current released phenotype dataset count.

The modernized dbGaP public search documentation confirms that the Advanced Search interface can browse Phenotype Datasets and Variables. However, the available text retrieval exposes only the application shell for the live search and public-file directory, and no pht/phv accession or variable dictionary for phs002369 has been retrieved. Exact analyte presence remains unverified.

Sources:
- SSTR phs000286.v3.p1: https://www.ncbi.nlm.nih.gov/gap/sstr/report/phs000286.v3.p1
- SSTR phs000964.v5.p1: https://www.ncbi.nlm.nih.gov/gap/sstr/report/phs000964.v5.p1
- SSTR phs002463.v1.p1: https://www.ncbi.nlm.nih.gov/gap/sstr/report/phs002463.v1.p1
- dbGaP modernization update: https://ncbiinsights.ncbi.nlm.nih.gov/2026/09/16/dbgap-modernization-update/
- dbGaP public files interface: https://dbgap.ncbi.nlm.nih.gov/beta/ftp/


## 2026-12-12 update — official public metadata route confirmed, study-specific listing still inaccessible

The modernized dbGaP interface is now confirmed to expose two distinct public routes: **Advanced Search** (https://dbgap.ncbi.nlm.nih.gov/search/) and **Public Files** (https://dbgap.ncbi.nlm.nih.gov/ftp/). The official Submission Guide states that the public FTP repository contains study manifests, release notes, public phenotype summary statistics, phenotype data dictionaries, study documents and analysis summary results. It also defines dataset accessions as **pht######.v#** and variable accessions as **phv########.v#**. A data dictionary records variable name, description, units, type and encoded values.

For this audit, the study-level record for phs002369 is retrievable, and the modernized Advanced Search and Public Files pages load, but their interactive content is not exposed by the current text retrieval. Direct access to the legacy FTP directory and the modernized API endpoints also failed through this retrieval route. Targeted public web searches did not surface any phs002369 pht/phv identifiers or a study-specific manifest. Consequently, no pht/phv accession is assigned in this protocol and no analyte is marked present or absent.

### Reproducible manual public-metadata lookup (no controlled access)

1. Open https://dbgap.ncbi.nlm.nih.gov/search/ .
2. Search the exact study accession phs002369 and restrict results to **Phenotype Datasets**.
3. Open each returned dataset and its **Variable Report and Data Dictionary**.
4. Search the variable name, description and aliases for N-oleoylglycine, oleoylglycine, N-oleoylserine, oleoylserine, N-oleoylleucine, oleoylleucine, N-oleoylphenylalanine, and oleoylphenylalanine.
5. Record the exact study version, pht accession/version, phv accession/version, variable name, description, units, type, release/access designation and any published summary N. Preserve the exact data dictionary wording; do not normalize away distinctions between analytes or isomers.
6. Separately inspect the phs002369 public FTP manifest and analysis summary results for any N-acyl targeted metabolomics files. Do not assume a phenotype dataset variable and a GWAS summary-statistics result are the same object.
7. Only after public metadata is exhausted, consider whether an authorized-access route is necessary. No request or contact is authorized by this protocol.

### Current decision

**GO:** public dbGaP Advanced Search and Public Files metadata inspection.  
**HOLD:** exact four-analyte presence, pht/phv identifiers, summary-statistics file identifiers, and denominator reconciliation.  
**NO-GO:** asserting that the analytes are absent because the text interface did not expose results; inferring identifiers; initiating controlled access or investigator contact without explicit approval.

Sources:
- dbGaP Advanced Search: https://dbgap.ncbi.nlm.nih.gov/search/
- dbGaP Public Files: https://dbgap.ncbi.nlm.nih.gov/ftp/
- Official dbGaP Submission Guide: https://www.ncbi.nlm.nih.gov/gap/docs/submissionguide/
- phs002369 study record: https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/study.cgi?study_id=phs002369.v1.p2
