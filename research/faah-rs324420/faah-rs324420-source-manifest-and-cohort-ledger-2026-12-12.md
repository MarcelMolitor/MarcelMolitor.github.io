# FAAH rs324420 — source manifest and cohort ledger

**Checked:** 2026-12-12  
**Workstream:** MOL-FAAH-001  
**Purpose:** exact-source register for the 30-day execution package. This is a literature-source audit, not a new participant-level analysis.

## Evidence register

| Study | Cohort / sample | Trait | Variant and result | Evidence classification | Important boundary |
|---|---|---|---|---|---|
| McGurk et al. 2021, DOI 10.1093/hmg/ddab002 | 999 participants from 196 British families; targeted plasma LC-MS/MS | Four NAEs: DHEA, LEA, PEA, VEA; plus sumNAE | rs324420-A per-allele beta about +0.23 SD across associated NAE species; Supplement S9A reports DHEA beta .30 (SE .053, p=2.15e-8), LEA .31 (.055, p=1.01e-8), PEA .30 (.051, p=5.30e-9), VEA .31 (.049, p=1.24e-10), sumEA .32 (.053, p=1.36e-9) | Published same-variant association | DHEA here means N-docosahexaenoyl ethanolamide. S14 concentrations are unadjusted genotype-group means; do not treat as adjusted causal effects. |
| Feofanova et al. 2020, DOI 10.1016/j.ajhg.2020.09.003 | HCHS/SOL discovery n=3,926; ARIC EA replication n=1,509 | N-oleoyltaurine | rs324420; HCHS/SOL MAF .319, beta +.28, p=2.05e-31; ARIC MAF .202, beta +.19, p=5.84e-5 | Same metabolite / same rsID cross-cohort generalized-effect result under authors' pre-specified rule | Authors require replication p<=2.48e-4 in an EA dataset and consistent direction. The M/O allele-pair column is A/C but article text does not define whether that ordering is the dosage/effect allele; named nucleotide direction remains unresolved from main table. Platforms differ (Metabolon HD4 vs HD3); do not pool betas without scale harmonization. |
| Tanzo et al. 2023, JBC 299(6):104764, PMCID PMC10318452 | Jackson Heart Study; n=2,463 for N-oleoylglycine and n=2,101 for N-oleoylserine | N-acyl amino acids | rs324420: N-oleoylglycine beta .54, p=5.7e-64; N-oleoylserine beta .38, p=3.6e-32 | Published exact-rsID associations in one cohort | Effect allele and exact phenotype scale still require source summary-statistic metadata before beta harmonization. These are not NAEs. |
| CRIC 2022, DOI 10.1016/j.kint.2022.01.014, PMCID PMC8940669 | 822 White and 687 Black participants with CKD | Oleoylglycine | White: rs324420 C/A, CAF .21 (second allele A), beta +.39, SE .05, p=1.7e-14. Black: rs35686500 C/CAG, CAF .58 (second allele CAG), beta -.34, SE .05, p=8.2e-13 | Exact rs324420 association in White subgroup; nearby FAAH-locus association in Black subgroup | Black subgroup signal is a different indel, not rs324420 replication. CKD-enriched cohort; not general-population transportability. |
| Javidnia et al. 2026, medRxiv DOI 10.64898/2026.09.08.26362514, version 2 | Multiple public GWAS / protein datasets | BDNF and dementia-related outcomes | FAAH rs324420 Wald-ratio beta -0.05 (95% CI -0.09 to -0.02), nominal p=.005, BH-adjusted p=.037 for BDNF; no association with AD, vascular dementia or all-cause dementia in reported analyses | Preprint-only secondary hypothesis branch | Single-SNP MR; OEA proxy rather than direct AEA GWAS; no convincing colocalization; exact v2 supplement extraction still pending. Do not merge with lipid-association evidence. |

## Cohort independence and overlap

- HCHS/SOL and ARIC are separate cohorts in the Feofanova discovery/replication design. ARIC also appears in other metabolomics publications; the same ARIC participants must not be counted as new independent replication each time.
- CRIC is a separate CKD cohort from HCHS/SOL and ARIC. Its White subgroup tests rs324420 directly; its Black subgroup uses a nearby indel and is locus-level evidence only.
- JHS is a separate cohort from CRIC and from HCHS/SOL/ARIC. Verify exact JHS sample overlap and summary-statistic source before any pooled estimate.
- McGurk's British family cohort is distinct from the above named cohorts based on the study descriptions; any sample overlap should still be checked if a future meta-analysis includes additional consortia datasets.

## Exact-source verification notes

### Feofanova et al. 2020
- Main text: https://pmc.ncbi.nlm.nih.gov/articles/PMC7675000/
- Table 1 N-oleoyltaurine row: rs324420, HCHS/SOL MAF .319 / beta .28 / p 2.05e-31; ARIC MAF .202 / beta .19 / p 5.84e-5.
- Replication rule: p<=2.48e-4 in either European-ancestry replication dataset and consistent direction between discovery and replication.
- Main table lists M/O A/C but does not define the coding in the inspected text. Preserve as unresolved until supplement/summary statistics are checked.
- The study reports different Metabolon platform generations for HCHS/SOL and ARIC; raw scale equivalence is not assumed.

### CRIC 2022
- Main text: https://pmc.ncbi.nlm.nih.gov/articles/PMC8940669/
- Table 2 oleoylglycine row: rs324420 C/A at chr1:46405089, CAF .21, beta .39, SE .05, p 1.7e-14 in White participants; rs35686500 C/CAG at chr1:46414344, CAF .58, beta -.34, SE .05, p 8.2e-13 in Black participants.
- Table footnote explicitly defines CAF as frequency of the second allele listed. Thus the coded alleles are A and CAG respectively.
- Study sample includes CKD patients; metabolomics used LC-MS on fasting plasma. Do not assume general-population transportability.

### McGurk et al. 2021
- Main text: https://pmc.ncbi.nlm.nih.gov/articles/PMC8101358/
- Supplement S9A identifies A1=A and A2=C for rs324420 and reports the NAE estimates above. Main text states A allele corresponds to about +0.23 SD per allele for associated NAEs.
- Supplement S14 reports unadjusted genotype-stratified concentrations. These are descriptive and not adjusted estimates.

## Current synthesis

The evidence supports multiple circulating N-acyl lipid associations at the FAAH locus, but the phenotype families must remain distinct:
1. NAEs (McGurk).
2. N-acyl amino acids (JHS and CRIC).
3. N-acyl taurine (HCHS/SOL and ARIC).

The best documented same-metabolite / same-rsID cross-cohort pattern currently is N-oleoyltaurine in HCHS/SOL and ARIC, with the authors' own generalized-effect replication criterion met. The named nucleotide direction and cross-platform scale comparability remain unresolved. Oleoylglycine has independent exact-rsID support in JHS and the CRIC White subgroup; the CRIC Black subgroup adds nearby-locus evidence, not same-variant replication.

## Prohibited overclaims

- Do not claim a single FAAH effect replicated across all three lipid classes.
- Do not pool beta estimates across NAE, N-acyl amino acid and N-acyl taurine phenotypes.
- Do not call rs35686500 the same variant as rs324420.
- Do not count multiple ARIC publications using the same cohort as independent replications.
- Do not infer clinical outcomes, treatment response or disease causality from these metabolite associations.
- Do not describe the 2026 dementia MR preprint as peer reviewed or as evidence of dementia risk.

## Next source-level actions

1. Obtain Feofanova Supplementary Table S5 and source GWAS summary-statistic metadata to resolve the rs324420 A/C dosage coding and transformations in both cohorts.
2. Obtain JHS summary-statistic metadata for effect allele, phenotype scale, and sample provenance.
3. Preserve CRIC coded-allele interpretation exactly as defined by its table footnote.
4. Obtain exact version-2 medRxiv supplement for the BDNF branch; until then, leave its instrument/colocalization audit incomplete.
5. Produce no pooled meta-analysis until phenotype scale, effect allele, ancestry, cohort overlap and covariates are compatible.


## Addendum — Feofanova source-table interpretation (2026-12-12)

The full PMC article was re-opened and the N-oleoyltaurine row and methods were checked directly.

- Table 1 labels the allele pair column **M/O** and lists A/C for rs324420. The row gives HCHS/SOL MAF .319, beta +.28, p=2.05e-31; ARIC MAF .202, beta +.19, p=5.84e-5.
- The main-text methods state that the discovery-stage HCHS/SOL phenotype was adjusted for age, sex, eGFR, recruitment centre, five genetic PCs and Hispanic/Latino background group, then inverse-normal transformed; additive genetic models were fitted. Three random-effect terms accounted for kinship, household and census block group.
- ARIC replication used 1,509 European-ancestry participants. The main article reports a different Metabolon platform generation for ARIC (HD3, 2014) versus HCHS/SOL (HD4, 2017).
- The authors' generalized-effect criterion required replication p<=2.48e-4 in an EA replication dataset and consistent effect direction. The N-oleoyltaurine row meets the reported criterion.
- Table S5 is described by the paper as the supplementary table covering the 202 replication associations used in the generalized-effect assessment (95 TwinsUK and 107 ARIC associations, with 53 potential pairs in both). It is therefore an important replication-source table, but it should not be casually described as the raw full GWAS summary-statistics file.
- The inspected main article does not expand the M/O abbreviation or explicitly say in its N-oleoyltaurine row which nucleotide is the effect/dosage allele. A/C plus MAF values are suggestive but not sufficient on their own to label the positive beta as A-allele or C-allele effect. Preserve the nucleotide effect direction as **unresolved** pending the actual S5 file's field definitions and/or source association metadata.
- No numerical S5 row-level allele harmonization was completed in this pass because the supplementary workbook itself was not successfully retrieved. This remains an open action, not a completed extraction.

Primary source: Feofanova et al. 2020, https://pmc.ncbi.nlm.nih.gov/articles/PMC7675000/ (Methods, Replication Analysis and Table 1).


## Addendum — independent CLSA N-oleoyltaurine signal and allele triangulation (2026-12-12)

A separate GWAS source was identified in the Chen et al. 2023 Nature Genetics metabolome atlas (DOI 10.1038/s41588-022-01270-1; PMCID PMC7614162). The study used the Canadian Longitudinal Study on Aging (CLSA), comprising 8,299 unrelated European-ancestry participants overall; the GWAS Catalog trait accession GCST90199912 for N-oleoyltaurine lists a phenotype sample size of 7,375.

- The GWAS Catalog/Open Targets trait listing identifies GCST90199912 as N-oleoyltaurine levels, sample size 7,375, CLSA, Chen et al. 2023.
- The rs324420 association is listed with effect allele A and p=3×10^-35 in a GWAS Catalog-derived variant summary. A separate metabolite-ratio resource linked to GCST90199912 reports rs324420 A as effect allele, C as reference allele, and the numerator (N-oleoyltaurine) beta +0.239 (SE 0.019). The ratio beta shown on that page is a distinct trait (N-oleoyltaurine / margarate) and must not be substituted for the metabolite-level beta.
- The Chen study describes 8,299 unrelated European CLSA participants, Metabolon HD4 plasma profiling, and batch-normalized metabolite levels. This is a separate cohort from HCHS/SOL and ARIC as described in the Feofanova 2020 paper.
- The CLSA finding therefore provides independent cohort-level support for an rs324420-A / N-oleoyltaurine association. It is not a reanalysis of the Feofanova data. Do not call it a fully harmonized replication until phenotype assay identity, model scale, allele coding, variant build/position and summary-statistic provenance have been checked directly in the downloaded GCST file.
- The same Chen paper also provides the full supplementary workbook (19.6 MB) and deposits GWAS summary statistics under European accessions GCST90199621–GCST90201020. The exact GCST90199912 summary-statistics file has not yet been downloaded or checksum-verified in this pass.

Primary sources:
- Chen et al. 2023: https://pmc.ncbi.nlm.nih.gov/articles/PMC7614162/
- GWAS Catalog accession: https://www.ebi.ac.uk/gwas/studies/GCST90199912
- N-oleoyltaurine trait overview: https://platform.opentargets.org/disease/EFO_0800337
- Metabolite-ratio data page (numerator and ratio must be kept distinct): https://metabolite-ratio-app.unil.ch/ratio/GCST90199912_GCST90200459

## Updated interpretation

N-oleoyltaurine now has three relevant evidence layers:
1. HCHS/SOL discovery and ARIC replication in Feofanova et al. 2020 (same rsID and metabolite; generalized-effect rule met).
2. A separate CLSA European-ancestry GWAS in Chen et al. 2023 (GCST90199912; rs324420-A reported as effect allele in catalog-derived resources).
3. A ratio analysis derived from the CLSA metabolite GWAS that reports the N-oleoyltaurine numerator association separately from the metabolite-ratio association.

This materially strengthens the case for a recurring FAAH–N-oleoyltaurine genetic signal across distinct cohorts, while leaving direct harmonization and independent reanalysis outstanding.


## Addendum — CLSA N-oleoyltaurine effect-allele triangulation (12 Dec 2026)

A metabolite-ratio resource page indexed under numerator accession GCST90199912 reports the rs324420 numerator-metabolite association for N-oleoyltaurine with effect allele A, reference allele C, beta +0.239, SE 0.019 and MAF 0.213. It reports position 46,870,761 (GRCh37-style coordinate), consistent with the older-build representation of rs324420; do not compare this coordinate directly with GRCh38 position 46,405,089 without explicit build conversion. The same page separately reports a ratio beta (+0.299) for N-oleoyltaurine/(R)-3-hydroxybutyrylcarnitine. That ratio beta is not the metabolite-level beta and must never be substituted for it.

**Interpretation:** this strengthens the working allele-direction assignment for the CLSA N-oleoyltaurine numerator association: A is reported as the effect allele and beta is positive in this derived resource. It does not yet complete original-file harmonisation. The underlying GCST90199912 GWAS-SSF file and metadata were not downloaded, checksum-verified or inspected directly in this pass; the metabolite-ratio resource is a secondary derived presentation. The reported MAF .213 is also not automatically interchangeable with the earlier catalog summary MAF or cohort allele frequency until its definition/sample subset is confirmed.

**Retrieval attempt:** GWAS Catalog documentation confirms that GCST files are stored in accession-specific FTP directories and that harmonised files, where available, use forward-strand alleles and standard genome build. The guessed direct file path could not be retrieved via the available browser/download route. Record this as a blocked direct-file retrieval, not as evidence that the file is absent. Next action: open the GCST90199912 study page, follow its actual FTP link, inspect its YAML metadata and original/harmonised file names, then extract rs324420 by rsID or chr:pos and checksum the downloaded file.

Sources: metabolite-ratio page for GCST90199912 numerator and ratio fields (https://metabolite-ratio-app.unil.ch/ratio/GCST90199912_GCST90199930); GWAS Catalog summary-statistics access documentation (https://www.ebi.ac.uk/gwas/docs/methods/summary-statistics/).


## JHS denominator/source provenance note — 12 December 2026

Tanzo et al. report 2,351 participants with targeted N-acyl amino-acid profiling and larger phenotype-specific N values for the genetic associations. A separate earlier JHS WGAS (Tahir et al. 2022; N=2,466; GCST90104476) is a plausible genetic-source context, but no exact trait-row crosswalk has been verified. Keep the denominators distinct and do not call the difference a typographical error. See `jhs-gwas-accession-denominator-provenance-addendum-2026-12-12.md`.
