# JHS FAAH N-acyl amino-acid GWAS — accession and denominator provenance addendum

**Review date:** 2026-12-12  
**Workstream:** MOL-FAAH-002  
**Status:** source reconciliation in progress; no summary-statistics file downloaded.

## New finding

The apparent JHS sample-size contradiction needs to be reframed. The 2023 JBC paper reports **2,351 participants** with targeted N-acyl amino-acid profiling in its abstract and Human Cohort methods. Separately, it reports GWAS sample sizes of **2,463** for N-oleoylglycine and **2,101** for N-oleoylserine. Those denominators cannot be treated as one proven participant set until the source data are identified.

A relevant earlier JHS whole-genome association study is Tahir et al. (2022), *Nature Communications*, DOI **10.1038/s41467-022-32275-3**, PMID **35995766**, PMCID **PMC9395431**. It reports a WGAS of 2,291 metabolite peaks in **2,466 JHS participants** and states that its summary statistics were deposited in the GWAS Catalog as **GCST90104476**. This provides a plausible source context for a GWAS N near 2,463, but it does **not** by itself prove that the N-oleoylglycine/serine estimates in Tanzo et al. were extracted from that accession or that the exact N-acyl traits are present in its summary-statistics file. The current GWAS Catalog study page for GCST90104476 displays “Full Summary Statistics: Not available” and does not expose a populated metadata record in the page view inspected on 12 December 2026, despite the 2022 paper's data-availability statement.

## Identifier discrepancy

Tanzo et al. (2023) explicitly print **GCP000239** as the NHGRI-EBI GWAS Catalog accession. Current GWAS Catalog documentation describes study summary-statistics directories by **GCST** accession. A search for the superficially similar **GCST000239** does not establish a match to the JHS N-acyl amino-acid GWAS; its current Catalog page exposes no usable study metadata or full summary statistics. Do not silently substitute GCST000239 for GCP000239.

The separately published Tahir et al. 2022 JHS metabolome WGAS has a documented accession **GCST90104476**. Treat it as a candidate related JHS WGAS resource, not as a verified correction of GCP000239.

## Interpretation of the denominators

- **N=2,351:** explicitly described as the targeted N-acyl amino-acid metabolomics cohort used for the 2023 paper's clinical phenotype analyses.
- **N=2,463 / 2,101 / 2,099:** sample sizes printed for selected genetic association results in the 2023 paper.
- **N=2,466:** sample size of the broader 2022 JHS WGAS study.

The N=2,463 value is numerically close to the 2,466-person WGAS cohort, making a distinct genetic-analysis source or sample definition plausible. This is a lead, not a resolution. The 2,351 and 2,463 values should now be labelled **different reported analysis denominators with unresolved source linkage**, rather than asserting that one must be a typographical error.

## Required verification

1. Inspect the full summary-statistics file and metadata associated with Tahir et al. accession GCST90104476, if currently available.
2. Search the file for the four exact traits (N-oleoylglycine, N-oleoylserine, N-oleoylleucine, N-oleoylphenylalanine) and confirm whether their rows reproduce the reported sentinel variants, effect estimates and sample sizes.
3. Identify the exact reference 16 cited by Tanzo et al. and map it to the JHS WGAS methods/source resource.
4. Resolve what GCP000239 denotes in the 2023 paper; do not assume it is a typographical rendering of GCST90104476.
5. Keep the 2,351-person targeted LC-MS cohort and the broader WGAS cohort distinct unless participant/sample mapping demonstrates overlap.

## Current decision

**GO:** treat GCST90104476 as a candidate source for the prior JHS WGAS and verify trait-level provenance.  
**HOLD:** sample-size discrepancy and identifier mapping remain unresolved.  
**NO-GO:** claim that N=2,463 is a typographical error, silently substitute a GCST accession, or state that the full GWAS file has been downloaded or independently reanalysed.

## Sources

- Tanzo et al. 2023, JBC, PMID 37121548, PMCID PMC10318452: https://pmc.ncbi.nlm.nih.gov/articles/PMC10318452/
- Tahir et al. 2022, *Nature Communications*, DOI 10.1038/s41467-022-32275-3, PMID 35995766, PMCID PMC9395431: https://pmc.ncbi.nlm.nih.gov/articles/PMC9395431/
- Tahir et al. 2022 reported summary-statistics accession GCST90104476: https://www.ebi.ac.uk/gwas/studies/GCST90104476
- GWAS Catalog summary-statistics documentation: https://www.ebi.ac.uk/gwas/docs/methods/summary-statistics/

No summary-statistics file has been downloaded or reanalysed in this addendum.


## Reference 16 resolved — methods source identified (2026-12-12)

The full reference list in the Tanzo et al. 2023 preprint identifies **reference 16** as:

Tahir UA, Katz DH, Avila-Pachecho J, et al. *Whole Genome Association Study of the Plasma Metabolome Identifies Metabolites Linked to Cardiometabolic Disease in Black Individuals.* Nature Communications. 2022;13:4923. DOI: **10.1038/s41467-022-32275-3**; PMID **35995766**; PMCID **PMC9395431**.

This is the same JHS whole-genome association study that reports **2,466 participants** and identifies its summary-statistics deposit as **GCST90104476**. Thus, the previously noted candidate link is now strengthened: Tanzo et al.'s reference 16 explicitly points to the Tahir et al. 2022 WGAS as the methods/source study for the JHS genetic analysis.

### What this resolves — and what it does not

- **Resolved:** the identity of Tanzo et al.'s reference 16; it is Tahir et al. 2022, not an unrelated methods paper.
- **Supported:** the 2,463-person N-oleoylglycine GWAS denominator is plausibly drawn from, or closely related to, the broader 2,466-person JHS WGAS analysis.
- **Still unresolved:** Tanzo et al. separately cite the Catalog identifier **GCP000239** as reference 15, whereas Tahir et al. 2022 report **GCST90104476**. The two identifiers must not be silently equated.
- **Still unverified:** whether GCST90104476 contains the exact N-oleoylglycine, N-oleoylserine, N-oleoylleucine and N-oleoylphenylalanine trait rows, and whether those rows reproduce Tanzo et al.'s betas, p-values and per-trait sample sizes.
- **Still unverified:** whether all four N-acyl amino-acid traits were included in the 2,466-person WGAS file or whether phenotype-specific missingness explains the 2,463/2,101/2,099 counts.

### Updated interpretation

The 2,351 vs 2,463 difference should not be called a demonstrated typo. The most coherent current explanation is that Tanzo et al. used the targeted N-acyl amino-acid measurements from a 2,351-person analysis cohort for clinical phenotype analyses while drawing genetic association results from the broader JHS WGAS resource described by Tahir et al. However, that explanation remains a **provenance hypothesis**, not a verified sample-level mapping. The 2,466-person WGAS denominator and the 2,351-person targeted cohort remain distinct in the evidence ledger.

### Next verification step

Inspect the GCST90104476 study metadata and any available original/harmonised summary-statistics files for the four exact N-acyl amino-acid traits. If the full file remains unavailable, record the exact failed access route and treat author/corresponding-author clarification as a future option only with explicit user approval. No individual-level dbGaP data access is attempted.

### Additional source

- Tanzo et al. 2023 preprint, reference list (reference 16): https://www.biorxiv.org/content/10.1101/2023.03.09.531581v1.full.pdf
- Tahir et al. 2022, full text and data-availability statement: https://www.nature.com/articles/s41467-022-32275-3


## Critical identifier correction — GCP is a submission ID, GCST is a study accession (2026-12-12)

The GWAS Catalog's current official Submission FAQs explicitly distinguish these identifier types:

- **GCP** is a GWAS Catalog submission ID. It identifies the submission workflow/record and is not the searchable study accession.
- **GCST** is the stable study accession used to find a study in the public GWAS Catalog and to identify summary-statistics directories.
- The Catalog instructs users to retrieve the GCST accession from the submission page; it explicitly says not to use the GCP ID as the study identifier.

This resolves the *type* of identifier discrepancy in Tanzo et al.: **GCP000239 is not a malformed GCST accession**. It is a submission identifier. The corresponding GCST study accession for that submission has not yet been established in this audit.

Tahir et al. (2022) separately report **GCST90104476** for their JHS plasma metabolome WGAS. This is a plausible related/public resource and is cited as the methods reference in Tanzo et al., but it must not be assumed to be the GCST accession corresponding to GCP000239 until an explicit mapping is found.

### Updated data-access interpretation

Tanzo et al.'s paper states that:
1. the whole-genome association summary statistics are available through the GWAS Catalog under GCP000239 (the submission ID);
2. metabolomics summary statistics for the N-acyl amino-acid cohort were uploaded to dbGaP and are available upon request through the study cohorts/corresponding author.

The official Catalog documentation says a GCP submission ID must be resolved to its GCST accession via the submission page. The current public search for GCP000239 does not provide that mapping. A direct FTP directory check for GCST90104476 could not be completed through the current web retrieval interface, so no claim is made that the file exists, is absent, or contains the four target traits.

### Revised conclusions

- **Resolved:** GCP000239 is a submission ID, not a typo for GCST000239.
- **Resolved:** reference 16 is Tahir et al. (2022), the prior JHS WGAS methods/source paper.
- **Candidate:** GCST90104476 is the separately documented accession for Tahir et al.'s 2,466-person WGAS.
- **Unresolved:** the GCST accession corresponding to GCP000239, and whether it is the same study resource as GCST90104476 or a separate submission.
- **Unresolved:** exact N-acyl amino-acid trait rows and sample-size provenance.
- **No download/reanalysis:** no full summary-statistics file has been downloaded or analysed in this audit.

Official identifier guidance: https://www.ebi.ac.uk/gwas/docs/submission-faqs/ (sections “I made a submission but cannot find the entry” and “How should I cite the submission in my manuscript”).


## Data-source separation — Catalog GWAS versus targeted N-acyl metabolomics (2026-12-12)

A direct reinspection of the published Tanzo et al. full text and its data-availability statement establishes two distinct data-access routes:

1. **GWAS Catalog / WGS-based metabolite GWAS:** The paper says it leveraged available JHS whole-genome sequencing data and cites Catalog submission identifier GCP000239. Its methods describe the GWAS phenotype processing as LC-MS peak areas log-transformed, scaled to mean 0/SD 1, residualized on age, sex, batch and ancestry PCs 1–10, then inverse-normalised; association testing used fastGWA linear mixed models adjusted for age, sex, the genetic relationship matrix and PCs 1–10.
2. **Targeted N-acyl amino-acid metabolomics summary statistics:** The Data Availability section separately says the metabolomics summary statistics analysed in this study were uploaded to the JHS dbGaP repository and are available upon request through the respective study cohorts, facilitated by the corresponding author.

This distinction is important. Resolving GCP000239 to a GCST accession may locate the broader Catalog GWAS resource, but it does not automatically provide the targeted N-acyl amino-acid summary-statistics files deposited in dbGaP. The manuscript's four targeted analytes are N-oleoylglycine, N-oleoylserine, N-oleoylleucine and N-oleoylphenylalanine.

### Denominator interpretation tightened

- The targeted LC-MS cohort is explicitly reported as **2,351 participants** in the abstract and Human Cohort methods.
- The genetic association paragraph reports **n=2,463** for rs324420–N-oleoylglycine, **n=2,101** for rs324420–N-oleoylserine, **n=2,101** for CYP4F2–N-oleoylleucine and **n=2,099** for CYP4F2–N-oleoylphenylalanine.
- The paper says the genetic analysis leveraged available WGS data, and cites the earlier Tahir et al. JHS WGAS methods paper as reference 16. The exact relationship between the 2,351 targeted LC-MS samples, the reported per-trait GWAS Ns and the broader JHS WGS resource remains unverified.
- Therefore, the 2,463 value is not explained merely by identifying reference 16. It remains a source/denominator discrepancy requiring the original trait-level files or author clarification.

### Current access status

- No dbGaP individual-level data access has been attempted or requested.
- No author contact has been made.
- No targeted N-acyl summary-statistics file has been downloaded.
- No full Catalog summary-statistics file has been downloaded or reanalysed.
- The public Catalog's summary-statistics download page describes FTP access for studies with available files; it does not itself resolve GCP000239 to its GCST accession.

### Updated decision

**GO:** continue resolving the GCP submission to its GCST accession and document the public WGS-GWAS resource separately.  
**HOLD:** exact trait-level sample denominators and targeted metabolomics file linkage.  
**NO-GO:** claim that the Catalog accession alone gives access to all four targeted N-acyl traits, or that the 2,463 denominator is explained by the 2,466-person Tahir cohort without matching source rows.

Sources:
- Tanzo et al. 2023 full text / methods / data availability: https://pmc.ncbi.nlm.nih.gov/articles/PMC10318452/
- Tanzo et al. 2023 PDF, methods and data availability: https://www.jbc.org/article/S0021925823017921/pdf
- GWAS Catalog summary-statistics access: https://www.ebi.ac.uk/gwas/downloads/summary-statistics
- GWAS Catalog submission FAQ (GCP versus GCST): https://www.ebi.ac.uk/gwas/docs/submission-faqs/

## dbGaP study-level lead identified — phs002369 (2026-12-12)

A targeted search of the JHS dbGaP study records identified a more directly relevant study-level lead than the broad TOPMed WGS accession:

- **phs002369.v1.p2 — “Metabolomic Predictors of Insulin Resistance and Diabetes”**, described publicly as a substudy of the Jackson Heart Study cohort.
- Its public study description says it includes JHS participants with metabolomics profiling and that available data will include metabolomics datasets and GWAS summary statistics.
- The JHS cohort index identifies phs002369 as the metabolomics substudy. The SSTR listing reports 2,697 overlapping subjects between the JHS cohort and phs002369.v2.p2; this is a repository-level overlap count, not the Tanzo 2023 targeted N-acyl sample count.
- A separate later publication also names phs000964.v5.p1 as JHS TOPMed WGS/metabolomics data access, but that study page identifies itself specifically as the TOPMed WGS programme. It should not be assumed to contain the four targeted N-acyl phenotypes.
- The Tanzo 2023 paper's Data Availability statement says the targeted N-acyl amino-acid metabolomics summary statistics are in the JHS dbGaP repository and available upon request through the study cohorts/corresponding author. phs002369 is therefore a strong candidate repository record to inspect next, but the public metadata reviewed so far does **not** explicitly list N-oleoylglycine, N-oleoylserine, N-oleoylleucine or N-oleoylphenylalanine as variables/files.
- The publicly indexed phs002369 record located in this audit is version v1.p2; the SSTR index reports a later v2.p2 version. The current version's complete phenotype dataset/variable catalogue and file manifest have not yet been verified.

### Revised retrieval priority

1. Inspect the current phs002369 version's public study record, phenotype datasets, variable dictionary and released file manifest for the four exact analyte names and any aliases.
2. Determine whether summary-level data are public or whether access is controlled/request-based. Do not request controlled data or contact investigators without explicit user approval.
3. Keep phs000964 (TOPMed WGS) and phs002369 (metabolomics substudy) as distinct records; do not assume one contains the other's data.
4. Only after file/variable identity is established, compare its sample count and phenotype provenance against Tanzo's 2,351 targeted LC-MS participants and reported genetic association Ns (2,463/2,101/2,101/2,099).

**Current conclusion:** phs002369 is a strong repository-level lead, not yet a verified source of the four exact targeted N-acyl traits. No controlled-access request, author contact, download or reanalysis has been made.

Sources:
- dbGaP phs002369 study record: https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/study.cgi?study_id=phs002369.v1.p2
- JHS cohort / substudy index: https://ega-archive.org/studies/phs000286
- JHS SSTR overlap listing: https://www.ncbi.nlm.nih.gov/gap/sstr/report/phs000286.v3.p1
- dbGaP phs000964 TOPMed WGS study record: https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/study.cgi?study_id=phs000964.v5.p1
- Tanzo et al. 2023 data availability: https://pmc.ncbi.nlm.nih.gov/articles/PMC10318452/

## Public dbGaP metadata check — limits and exact counts (2026-12-12)

The public dbGaP study page for **phs002369.v1.p2** reports **2,706 total consented subjects** and describes the study as a JHS metabolomics substudy. Its study description says available data will include metabolomics datasets and GWAS summary statistics. This count is a consented-subject count, not a confirmed count for any particular metabolite assay or released phenotype dataset.

The JHS SSTR page for **phs000964.v5.p1** lists **2,697 overlapping subjects** with **phs002369.v2.p2**. This is a cohort-overlap count between two dbGaP study sets; it is not the N=2,351 targeted LC-MS profiling count in Tanzo et al., and it does not demonstrate that all 2,697 have any of the four target analytes.

The public dbGaP documentation explains that phenotype datasets have corresponding data dictionaries and that public variable summaries can be inspected separately from individual-level phenotype values. Individual-level phenotype values may require Authorized Access. The study page itself could be retrieved in search-indexed form, but direct opening of the legacy study page was blocked by an NCBI browser-verification page, and the FTP directory could not be retrieved with the available web reader. Consequently, this audit has **not** inspected the current phs002369 dataset list, variable report, data dictionary or file manifest.

### Current evidence status
- Verified: phs002369 is a JHS metabolomics substudy; public study page reports 2,706 consented subjects.
- Verified: SSTR reports 2,697 subjects overlapping between phs000964.v5.p1 and phs002369.v2.p2.
- Not verified: presence of N-oleoylglycine, N-oleoylserine, N-oleoylleucine or N-oleoylphenylalanine in a specific phenotype dataset/file.
- Not verified: whether the exact Tanzo summary statistics are public, restricted, or only available upon request.
- No controlled-access request, author contact, download or reanalysis has been made.

Sources:
- phs002369 public study record: https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/study.cgi?study_id=phs002369.v1.p2
- SSTR overlap report: https://www.ncbi.nlm.nih.gov/gap/sstr/report/phs000964.v5.p1
- dbGaP dataset/data dictionary submission guide: https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/GetZip.cgi?zip_name=dbGaP_SubmissionPackage.zip
- dbGaP documentation on public variable summaries and individual-level access: https://pmc.ncbi.nlm.nih.gov/articles/PMC3965052/

### Operational next step
Use the dbGaP Advanced Search interface to search the study accession phs002369, switch the result type to **Phenotype Datasets**, and inspect the associated **Variable Report and Data Dictionary** for the exact analyte names and aliases. The dbGaP help documentation describes this workflow. If those public variable summaries do not expose the target traits or files, stop short of any access request until the user explicitly approves it.

## dbGaP Advanced Search workflow verified; target study files not yet inspected (2026-12-12)

The current dbGaP Advanced Search help confirms the following exact workflow:
1. Search for the study accession **phs002369**.
2. Select **Phenotype Datasets** in the result-type selector and use the Study facet to restrict results to the JHS metabolomics substudy.
3. Open the **Variable Report and Data Dictionary** for each returned phenotype dataset.
4. Alternatively search each target analyte under result type **Variables**, with the Study facet restricted to phs002369.

The public FTP documentation states that released study directories can contain a manifest, release notes, phenotype variable summaries, phenotype data dictionaries, study documents and genomic summary results. The phs002369 directory could not be retrieved by the available web reader in this audit. This is a retrieval limitation, **not evidence that the directory or files are absent**. The public study page itself is indexed and reports 2,706 consented subjects, but the variable report and file manifest have not been inspected.

Exact search terms to use (the second form is only a possible alias/search string, not a confirmed dbGaP variable name):
- N-oleoylglycine / oleoylglycine / 18:1-Gly
- N-oleoylserine / oleoylserine / 18:1-Ser
- N-oleoylleucine / oleoylleucine / 18:1-Leu
- N-oleoylphenylalanine / oleoylphenylalanine / 18:1-Phe

**No conclusion yet** about whether any of these variables are present, publicly summarised, or controlled-access only.

Sources:
- dbGaP Advanced Search help: https://dbgap.ncbi.nlm.nih.gov/beta/search/help/
- dbGaP modernisation and object types: https://ncbiinsights.ncbi.nlm.nih.gov/2026/09/16/dbgap-modernization-update/
- dbGaP submission guide and public FTP contents: https://www.ncbi.nlm.nih.gov/gap/docs/submissionguide/
- dbGaP phs002369 study record: https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/study.cgi?study_id=phs002369.v1.p2


## 2026-12-12 correction — the two JHS data-access routes are distinct

Tanzo et al. 2023 describe two different resources, which must not be conflated:

- The **whole-genome association analysis** uses JHS WGS data and cites GWAS Catalog submission ID GCP000239. Official Catalog documentation says GCP is a submission identifier; the corresponding public study accession is a GCST identifier found on the submission record. The GCST accession corresponding to GCP000239 remains unresolved. GCST90104476 is the separately documented accession for the earlier Tahir et al. JHS WGAS, but it is not proven to be the GCST mapping for GCP000239. GCST000239 must not be inferred from the matching digits.
- The **targeted N-acyl amino-acid metabolomics summary statistics** are described separately in the paper's data-availability statement as uploaded to the JHS dbGaP repository and available upon request through the study cohorts/corresponding author. Public dbGaP metadata identifies phs002369 as a JHS metabolomics substudy, but the exact four analytes and their dataset/variable accessions remain unverified.

Therefore, resolving the Catalog submission identifier will not necessarily resolve the targeted N-acyl amino-acid data. The next public-metadata task is to inspect phs002369 phenotype datasets, variable reports and dictionaries for N-oleoylglycine, N-oleoylserine, N-oleoylleucine and N-oleoylphenylalanine (including carefully documented aliases).

### Denominator status

The reported n=2,351 targeted profiling cohort, n=2,463 / 2,101 / 2,099 trait-specific GWAS results, and n=2,466 earlier JHS WGAS cohort remain separate reported analysis denominators. The paper's separate data-access routes make a distinct source/analysis set plausible, but they do not prove participant-level overlap or explain each trait-specific N. Keep the linkage unresolved; do not label n=2,463 a typo or silently assign it to the 2,466-person WGAS.

### Superseding decision

**GO:** inspect phs002369 public dataset and variable metadata.  
**HOLD:** exact trait-level source linkage, sample overlap, and denominator reconciliation.  
**NO-GO:** equating GCP000239 with GCST000239 or GCST90104476; claiming the four targeted traits are present in GCST90104476 or phs002369 before the relevant files/variable reports are inspected; requesting controlled access or contacting investigators without explicit user approval.

Sources:
- Tanzo et al. 2023: https://pmc.ncbi.nlm.nih.gov/articles/PMC10318452/
- GWAS Catalog Submission FAQs: https://www.ebi.ac.uk/gwas/docs/submission-faqs/
- dbGaP phs002369: https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/study.cgi?study_id=phs002369.v1.p2
- dbGaP Advanced Search help: https://dbgap.ncbi.nlm.nih.gov/search/help/


## 2026-12-12 update — SSTR overlap counts are comparator- and version-specific

Public SSTR pages show **2,697** subjects overlapping between phs002369.v2.p2 and either phs000286.v3.p1 (JHS Cohort) or phs000964.v5.p1 (TOPMed JHS). A separate SSTR page for phs002463.v1.p1 (Natural Genetic Variation in the Human Genome) reports **2,594** overlapping subjects with phs002369.v2.p2. These counts describe pairwise study-set overlap with different comparison studies. They are not analyte-level sample sizes and do not resolve the 2,351 / 2,463 / 2,101 / 2,099 trait denominator question.

The classic public phs002369 record inspected is phs002369.v1.p2 and reports 2,706 consented subjects; the SSTR references are to phs002369.v2.p2. Keep the version distinction explicit. No exact phenotype dataset (pht), variable (phv), data dictionary or public summary-statistics file has yet been identified for the four N-acyl amino acids.

Sources:
- https://www.ncbi.nlm.nih.gov/gap/sstr/report/phs000286.v3.p1
- https://www.ncbi.nlm.nih.gov/gap/sstr/report/phs000964.v5.p1
- https://www.ncbi.nlm.nih.gov/gap/sstr/report/phs002463.v1.p1
