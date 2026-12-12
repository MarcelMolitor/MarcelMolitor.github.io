# FAAH rs324420: JHS and CRIC N-acyl amino-acid evidence audit

**Project:** MOL-FAAH-001  
**Review date:** 2026-12-12  
**Scope:** N-oleoyl amino-acid associations at the FAAH locus; distinguish exact-variant replication from locus-level evidence.

## 1. Jackson Heart Study (JHS): strong, metabolite-specific rs324420 signals

The 2023 JBC study *CYP4F2 is a human-specific determinant of circulating N-acyl amino acid levels* reports:
- N-oleoyl-glycine: sentinel rs324420, beta 0.54, p=5.7×10^-64, n=2,463.
- N-oleoyl-serine: sentinel rs324420, beta 0.38, p=3.6×10^-32, n=2,101.
- No nominal association at rs324420 for N-oleoyl-leucine (p=0.29) or N-oleoyl-phenylalanine (p=0.13).

The paper identifies rs324420 as chr1:46405089 C>A (Pro129Thr) and reports MAF 0.21 in JHS. It describes the variant as previously shown to reduce FAAH stability and enzymatic activity.

**Interpretation:** This is strong evidence that the FAAH locus is associated with selected N-acyl amino acids, not a blanket effect across all measured N-acyl amino-acid head groups. The JHS N-acyl amino acids are chemically distinct from the N-acyl ethanolamines in McGurk et al.; do not pool their beta coefficients with the NAE GWAS estimates.

Source: JBC 2023, PMCID PMC10318452, https://pmc.ncbi.nlm.nih.gov/articles/PMC10318452/

## 2. CRIC: oleoylglycine association in a CKD-enriched cohort

Rhee et al. 2022 report separate metabolite GWAS in 822 White and 687 Black CRIC participants with chronic kidney disease. Table 2 reports:
- White participants: oleoyl glycine at FAAH, rs324420, chr1:46405089 C/A, coded allele frequency 0.21, beta +0.39, SE 0.05, p=1.7×10^-14.
- Black participants: a nearby insertion/deletion rs35686500, chr1:46414344 C/CAG, coded allele frequency 0.58, beta −0.34, SE 0.05, p=8.2×10^-13.

The table footnote defines coded allele frequency as the frequency of the second allele listed. Thus the White result codes A, while the Black result codes CAG at a *different variant*. The paper's shared-association rule accepted a corresponding signal within 500 kb at p<0.001; this is a locus-level cross-cohort validation, not exact rs324420 replication in the Black subgroup.

CRIC participants had mean eGFR around 44.4 (White) and 41.5 (Black) ml/min/1.73m²; results are therefore from a CKD-enriched population and require caution in generalizing to healthy cohorts. Additional adjustment for eGFR and proteinuria did not materially attenuate validated associations overall, but this does not remove all CKD-related selection or transportability concerns.

Source: Rhee et al. 2022, Kidney International 101:814–823, DOI 10.1016/j.kint.2022.01.014, PMCID PMC8940669, https://pmc.ncbi.nlm.nih.gov/articles/PMC8940669/

## 3. Cross-study interpretation

| Study | Metabolite | Genetic evidence | Evidence class |
|---|---|---|---|
| JHS 2023 | N-oleoyl-glycine | rs324420 beta +0.54; p=5.7×10^-64 | Exact-variant association |
| JHS 2023 | N-oleoyl-serine | rs324420 beta +0.38; p=3.6×10^-32 | Exact-variant association |
| JHS 2023 | N-oleoyl-leucine | rs324420 p=0.29 | No nominal association |
| JHS 2023 | N-oleoyl-phenylalanine | rs324420 p=0.13 | No nominal association |
| CRIC White | Oleoyl glycine | rs324420 beta +0.39; p=1.7×10^-14 | Exact-variant association |
| CRIC Black | Oleoyl glycine | rs35686500 beta −0.34; p=8.2×10^-13 | Nearby-variant locus-level support |

### Synthesis

The convergent finding is not “FAAH affects every N-acyl lipid.” Rather, independent human cohorts support FAAH-locus associations with oleoylglycine, and JHS also reports a strong association with oleoylserine. JHS provides a useful internal specificity contrast because the same rs324420 signal was not nominally associated with oleoylleucine or oleoylphenylalanine.

The CRIC Black result must not be presented as a same-SNP rs324420 replication: it is a different nearby indel and its beta is coded to CAG, not the A allele at rs324420. CRIC is CKD-enriched. JHS and CRIC estimates are not pooled because metabolite scaling, cohort context, and model details are not yet harmonized.

## 4. Decision

- **GO:** report JHS rs324420–oleoylglycine/serine associations as strong human genetic evidence.
- **GO with qualification:** report CRIC White rs324420–oleoylglycine and CRIC Black nearby FAAH-locus support separately.
- **NO-GO:** call CRIC Black an exact rs324420 replication; infer identical effect alleles from beta signs across different variants; pool JHS, CRIC and McGurk betas; infer causal FAAH enzyme activity from association alone.
- **Next:** obtain the JHS and CRIC supplementary summary-statistic details, harmonize transformations and coded alleles, and examine whether any shared participants/cohort overlap exists before synthesis.


## 5. Pathway-specificity contrast within JHS: FAAH versus CYP4F2

The JHS paper provides an unusually useful internal contrast across the four measured N-oleoyl amino acids:

- FAAH/rs324420 is the sentinel locus for N-oleoylglycine (beta 0.54, p=5.7×10^-64, n=2,463) and N-oleoylserine (beta 0.38, p=3.6×10^-32, n=2,101).
- The same rs324420 marker is not nominally associated with N-oleoylleucine (p=0.29) or N-oleoylphenylalanine (p=0.13).
- Instead, CYP4F2 rs2108622 is reported for N-oleoylleucine (beta 0.44, p=5.7×10^-16, n=2,101) and N-oleoylphenylalanine (beta 0.47, p=2.9×10^-19, n=2,099). The paper also demonstrates CYP4F2-mediated hydroxylation of the latter two metabolites in vitro.

**Interpretation:** this supports a head-group-associated division of genetic and enzymatic signals in this JHS dataset: glycine/serine conjugates map to FAAH, while leucine/phenylalanine conjugates map to CYP4F2. It does not prove that FAAH has no biochemical role in leucine/phenylalanine metabolism, nor that rs324420 causally changes enzyme activity in vivo. A non-significant association is not evidence of zero effect; power, phenotype measurement and context still matter.

This comparison is stronger than describing the result simply as “FAAH substrate specificity”: it is a comparative human-genetic pattern with an accompanying in-vitro CYP4F2 mechanism for one metabolite subset. The mechanistic scope remains bounded by the authors' assays and the JHS design.

Source: Tanzo et al. 2023, JBC 299(6):104764, https://pmc.ncbi.nlm.nih.gov/articles/PMC10318452/ (Figure 2 and Results).

## 6. Refined hypothesis and falsification plan

**MOL-FAAH-002 (refined): Head-group-dependent genetic regulation of circulating N-oleoyl amino acids.**

Prediction: across independent cohorts with harmonized metabolite assays, FAAH-region variation should associate more consistently with N-oleoylglycine/serine than with N-oleoylleucine/phenylalanine, while CYP4F2 variation should show the complementary pattern for leucine/phenylalanine conjugates.

Falsification/weakening criteria:
1. The apparent FAAH-versus-CYP4F2 split disappears in independent cohorts after assay, allele and phenotype harmonization.
2. The same loci show no reproducible metabolite-specific pattern, or effects are explained by correlated metabolites/assay artifacts.
3. Functional assays using matched substrates and appropriate enzyme controls fail to reproduce the predicted differential metabolism.

Required next evidence: independent cohort summary statistics, effect-allele and transformation metadata, assay comparability, and functional work comparing all four substrates under matched conditions. Do not label the hypothesis validated on the basis of the discovery paper alone.


## 7. Source-level consistency check — JHS sample-size discrepancy (2026-12-12)

A source-provenance recheck shows that the two sample sizes may refer to different JHS analysis resources and should not be labelled a confirmed internal contradiction.

- The 2023 JBC paper states that **2,351 JHS participants** had targeted N-acyl amino-acid metabolomic profiling for its clinical phenotype analyses.
- The genetic-association Results passage reports **N=2,463** for rs324420–N-oleoylglycine and **N=2,101** for rs324420–N-oleoylserine (and phenotype-specific counts for CYP4F2 traits).
- A relevant earlier JHS whole-genome association study, Tahir et al. 2022 (DOI 10.1038/s41467-022-32275-3; PMID 35995766; PMCID PMC9395431), analysed 2,291 metabolite peaks in **2,466 JHS participants** and reports GWAS Catalog accession **GCST90104476**.
- This broader WGAS cohort is a plausible source context for a genetic-analysis N near 2,463, but the exact trait rows and linkage to Tanzo et al.'s results have not yet been verified.
- Tanzo et al. print the identifier **GCP000239**. Do not silently convert this to GCST000239 or GCST90104476. The superficially similar GCST000239 does not currently resolve as a matching JHS N-acyl amino-acid study.

**Audit decision:** retain all published estimates and sample sizes as reported, but classify the denominator relationship as **unresolved source linkage between distinct reported analysis sets**, not as a proven typographical error. The 2,351-person targeted LC-MS cohort and broader WGAS cohort must remain distinct unless sample/trait provenance is demonstrated.

### Required follow-up

1. Identify the exact reference 16 and source resource used for the JHS genetic analysis.
2. Inspect GCST90104476 metadata and summary statistics, if available, for the four exact N-acyl amino-acid traits.
3. Determine whether the exact rows reproduce rs324420 / rs2108622 estimates and reported sample sizes.
4. Resolve what GCP000239 denotes in the JBC paper; do not silently substitute another accession.
5. Keep the 2,351 and 2,463 denominators separately labelled until participant and phenotype provenance is confirmed.

See the dated accession/denominator provenance addendum in the technical source register.

### Scientific interpretation after this check

The head-group pattern remains a **published JHS association pattern**: FAAH/rs324420 is reported for glycine and serine conjugates, while CYP4F2/rs2108622 is reported for leucine and phenylalanine conjugates, with in-vitro CYP4F2 hydroxylation evidence for the latter two. However, the denominator inconsistency weakens confidence in the precision of the reported GWAS metadata and reinforces the need for source-data inspection. It does not by itself invalidate the reported association p-values, nor does it establish that they are correct.

### Sources checked

- Tanzo et al., JBC 2023, DOI: https://doi.org/10.1016/j.jbc.2023.104764; PMID 37121548; PMCID PMC10318452.
- Accessible article/preprint methods text: https://www.biorxiv.org/content/10.1101/2023.03.09.531581v1.full.pdf
- GWAS Catalog study referenced by the paper: GCP000239.
- CRIC independent oleoylglycine locus evidence: Rhee et al. 2022, https://pmc.ncbi.nlm.nih.gov/articles/PMC8940669/.


## 8. Primary-source recheck — published cohort denominator confirmed (2026-12-12)

The full-text article and PubMed record were rechecked directly. Both independently state that **2,351 JHS participants** had N-acyl amino-acid metabolomic profiling and were included in the study analyses. The Methods repeat the same denominator. The accessible preprint Methods also state 2,351.

The GWAS Results text nevertheless reports:
- N-oleoylglycine: rs324420 association with **n=2,463**.
- N-oleoylserine: rs324420 association with **n=2,101**.
- CYP4F2/rs2108622: N-oleoylleucine n=2,101 and N-oleoylphenylalanine n=2,099.

Therefore, the 2,463 value is not merely different from an abstract-level participant count: it exceeds the repeatedly stated metabolomics cohort size in the published Methods. Unless the authors used an additional cohort or a broader genotype/phenotype dataset not described in the paper, this is internally inconsistent. No such explanation has been verified.

### Consequence for the audit

- Treat n=2,351 as the published metabolomics cohort denominator.
- Treat n=2,463 for N-oleoylglycine as an unresolved source discrepancy.
- Do not silently replace n=2,463 with n=2,351.
- Do not infer the effective sample size from p-value, beta, allele frequency or another metabolite's N.
- The reported beta and p-value remain values transcribed from the paper; this denominator issue does not by itself invalidate them, but their summary-statistic provenance needs checking.
- N=2,101 and N=2,099 are below the cohort denominator and may reflect phenotype/genotype missingness or variant-specific filtering; the paper's exact per-trait N definitions still need confirmation.

### Methods context confirmed

The paper states that metabolite LC-MS peak areas were log-transformed, scaled to mean zero and standard deviation one, residualized on age, sex, batch and ancestry PCs 1–10, then inverse-normalized. Variant associations used fastGWA linear mixed models adjusted for age, sex, the genetic relationship matrix and PCs 1–10. This means the published GWAS beta is not a raw concentration-unit effect and must not be interpreted as one.

### Source access status

The article identifies GCP000239 as the location of JHS metabolite GWAS summary statistics. The GWAS Catalog summary-statistics index and documentation were checked, but the study-specific GCP000239 page/file was not retrievable through the current browser route. Thus, the exact summary-statistics file, its metadata and the sample-size field have **not** yet been inspected. This is a retrieval limitation, not evidence that the file is absent.

### Revised next actions

1. Retrieve the GCP000239 accession from the GWAS Catalog's study-level download route or FTP index.
2. Inspect metadata and all files for N-oleoylglycine, N-oleoylserine, N-oleoylleucine and N-oleoylphenylalanine.
3. Compare the file-level sample-size fields with the article's 2,351 cohort denominator and reported association Ns.
4. If the file itself reports 2,463, contact no one automatically; record the conflict and seek an authoritative correction or author clarification only after user approval.
5. Keep the public-facing result qualified until the discrepancy is resolved.

Sources:
- Final article full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC10318452/
- PubMed record, PMID 37121548: https://pubmed.ncbi.nlm.nih.gov/37121548/
- Preprint Methods: https://www.biorxiv.org/content/10.1101/2023.03.09.531581v1.full.pdf
- GWAS Catalog summary-statistics index: https://www.ebi.ac.uk/gwas/downloads/summary-statistics


## 9. Targeted metabolomics versus Catalog WGS-GWAS data access (2026-12-12)

Tanzo et al. 2023 describe two data-access routes that must not be conflated:

- The whole-genome association analysis leverages available JHS WGS data and cites GWAS Catalog submission ID GCP000239. The reported GWAS processing uses log-transformed, standardised, covariate-residualised and inverse-normalised LC-MS peak areas, followed by fastGWA mixed-model association testing.
- The targeted N-acyl amino-acid metabolomics summary statistics analysed in the paper are separately stated to be in the JHS dbGaP repository and available upon request through the respective study cohorts/corresponding author.

The targeted LC-MS profiling cohort is reported as n=2,351. The four per-trait genetic association sample sizes are reported as n=2,463 (N-oleoylglycine), n=2,101 (N-oleoylserine), n=2,101 (N-oleoylleucine at CYP4F2) and n=2,099 (N-oleoylphenylalanine at CYP4F2). Reference 16 identifies Tahir et al. 2022 as the prior JHS WGAS methods paper, but this does not establish exact participant overlap or resolve why the N-oleoylglycine GWAS n exceeds the stated targeted profiling cohort.

**Audit status:** the source/denominator linkage remains unresolved. Resolving GCP000239 to a GCST accession may identify the public WGS-GWAS resource, but it does not guarantee access to the four targeted N-acyl metabolomics summary-statistics files. No dbGaP data access, author contact, download or reanalysis has been undertaken.


## 10. dbGaP repository lead: phs002369 (2026-12-12)

A public dbGaP record identifies **phs002369.v1.p2, “Metabolomic Predictors of Insulin Resistance and Diabetes,”** as a metabolomics substudy of the Jackson Heart Study. Its study description says it includes JHS participants with metabolomics profiling and that available data will include metabolomics datasets and GWAS summary statistics. The JHS cohort/substudy index also lists phs002369, and the SSTR listing reports 2,697 overlapping subjects for the later phs002369.v2.p2 record.

This is a strong repository-level lead for the Tanzo 2023 N-acyl amino-acid data, but the public record inspected does not yet explicitly list N-oleoylglycine, N-oleoylserine, N-oleoylleucine or N-oleoylphenylalanine as variables or files. The exact current-version manifest and phenotype variable catalogue remain unverified.

Keep **phs002369 (metabolomics substudy)** distinct from **phs000964 (TOPMed JHS WGS)**. The latter's public study page describes the TOPMed WGS programme and is not, by itself, evidence that the four targeted N-acyl phenotypes are included.

**Revised next step:** inspect the current phs002369 phenotype dataset list, variable dictionaries and released file manifest for exact analyte names/aliases; determine public versus controlled access; only then reconcile sample counts against Tanzo's 2,351 targeted LC-MS participants and GWAS Ns. No controlled-access request, author contact, data download or reanalysis has been made.


## 11. Public dbGaP metadata check — limits and exact counts (2026-12-12)

The public dbGaP study page for **phs002369.v1.p2** reports **2,706 total consented subjects** and describes a JHS metabolomics substudy. It states that available data will include metabolomics datasets and GWAS summary statistics. This is not an analyte-specific sample count or proof that a particular target phenotype is released.

The SSTR report for **phs000964.v5.p1** lists **2,697 overlapping subjects** with **phs002369.v2.p2**. This is a study-set overlap count, not the 2,351 targeted LC-MS profiling count reported by Tanzo et al., and not the number of participants with any one of the four target analytes.

dbGaP documentation says phenotype datasets have associated data dictionaries and that public variable summaries can be inspected separately from individual-level phenotype values. Individual-level values may require Authorized Access. Direct retrieval of the legacy study page was blocked by browser verification and the FTP directory could not be read with the available web reader. The current dataset list, variable report, data dictionary and file manifest therefore remain uninspected.

**Verified:** phs002369 is a JHS metabolomics substudy; 2,706 consented subjects are reported; SSTR reports 2,697 overlap with phs000964.v5.p1.  
**Not verified:** presence or access status of N-oleoylglycine, N-oleoylserine, N-oleoylleucine or N-oleoylphenylalanine in any specific dataset/file.  
**No action taken:** no controlled-access request, author contact, download or reanalysis.

Next step: dbGaP Advanced Search → search phs002369 → select Phenotype Datasets → inspect the Variable Report and Data Dictionary for exact analyte names and aliases. Do not request controlled access without explicit user approval.

Sources:
- https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/study.cgi?study_id=phs002369.v1.p2
- https://www.ncbi.nlm.nih.gov/gap/sstr/report/phs000964.v5.p1
- https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/GetZip.cgi?zip_name=dbGaP_SubmissionPackage.zip
- https://pmc.ncbi.nlm.nih.gov/articles/PMC3965052/
- https://dbgap.ncbi.nlm.nih.gov/beta/search/


## 2026-12-12 correction — supersedes earlier denominator inference in Section 8

Section 8 above described the n=2,463 versus n=2,351 difference as potentially internally inconsistent unless an additional cohort or broader data resource could be identified. A subsequent source-level recheck identifies two separately described JHS data-access routes in Tanzo et al. 2023:

1. The WGS-based metabolite GWAS cites GWAS Catalog submission ID **GCP000239**. GWAS Catalog documentation says GCP is a submission ID and the corresponding public study accession must be obtained from the submission record as a GCST. The GCP-to-GCST mapping remains unresolved.
2. The targeted N-acyl amino-acid metabolomics summary statistics are separately described as uploaded to the JHS dbGaP repository and available upon request through the study cohorts/corresponding author. Public dbGaP metadata identifies **phs002369** as a JHS metabolomics substudy, but the exact phenotype datasets, variable dictionaries and file manifest have not yet been inspected.

This makes distinct analysis resources a plausible explanation for the different denominators, but it does not prove which resource produced each reported association or establish participant-level overlap. Therefore, the earlier Section 8 wording should not be read as a confirmed internal error. Retain the published values as reported and classify their source linkage as **unresolved**.

### Current denominator ledger

- **2,351:** targeted N-acyl amino-acid profiling cohort stated in Tanzo et al.
- **2,463:** reported rs324420–N-oleoylglycine GWAS N; source/trait linkage still unverified.
- **2,101:** reported rs324420–N-oleoylserine and rs2108622–N-oleoylleucine GWAS N.
- **2,099:** reported rs2108622–N-oleoylphenylalanine GWAS N.
- **2,466:** broader JHS WGAS participant count in Tahir et al. 2022; not proven to be the exact source/sample set for each Tanzo trait result.
- **2,706 / 2,697:** dbGaP phs002369 total consented subjects / reported overlap with phs000964.v5.p1, respectively; neither is an analyte-specific sample size.

### Next step and access boundary

Inspect phs002369 public phenotype dataset and variable metadata for the four exact analytes and aliases. Do not initiate controlled access, author contact, or data download requiring authorization without explicit user approval. A public study-level description is not proof that any one analyte is present in a specific dataset.

Sources:
- Tanzo et al. 2023: https://pmc.ncbi.nlm.nih.gov/articles/PMC10318452/
- GWAS Catalog Submission FAQs: https://www.ebi.ac.uk/gwas/docs/submission-faqs/
- dbGaP phs002369: https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/study.cgi?study_id=phs002369.v1.p2
- dbGaP Advanced Search help: https://dbgap.ncbi.nlm.nih.gov/search/help/


## 2026-12-12 update — distinguish dbGaP pairwise overlap counts

A public SSTR cross-check adds a further caution to the denominator audit. phs002369.v2.p2 has a reported overlap of **2,697** with phs000286.v3.p1 (JHS Cohort) and with phs000964.v5.p1 (TOPMed JHS), while its reported overlap with phs002463.v1.p1 (Natural Genetic Variation in the Human Genome) is **2,594**. These are pairwise study-set overlaps with different comparison studies, not metabolite-specific sample sizes. The classic phs002369.v1.p2 study record reports 2,706 consented subjects; do not treat that number or either overlap count as the denominator for a particular analyte.

The exact pht/phv accessions and variable dictionary for N-oleoylglycine, N-oleoylserine, N-oleoylleucine and N-oleoylphenylalanine remain unverified. The public Advanced Search and Public Files interfaces are documented as supporting study, phenotype dataset and variable discovery, but the live interface did not expose a retrievable variable listing in this audit. No evidence of absence should be inferred from that retrieval limitation.

Sources:
- https://www.ncbi.nlm.nih.gov/gap/sstr/report/phs000286.v3.p1
- https://www.ncbi.nlm.nih.gov/gap/sstr/report/phs000964.v5.p1
- https://www.ncbi.nlm.nih.gov/gap/sstr/report/phs002463.v1.p1
- https://ncbiinsights.ncbi.nlm.nih.gov/2026/09/16/dbgap-modernization-update/
