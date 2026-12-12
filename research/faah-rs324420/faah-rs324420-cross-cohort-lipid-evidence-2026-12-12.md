# FAAH rs324420 — cross-cohort lipid evidence update

- Date: 2026-12-12
- Workstream: FAAH rs324420
- Scope: literature synthesis of human circulating lipid associations; no new genotype or metabolomics analysis performed.
- Evidence stage: published association evidence; not a new discovery by MOLITOR Research.
- Revision: source-table verification corrected the HCHS/SOL and ARIC beta/MAF transcription; CRIC oleoylglycine evidence added; HCHS/SOL–ARIC replication criteria rechecked against full article text.

## Executive finding

The strongest defensible interpretation is that the FAAH locus, including rs324420, is associated with multiple circulating N-acyl lipid species across human cohorts. The measured metabolites differ by study, so the results support a broader FAAH-lipidome signal rather than replication of one single metabolite across all cohorts.

Two same-metabolite cross-cohort patterns are now visible:
- N-oleoyltaurine: rs324420 association in HCHS/SOL and ARIC, with the same rsID reported in both.
- Oleoylglycine / N-oleoylglycine: rs324420 association in the Jackson Heart Study (JHS), and an independent FAAH-locus association in the Chronic Renal Insufficiency Cohort (CRIC). In CRIC, the Black cohort's associated marker is a different nearby indel, not rs324420 itself.

## Evidence map

| Cohort / study | Sample | Reported FAAH-locus result | Interpretation |
|---|---:|---|---|
| British family NAE GWAS (McGurk et al., 2021) | 999 participants, 196 families | rs324420 associated at GWAS significance with DHEA, PEA, LEA, VEA and sumNAE | Direct NAE evidence in a family-based cohort |
| JHS N-acyl amino-acid GWAS (2023) | N=2,463 for N-oleoylglycine; N=2,101 for N-oleoylserine | rs324420: N-oleoylglycine p=5.7×10⁻⁶⁴, β=0.54; N-oleoylserine p=3.6×10⁻³², β=0.38 | Strong association for two distinct N-acyl amino acids; beta allele coding not explicit in the inspected article passage |
| CRIC metabolomics GWAS (2022) | 822 White and 687 Black participants with CKD | Oleoylglycine: White cohort rs324420 C/A, CAF=0.21, β=0.39, SE=0.05, p=1.7×10⁻¹⁴; Black cohort nearby rs35686500 C/CAG, CAF=0.58, β=−0.34, SE=0.05, p=8.2×10⁻¹³ | Independent FAAH-locus / same-metabolite support; not the same index variant in both ancestry groups |
| HCHS/SOL and ARIC metabolomics GWAS (2020) | HCHS/SOL n=3,926; ARIC n=1,509 | N-oleoyltaurine, rs324420: HCHS/SOL MAF=0.319, β=0.28, p=2.05×10⁻³¹; ARIC MAF=0.202, β=0.19, p=5.84×10⁻⁵ | Same-metabolite, same-rsID cross-cohort association; ARIC meets the study's generalized-effect replication threshold; beta allele coding remains unresolved from inspected table |
| Han Chinese serum metabolome GWAS (2025) | pooled discovery cohorts; N=2,887 for this trait | rs324420-A associated with N-myristoylglycine, β=0.79, p=1.34×10⁻¹⁰⁷ | Strong discovery association; N-myristoylglycine is not among the four metabolites explicitly reported as replicated in the independent GNHS cohort |

## Allele-coding audit — current limits

### CRIC

The CRIC Table 2 explicitly labels the frequency column as CAF (coded allele frequency), and its footnote states that CAF refers to the second allele listed for each SNP. Therefore:
- White cohort rs324420 C/A: coded allele A, CAF=0.21, beta=+0.39, SE=0.05, p=1.7×10⁻¹⁴.
- Black cohort rs35686500 C/CAG: coded allele CAG, CAF=0.58, beta=−0.34, SE=0.05, p=8.2×10⁻¹³.

The two rows use different variants and different allele representations. Do not compare the signs as if they were effects of the same allele at the same SNP. The authors define cross-cohort sharing by a corresponding association within 500 kb at p<0.001; this is locus-level evidence, not same-rsID replication. CRIC metabolite values were log2-transformed, then residualized for age, sex, metabolite PCs and genetic PCs before GWAS. The cohort was enriched for CKD.

### HCHS/SOL and ARIC

The inspected Table 1 provides the allele pair A/C in its M/O column, followed by MAF, beta and p-value for each cohort. The article text does not define the M/O abbreviation or explicitly identify the allele to which beta is coded. Crucially, the Methods state that a 'generalized effect' required p≤2.48×10⁻⁴ in at least one European-ancestry replication dataset AND consistent effect direction between discovery and replication. Since N-oleoyltaurine is listed in Table 1 as a generalized-effect association and ARIC meets the p threshold, the authors' analysis therefore supports directionally consistent effects across HCHS/SOL and ARIC under their internal allele coding. What remains unresolved from the published table alone is which nucleotide (A or C) is the coded effect allele. Thus we can report the authors' direction-consistency conclusion, but cannot yet translate the beta sign to a named nucleotide or harmonize it with other papers. The paper's HCHS/SOL association workflow uses inverse-normal transformed metabolite residuals and a linear mixed model; ARIC is an independent replication cohort.

### JHS

The inspected article reports rs324420 as chr1:46405089 C>A and gives beta values for N-oleoylglycine and N-oleoylserine. The inspected passage does not explicitly identify the beta's coded allele. Treat beta direction as unresolved until the underlying GWAS summary-statistic metadata are checked.

### Han Chinese cohort

The article reports an rs324420-A association for N-myristoylglycine. The effect allele and phenotype transformation should still be confirmed from the underlying summary-statistic record before cross-study beta harmonization.

## HCHS/SOL–ARIC table correction and interpretation

The published Table 1 header gives the order MAF, Beta, p Value for each cohort. For N-oleoyltaurine the row reads:
- HCHS/SOL: MAF 0.319; beta 0.28; p=2.05×10⁻³¹.
- ARIC: MAF 0.202; beta 0.19; p=5.84×10⁻⁵.

An earlier internal version transcribed the MAF values as betas. That was incorrect and is corrected here. The paper's replication section defines generalized effect using p≤2.48×10⁻⁴ in either European-ancestry replication dataset and consistent direction in discovery and replication. ARIC's p=5.84×10⁻⁵ meets that criterion. The authors describe the discovery population as Hispanic/Latino and the ARIC replication population as European ancestry. Since the beta allele coding remains unresolved from the inspected table, the article's own generalized-effect designation should be reported, but independent direction harmonization should wait for the supplement or summary statistics.

## CRIC interpretation controls

CRIC participants had chronic kidney disease and the study was enriched for CKD-related metabolic correlates. Its result is valuable independent locus/trait support, but transportability to a general healthy population should not be assumed. The CRIC authors report that association strengths were not attenuated after additional adjustment for eGFR and proteinuria.

## Important interpretation controls

1. DHEA in the British NAE paper means N-docosahexaenoyl ethanolamide, not steroid dehydroepiandrosterone.
2. These are chemically distinct lipid endpoints: NAEs, N-acyl amino acids and N-acyl taurine. Do not combine their effect sizes or call them a single replicated phenotype.
3. JHS and CRIC provide same-metabolite oleoylglycine support at the FAAH locus, but the CRIC Black-cohort marker differs from rs324420. Treat this as locus-level support rather than identical-variant replication across all groups.
4. The HCHS/SOL–ARIC N-oleoyltaurine association is the clearest same-metabolite, same-rsID cross-cohort result identified in this review. Cohort-specific effect estimates should not be pooled without harmonized alleles, phenotype units, transformations and covariates.
5. The Han Chinese N-myristoylglycine result remains a discovery-set association in this synthesis; do not describe it as independently replicated. The paper's replication section reports 115 metabolites also measured in GNHS, with 12 showing genome-wide significant signals; N-myristoylglycine is not listed among the four specifically named replicable metabolite findings.
6. rs324420 is the missense C385A / Pro129Thr variant. Allele orientation must be harmonized before comparing reported betas across papers.

## Existing FAAH-region LD evidence

A targeted literature search identified one directly reported pairwise LD estimate involving rs324420: Müller et al. (2010) reported r²=0.69 between rs324420 and rs2295632 in their combined German childhood-obesity family analysis (603 families). rs2295632 is described as a 3′-region / 3′UTR variant in FAAH. The combined family analysis reported nominal associations for both markers (p=0.02 and p=0.03) and a nominal haplotype association (p=0.0387). The separate adult-obesity analyses did not show an association for these variants.

Interpretation limits:
- This r² estimate is specific to the study's German family sample and should not be treated as a universal LD value or transferred to HCHS/SOL, ARIC, JHS, CRIC or the British NAE cohort.
- The study investigated childhood obesity, not circulating N-acyl lipids. It establishes a previously reported local correlation between two FAAH variants, not that rs2295632 explains the lipid associations.
- The paper's combined association results were nominal and the independent family subset did not reproduce the initial signal; this is not strong evidence for an obesity effect.
- A population-specific LD calculation using current reference haplotypes (for example 1000 Genomes through LDlink or Ensembl) and, ideally, cohort-specific genotypes is still required before tagging or fine-mapping conclusions.

## AZGP1 status

No direct rs324420–AZGP1 eQTL or pQTL association was established in this literature pass. A previously checked deCODE plasma-protein query returned a non-significant rs324420 result for AZGP1 (β=-0.0092, p=0.393522, N=35,939). A targeted web search in this update did not identify a direct rs324420–AZGP1 result; this is not a comprehensive negative result and does not establish absence of an AZGP1 relationship.

The exploratory AZGP1 knockout/rescue observation in the user's cellular work is a separate evidence stream. It must not be presented as evidence that rs324420 alters AZGP1 in humans.

## Next decisive analyses

- Retrieve the HCHS/SOL supplementary Table S5 or underlying GWAS summary rows for rs324420 and N-oleoyltaurine; resolve the M/O definition and named beta-coded nucleotide in both HCHS/SOL and ARIC. The main article already confirms direction consistency by its generalized-effect criterion.
- Calculate population-specific LD between rs324420, rs2295632 and other FAAH-region variants in 1000 Genomes reference panels; then seek cohort-specific genotype-level LD where access permits.
- Retrieve JHS summary-statistic metadata for N-oleoylglycine and N-oleoylserine; identify effect allele and phenotype scale.
- Check CRIC supplementary Table S1 / fine-mapping rows for FAAH locus, and retain its variant-specific allele representation.
- Obtain Han Chinese GWAS summary-statistic metadata for rs324420 and N-myristoylglycine.
- Only after allele and scale harmonization, assess whether any quantitative cross-study synthesis is defensible.
- Search a defined set of human plasma pQTL/eQTL resources for AZGP1 with explicit variant or LD-proxy matching; report each resource and ancestry rather than infer a null from an unsuccessful search.
- Keep FAAH→N-acyl lipid associations and AZGP1 KO/rescue observations as separate lines until a direct molecular bridge is tested.

## Primary sources

- McGurk et al. (2021), *Human Molecular Genetics*, DOI: https://doi.org/10.1093/hmg/ddab002 ; full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC8101358/
- JHS N-acyl amino-acid study (2023), *CYP4F2 is a human-specific determinant of circulating N-acyl amino acid levels*: https://pmc.ncbi.nlm.nih.gov/articles/PMC10318452/
- Rhee et al. (2022), CRIC GWAS, DOI: https://doi.org/10.1016/j.kint.2022.01.014 ; full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC8940669/
- HCHS/SOL metabolome GWAS (2020): https://pmc.ncbi.nlm.nih.gov/articles/PMC7675000/
- Müller et al. (2010), FAAH variants and childhood/adult obesity, *BMC Medical Genetics* 11:2, DOI: https://doi.org/10.1186/1471-2350-11-2 ; full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC2830932/
- Han Chinese serum metabolome GWAS (2025), DOI: https://doi.org/10.1016/j.xgen.2024.100743 ; PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC11872534/

## Status and rights

Internal literature synthesis only. No raw cohort data were downloaded or reanalyzed; no meta-analysis, new p-value, causal inference or independent validation was performed. No public claim, journal submission or external contact was made. Third-party study data and summary statistics retain their respective source terms.


## Addendum — population-specific LD retrieval checkpoint (2026-12-12)

### What is verified
The current Ensembl REST documentation confirms two relevant routes:
- `GET /info/variation/populations/homo_sapiens?filter=LD` to enumerate populations for which LD data are available.
- `GET /ld/human/pairwise/:id1/:id2` to calculate pairwise LD, with an optional `population_name` parameter. The documented output includes `population_name`, `variation1`, `variation2`, `r2`, and `d_prime`.

### What was attempted and what remains unknown
The live Ensembl API URLs could not be retrieved through the current research-access route in this session. Therefore no new LD values for rs324420–rs2295632 were obtained. In particular, do not report CEU, EUR, AFR, AMR, EAS, or SAS values based on an unexecuted request.

### Next reproducible procedure
1. Retrieve the current Ensembl LD-capable population list rather than assuming legacy 1000 Genomes population IDs.
2. Select clearly labeled population panels (e.g. CEU/FIN/GBR/IBS/TSI only where available, and separately AFR/AMR/EAS/SAS comparison panels).
3. Query rs324420 against rs2295632 and, after variant normalization, other common FAAH-region variants.
4. Save the unmodified API response, request URL, retrieval date, reference assembly/panel metadata, r2 and D-prime.
5. Keep the published German-family r2=0.69 as a cohort-specific literature observation, not a proxy for any 1000 Genomes population or the metabolic cohorts in the evidence table.

### Interpretation boundary
LD is population-panel-specific and measures correlation between alleles, not functional causality. Even a high r2 in a reference panel would not prove the same LD in the British family, HCHS/SOL, ARIC, JHS, or CRIC cohorts. Cohort-level genotype data or a matching cohort reference panel would be needed for that.


## ADNI cognition and neuroanatomy follow-up — abstract-level audit (2026-12-12)

A relevant 2026 study is now incorporated as a distinct phenotype evidence stream:

- Mori-Fegan et al., *Cognitive and Neuroanatomical Effects of Fatty Acid Amide Hydrolase Polymorphism rs324420 in Aging and Alzheimer Disease*.
- DOI: 10.1097/WAD.0000000000000723; PMID: 42127232.
- Cohort: 1,507 ADNI participants (631 cognitively normal; 876 with Alzheimer disease or mild cognitive impairment).
- Design: cross-sectional and 48-month longitudinal models; rs324420 minor-allele carrier status interacted with amyloid-β PET positivity (Florbetapir SUVR >1.11).
- Abstract-level findings: several cognitive and regional brain-volume associations differed by amyloid status and diagnostic group. The authors report slower whole-brain atrophy in amyloid-positive cognitively normal carriers, and slower global-cognition/language decline in the combined AD/MCI carrier group; some regional findings point in different directions in amyloid-negative groups.

### Evidence classification

This is **human observational genotype–phenotype evidence**, not a randomized intervention and not proof that pharmacologically inhibiting FAAH will reproduce the genotype-associated phenotype. It is also not a replication of the circulating NAE/lipid associations in the British family, JHS, HCHS/SOL, ARIC, CRIC or Han Chinese metabolomics cohorts: the phenotype, cohort and analysis differ.

The article is indexed as closed access in the currently available OpenAlex record. The accessible PubMed record provides the abstract but not the complete tables or supplement. Therefore the following remain unverified and must not be inferred from the abstract:
- genotype coding, exact minor/effect allele and carrier definition in the analytic dataset;
- subgroup counts by diagnosis × amyloid status × genotype;
- effect estimates, confidence intervals, exact p-values and multiplicity correction;
- model covariates, missingness, attrition and sensitivity analyses;
- overlap of ADNI participants with any future ADNI comparator analysis.

### Research implication

The result motivates a prespecified hypothesis for MOL-FAAH-001: **the association between genetically reduced FAAH activity and cognitive/neuroanatomical trajectories may be modified by amyloid pathology and disease stage.** This remains a candidate interaction, not a validated universal neuroprotective effect.

### Next audit gate

Obtain the publisher full text or author-provided manuscript and extract the complete model tables and supplement. Until then, retain this record as abstract-level evidence only; do not combine its estimates with lipid-QTL effect sizes or calculate a pooled effect.


## Additional human in-vivo imaging evidence: short-term abstinence (12 Dec 2026)

Poluga et al. (2026), *Neuropsychopharmacology*, DOI 10.1038/s41386-026-02438-7, measured brain [11C]CURB PET binding in 14 completers with cannabis use disorder at two timepoints: overnight abstinence and approximately 3–7 days of monitored abstinence. Whole-brain binding increased by approximately 10% (p=0.003), with the largest regional change in ventral striatum (approximately 11%, p=0.026). The endpoint is a radiotracer binding-derived estimate, not a direct catalytic activity assay. The study had no control group, a small sample and short, variable follow-up.

**rs324420 boundary:** genotype was measured and used as a covariate because it affects [11C]CURB quantification; completer counts were AA=2, AC=9, CC=3. The study did not report a genotype-by-time effect and cannot establish genotype-specific abstinence responses. This is complementary state-dependent human imaging evidence, not a replication of genotype–NAE lipid associations. See [the dedicated study audit](faah-pet-abstinence-study-audit-2026-12-12.md).


## Integrated FAAH state/genotype/lipid/PET synthesis

A cross-domain synthesis now distinguishes rs324420-associated peripheral lipid traits from cannabis-state PET and plasma findings, and flags unresolved participant overlap among Toronto/CAMH studies: [FAAH state–genotype–lipid–imaging synthesis](faah-state-genotype-lipid-imaging-synthesis-2026-12-12.md).

## Supplementary Tables S9/S14 access and interpretation audit

The main-text references to S9 occur in both the FAAH/NAE association paragraph and the external PheWAS/MR context. S14 is described as unadjusted genotype-stratified NAE concentrations. The supplement has not yet been numerically extracted; see [the dedicated access and interpretation audit](faah-mcgurk-2021-supplement-s9-s14-audit-2026-12-12.md). Do not substitute Figure 3 approximations for S14 values.


## HCHS/SOL–ARIC N-oleoyltaurine: deeper design audit (2026-12-12)

The full paper confirms that HCHS/SOL (n=3,926) was the discovery cohort and ARIC European-ancestry participants (n=1,509) were used for replication. Both used fasting baseline serum, but metabolomics was performed on different Metabolon platform generations (Discovery HD4 in HCHS/SOL; HD3 in ARIC). HCHS/SOL genotype-metabolite phenotypes were generated from covariate-adjusted residuals followed by inverse-normal transformation; the model included age, sex, eGFR, recruitment centre, five genetic PCs and Hispanic/Latino background group, plus random effects for kinship, household and census block group.

For N-oleoyltaurine at rs324420, Table 1 reports:
- HCHS/SOL: MAF 0.319; beta +0.28; p=2.05×10⁻³¹.
- ARIC: MAF 0.202; beta +0.19; p=5.84×10⁻⁵.

The paper's pre-specified generalized-effect rule required p≤2.48×10⁻⁴ in at least one European-ancestry replication dataset and consistent effect direction between discovery and replication. The N-oleoyltaurine result is included in Table 1 of generalized effects, so it qualifies under the authors' rule.

**Allele-coding boundary:** the table's M/O column lists A/C, but the article text available here does not define whether this ordering is major/other, minor/other or the effect/non-effect allele. Do not assign the positive beta to A or C until the supplement or source summary statistics explicitly resolves the dosage allele. Positive beta in both cohorts establishes concordant reported direction under the paper's coding, not yet a named nucleotide direction.

**Harmonisation boundary:** despite same rsID and named metabolite, do not pool betas yet. HCHS/SOL and ARIC used different Metabolon platform generations; exact metabolite scaling and the replication model's transformation/covariate details must be harmonized from the supplement/summary statistics first.

Primary source: Feofanova et al. 2020, https://pmc.ncbi.nlm.nih.gov/articles/PMC7675000/ (Methods, Replication Analysis and Table 1).


## McGurk et al. 2021 — direct supplementary extraction now available

The Oxford-hosted supplementary PDF has now been retrieved as a readable source. This supersedes the earlier statement that S9/S14 numeric extraction was blocked.

**S9A rs324420 results (A1=A, A2=C):**
- DHEA: beta 0.30, SE 0.053, p=2.15×10⁻⁸, MAF 0.20.
- LEA: beta 0.31, SE 0.055, p=1.01×10⁻⁸, MAF 0.20.
- PEA: beta 0.30, SE 0.051, p=5.30×10⁻⁹, MAF 0.21.
- VEA: beta 0.31, SE 0.049, p=1.24×10⁻¹⁰, MAF 0.20.
- sumEA: beta 0.32, SE 0.053, p=1.36×10⁻⁹, MAF 0.21.

S9B labels the rs324420 variant allele as A (missense). The table position 46870761 is assembly-dependent; GRCh38 coordinate harmonization is required before coordinate comparisons. S9C contains eQTL and prior-association/PheWAS annotations. S9 is therefore a multi-section table (A GWAS results, B variant annotation, C eQTL/prior-association/PheWAS context), resolving the earlier ambiguity.

**S14 unadjusted plasma concentrations (pg/ml; mean, SE):**

| Genotype | n | PEA | VEA | DHEA | LEA |
|---|---:|---:|---:|---:|---:|
| AA | 51 | 2193.62 (219.39) | 358.10 (50.57) | 519.08 (72.07) | 792.31 (88.13) |
| AC | 310 | 2015.33 (81.77) | 286.22 (17.16) | 379.23 (17.04) | 661.01 (30.99) |
| CC | 638 | 1792.92 (50.96) | 227.21 (8.70) | 321.07 (9.99) | 583.94 (18.92) |

All four unadjusted means show AA > AC > CC. The AA/CC mean ratios are PEA 1.22, VEA 1.58, DHEA 1.62 and LEA 1.36. These are descriptive ratios only, not adjusted or causal effects.

**Status correction:** S9 and S14 are no longer “access blocked”; key rs324420 rows and all S14 genotype-group values have been directly transcribed. A local checksum and independent second-person verification remain outstanding. Full extraction details are in [the S9/S14 audit](faah-mcgurk-2021-supplement-s9-s14-audit-2026-12-12.md).


## JHS and CRIC N-acyl amino-acid evidence — focused audit

A dedicated review now separates exact rs324420 signals from nearby-variant locus support. JHS reports strong rs324420 associations for N-oleoyl-glycine (beta 0.54, p=5.7×10^-64, n=2,463) and N-oleoyl-serine (beta 0.38, p=3.6×10^-32, n=2,101), but no nominal rs324420 association for N-oleoyl-leucine or N-oleoyl-phenylalanine. These are N-acyl amino acids, not N-acyl ethanolamines; their betas must not be pooled with McGurk's NAE results.

CRIC White participants show an exact rs324420–oleoylglycine association (beta +0.39, SE 0.05, p=1.7×10^-14, n=822). CRIC Black participants show a strong nearby FAAH-locus signal at a different indel, rs35686500 (beta −0.34, SE 0.05, p=8.2×10^-13, n=687). The latter is locus-level support, not same-variant replication; its coded allele is CAG, not rs324420-A. CRIC is CKD-enriched, limiting generalizability.

See [JHS/CRIC detailed audit](faah-jhs-cric-n-acyl-amino-acid-audit-2026-12-12.md). No cross-study beta pooling is approved.


## JHS head-group pathway contrast — refined interpretation (2026-12-12)

The JHS study's four-metabolite comparison supports a more specific pattern than a generic FAAH-lipid association:
- FAAH/rs324420: N-oleoylglycine beta 0.54, p=5.7×10^-64, n=2,463; N-oleoylserine beta 0.38, p=3.6×10^-32, n=2,101.
- No nominal rs324420 association for N-oleoylleucine (p=0.29) or N-oleoylphenylalanine (p=0.13).
- CYP4F2/rs2108622: N-oleoylleucine beta 0.44, p=5.7×10^-16, n=2,101; N-oleoylphenylalanine beta 0.47, p=2.9×10^-19, n=2,099. The study also reports in-vitro CYP4F2-mediated hydroxylation of these two conjugates.

This suggests a head-group-associated pathway split in the JHS dataset (FAAH signal for glycine/serine; CYP4F2 signal for leucine/phenylalanine). It does not establish that FAAH has no biochemical role in the latter substrates, and the absence of a nominal rs324420 association is not proof of a zero effect. Independent cohort replication and matched functional comparisons are required.

**MOL-FAAH-002 refined question:** does head-group identity predict which enzyme locus explains circulating N-oleoyl amino-acid variation? Prediction: FAAH-region effects should be more reproducible for glycine/serine conjugates, while CYP4F2 effects should be more reproducible for leucine/phenylalanine conjugates. The hypothesis is weakened if this split disappears after harmonization or fails in independent cohorts.

Source: Tanzo et al. 2023, JBC 299(6):104764, https://pmc.ncbi.nlm.nih.gov/articles/PMC10318452/.


## JHS sample-denominator provenance note — 12 December 2026

The JHS association sample sizes remain as published (N=2,463 for N-oleoylglycine; N=2,101 for N-oleoylserine). The 2023 paper separately describes 2,351 participants with targeted N-acyl amino-acid profiling. A plausible broader source context is the earlier JHS WGAS by Tahir et al. (2022; 2,466 participants; GWAS Catalog accession GCST90104476), but the exact trait rows and linkage have not been verified. This is therefore a source-denominator provenance question, not a confirmed typographical error. See `jhs-gwas-accession-denominator-provenance-addendum-2026-12-12.md`.
