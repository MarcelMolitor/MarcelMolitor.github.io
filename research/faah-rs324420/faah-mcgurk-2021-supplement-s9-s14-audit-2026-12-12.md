# McGurk et al. 2021 — Supplementary Tables S9 and S14: access and interpretation audit

**Project:** MOL-FAAH-001  
**Review date:** 2026-12-12  
**Primary paper:** McGurk KA et al. *Human Molecular Genetics*. 2021;30(6):500–513. DOI: 10.1093/hmg/ddab002. PMID: 33437986. PMCID: PMC8101358.  
**Full text:** https://pmc.ncbi.nlm.nih.gov/articles/PMC8101358/  
**Supplement file named by PMC:** `hmg-2020-ez-00502_mcgurk_suppl_clean_ddab002.docx`

## 1. Confirmed from the article text

The study measured nine NAEs and 16 ceramides in plasma from 999 members of 196 British Caucasian families using targeted UPLC–tandem mass spectrometry. The family-based GWAS used a mixed linear model to account for family structure. Lipid concentrations were covariate-adjusted and standardised for genetic association analyses.

The paper reports:
- rs324420 (FAAH missense C385A / P129T) associations at conventional GWAS significance for DHEA, LEA, PEA and VEA, and for sumNAE.
- An average effect of approximately 0.23 SD per A allele and approximately 3% of variation explained in the associated NAE traits.
- OEA was suggestive, not genome-wide significant: P = 5.80 × 10^-5.
- Genotype counts in the lipidomics cohort: AA = 51, AC = 310, CC = 638 (total 999).
- Figure 3B displays standardised residuals by genotype, not raw concentration values.

Primary text source: PMC article, Results and Statistical analysis sections:
https://pmc.ncbi.nlm.nih.gov/articles/PMC8101358/

## 2. Important table-numbering issue for S9

The main article cites Supplementary Table S9 in two contexts:
1. In the paragraph describing FAAH/NAE GWAS associations (Results, “Heritability and GWAS associations of signalling lipid species”).
2. In the two-sample Mendelian-randomisation/PheWAS context, where the authors state that associations between NAE-associated SNPs and external disease/metabolic phenotypes are shown in Table S9.

Because the same table number is referenced in both places, its actual headings, sections and rows must be inspected directly before assigning it a single purpose. Do not assume S9 is exclusively the per-lipid GWAS result table or exclusively a PheWAS table based on a single in-text citation.

## 3. What S14 is intended to provide

The Results text explicitly describes Supplementary Table S14 as the **unadjusted plasma concentrations split by FAAH rs324420 genotype** for NAE species that associated to GWAS significance with FAAH.

This is distinct from:
- the covariate-adjusted, standardised residuals used in Figure 3B;
- the standardised per-allele GWAS effect estimates;
- raw concentration values for all nine NAE species.

The numerical cells, units, summary-statistic format, missingness and genotype-specific sample counts in S14 have not yet been transcribed or independently checked in this audit.

## 4. Supplement access outcome

PMC full text identifies a 1.3 MB DOCX supplementary file and links to it. The browser retrieval path currently presents an anti-automation verification page; the newer PMC cloud service documentation describes a replacement AWS-based file distribution system, but the exact article-version object listing and supplementary object have not been independently retrieved in this session.

Therefore:
- No values from S9 or S14 are represented here as directly extracted.
- Figure 3 approximate plotted values must not be substituted for S14.
- Previously noted beta/p-value values should be treated as provisional until matched to the exact supplementary table headers and rows.
- The next reproducible step is to obtain the DOCX from the publisher/PMC cloud path, record its checksum and version, parse the tables, and cross-check each value against the article text and figure.

## 5. Interpretation and analysis safeguards

- DHEA in this paper means N-docosahexaenoyl ethanolamide, not dehydroepiandrosterone.
- The A allele is associated with higher circulating NAE levels in this cohort; this does not prove that every NAE species is significantly associated.
- The unadjusted genotype-group concentrations in S14 are descriptive and must not be interpreted as adjusted causal effects.
- Family relatedness was handled in the GWAS model; genotype group counts are participant counts, not necessarily independent unrelated observations.
- Do not infer individual-level distributions, medians, standard deviations or confidence intervals from Figure 3B.
- Do not pool lipid species or combine these results with conventional cholesterol/triglyceride outcomes or PET tracer binding.

## 6. Current decision

**GO:** use the article text and reported main-results findings as a verified narrative evidence summary.

**CONDITIONAL GO:** quantitative extraction of S9/S14 after the actual DOCX has been obtained and hashed.

**NO-GO:** numeric S14 reconstruction from the figure, meta-analysis based on unharmonised values, or claiming the supplementary tables have already been fully audited.


## 7. Clarification from the full article text (2026-12-12)

The article explicitly uses **the same Supplementary Table S9 for two linked but distinct purposes**:
- the FAAH–NAE GWAS results (Results, “Heritability and GWAS associations of signalling lipid species”);
- phenotype lookups for NAE-associated SNPs used to assess the specificity of proposed Mendelian-randomisation instruments (Results, “Two-sample Mendelian randomization analyses”).

This is not evidence of a numbering error. It means S9 should be parsed by its internal sections/column headers and not treated as a single homogeneous result table. The separate CER PheWAS material is referred to in the main text as Table S11(B).

The article's Methods also state that plasma NAE concentrations are reported in **pg/ml** (whereas ceramide relative abundance is reported in pmol/ml). This gives the expected unit context for S14, but the table's exact row labels, summary-statistic columns and values still require direct DOCX inspection.

PMC article evidence: https://pmc.ncbi.nlm.nih.gov/articles/PMC8101358/ (Results and Methods; Supplementary Material link).


## 8. Direct extraction of S9 and S14 completed from the Oxford-hosted supplement (2026-12-12)

A complete publisher/university-hosted copy of the supplementary PDF was located at:
https://ora.ox.ac.uk/objects/uuid:411f8f53-5771-4738-a698-5cfe66876637/files/rxk81jk60q

This changes the earlier access status: the actual tables are now directly readable and the key rows have been transcribed below. The file is the paper's supplementary material; a local file checksum has not yet been generated, so provenance is URL/version documented but not byte-hash archived.

### Table S9A — rs324420 rows

The table heading is “Significant GWAS associations for N-acyl ethanolamine species.” Columns: Lipid, Chr, SNP, Position, A1, A2, MAF, Beta, SE, P-value.

| Lipid | SNP | A1 | A2 | MAF | Beta | SE | P |
|---|---|---:|---:|---:|---:|---:|---:|
| DHEA | rs324420 | A | C | 0.20 | 0.30 | 0.053 | 2.15×10^-8 |
| LEA | rs324420 | A | C | 0.20 | 0.31 | 0.055 | 1.01×10^-8 |
| PEA | rs324420 | A | C | 0.21 | 0.30 | 0.051 | 5.30×10^-9 |
| VEA | rs324420 | A | C | 0.20 | 0.31 | 0.049 | 1.24×10^-10 |
| sumEA | rs324420 | A | C | 0.21 | 0.32 | 0.053 | 1.36×10^-9 |

S9B annotates rs324420's variant allele as **A**, missense. The reported position is 46870761, which corresponds to a different genome assembly coordinate than GRCh38 chr1:46405089; do not compare coordinates without assembly harmonization. The paper's own text identifies the variant as C385A / P129T.

S9C contains eQTL and prior-association annotations, including GTEx and Gene Atlas PheWAS columns. Thus the S9 references in the main text can be reconciled: S9A is the lipid GWAS table, while S9C provides prior-association/PheWAS context. It is not a single homogeneous table.

### Table S14 — unadjusted genotype-group concentrations

Units: pg/ml. Values are mean and standard error (SE); sample counts are listed per genotype group.

| Genotype | n | PEA mean (SE) | VEA mean (SE) | DHEA mean (SE) | LEA mean (SE) |
|---|---:|---:|---:|---:|---:|
| AA | 51 | 2193.62 (219.39) | 358.10 (50.57) | 519.08 (72.07) | 792.31 (88.13) |
| AC | 310 | 2015.33 (81.77) | 286.22 (17.16) | 379.23 (17.04) | 661.01 (30.99) |
| CC | 638 | 1792.92 (50.96) | 227.21 (8.70) | 321.07 (9.99) | 583.94 (18.92) |

For all four NAE species, the unadjusted group means show the same ordering AA > AC > CC. Descriptively, AA/CC mean ratios are approximately:
- PEA: 1.22
- VEA: 1.58
- DHEA: 1.62
- LEA: 1.36

These ratios are descriptive calculations from unadjusted means only. They are not adjusted genetic effect estimates, confidence intervals, causal effects or evidence of a linear per-allele dose response. The much smaller AA group (n=51) has substantially larger SEs.

### Corrected access/status decision

- **S9 key FAAH rows:** directly extracted.
- **S14 all four genotype groups:** directly extracted.
- **S9 table architecture:** resolved (A GWAS rows; B variant annotation; C eQTL/prior-association/PheWAS context).
- **File checksum:** pending; no checksum claimed.
- **Independent reanalysis:** not performed; this is a transcription and descriptive audit.

**Decision:** GO for using the extracted values in a transparent evidence table with their unadjusted/adjusted status explicit. NO-GO for treating S14 as causal or using its raw group means as a substitute for the family-based GWAS model.
