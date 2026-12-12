# FAAH rs324420 — audit of 2026 ECS–dementia Mendelian-randomization preprint

**Audit date:** 2026-12-12  
**Project:** MOL-FAAH-001 / contextual evidence review  
**Source:** Javidnia S, Karhunen V, Woolf B, et al. *Endocannabinoid system genes and dementia: a systematic Mendelian randomization study.* medRxiv 2026. DOI: 10.64898/2026.09.08.26362514. Version 2, posted 2026-11-17.  
**Status:** Exploratory evidence audit; preprint not peer-reviewed; not an independent replication of the NAE lipid GWAS.

## Executive finding

The preprint reports an association between FAAH missense variant rs324420 and lower circulating BDNF (Wald ratio beta -0.05, 95% CI -0.09 to -0.02, nominal p=0.005, BH-adjusted p=0.037). It reports no corrected association of rs324420 with Alzheimer disease, vascular dementia, all-cause dementia, APP, Aβ, tau, GFAP, MAPT, NfL or neuroimaging phenotypes. It also reports no robust association between genetically predicted FAAH expression and dementia outcomes across evaluated tissues.

Crucially, the authors report no colocalization support for a shared causal variant between the OEA proxy signal and BDNF, or between FAAH cis-eQTLs and BDNF. The BDNF result is therefore an association signal in a preprint, not a demonstrated causal FAAH→BDNF mechanism.

## Extracted FAAH results

| Analysis | Reported result | Interpretation |
|---|---|---|
| Functional rs324420 variant → circulating BDNF | Wald ratio beta -0.05; 95% CI -0.09 to -0.02; p=0.005; BH p=0.037 | Survives the reported 5% FDR threshold in the paper's BDNF family |
| rs324420 → APP, Aβ, tau, GFAP, MAPT, NfL | No evidence reported | No corrected association demonstrated |
| rs324420 → AD, vascular dementia, all-cause dementia | No evidence reported | Does not support a major dementia-risk effect in these analyses |
| rs324420 → neuroimaging | No associations remained after correction | Nominal results did not survive correction |
| Genetically predicted FAAH expression → dementia | No robust associations after correction across evaluated tissues | Functional variant and expression instruments are not interchangeable |
| FAAH/OEA/BDNF colocalization | No predefined colocalization criteria met; OEA analysis PP.H4=0.217, PP.H3=0.065; FAAH cis-eQTL PP.H4=0.009–0.015 | No support that the same causal variant drives both signals |

## Methods and interpretive cautions

1. **Preprint status:** Version 2 is explicitly not peer-reviewed. Findings require independent review and replication.
2. **Single-variant instrument:** The FAAH functional-variant result uses a Wald ratio. A single instrument prevents robust instrument-level pleiotropy diagnostics such as MR-Egger or MR-PRESSO; the authors state these were not performed because independent instruments were generally limited.
3. **Proxy exposure:** OEA was used as a proxy for FAAH activity in colocalization because suitable AEA GWAS summary statistics were unavailable. OEA is not a direct measurement of FAAH activity, and the proxy analysis did not meet the study's colocalization threshold.
4. **No colocalization:** Neither the OEA proxy/BDNF analysis nor FAAH cis-eQTL/BDNF analysis supported a shared causal variant. This weakens a causal interpretation of the BDNF association.
5. **Different biological levels:** rs324420 is a coding variant intended to represent altered enzyme stability/function; cis-eQTL instruments represent genetically predicted expression. A null expression result does not directly negate a functional protein-stability effect, but it does not validate it either.
6. **Population scope:** Analyses were restricted to predominantly European-ancestry populations; generalisability is limited.
7. **No independent replication:** The authors state that primary findings were not independently replicated.
8. **Multiple testing:** The paper corrects separately by ECS gene and by primary versus secondary outcome families. Interpret the adjusted p-value within that declared family, not as correction across every possible gene, phenotype, tissue and analysis in the wider ECS literature.
9. **Direction and units:** The beta is a Wald-ratio estimate for the study's harmonised genetic exposure/outcome scale. It must not be interpreted as a percentage change in BDNF or as a clinical effect without the underlying summary-statistic scale.

## Relation to other FAAH rs324420 human evidence

- **McGurk et al. 2021 (HMG; PMID 33437986; DOI 10.1093/hmg/ddab002):** 999 participants from 196 British families; A allele associated with higher circulating DHEA, PEA, LEA and VEA, with the authors reporting about 0.23 SD per allele for associated NAEs. This is direct lipid-phenotype evidence, not a BDNF or dementia result.
- **Rhee et al. 2023 (Communications Biology; PMID 37524825; DOI 10.1038/s42003-023-05159-5):** ARIC eicosanoid GWAS includes an rs324420 locus signal for a DiHDPA-labelled feature. The effect allele and exact isomer/feature identity require supplementary-data verification; do not harmonise it with the NAE results yet.
- **Mori-Fegan et al. 2026 (Alzheimer Disease & Associated Disorders; PMID 42127232; DOI 10.1097/WAD.0000000000000723):** ADNI observational analysis of 1,507 participants reports genotype-carrier-by-amyloid-status interactions for cognitive and neuroanatomical outcomes. This is not an NAE lipid replication and does not establish a causal dementia-risk effect. It should be analysed separately from the MR preprint.

These studies address different outcomes, populations and designs. They must not be pooled as though they estimate one common effect.

## Evidence classification

- FAAH rs324420 → selected circulating NAE levels: **human association evidence**, with strong signals in the McGurk family cohort.
- FAAH rs324420 → ARIC DiHDPA feature: **human GWAS signal, identity/allele harmonisation pending**.
- FAAH rs324420 → circulating BDNF: **single-preprint association, not colocalised, not independently replicated**.
- FAAH rs324420 → dementia diagnosis: **no association detected in this preprint's analyses**.
- FAAH expression → dementia diagnosis: **no robust corrected association in this preprint**.
- FAAH → neuroprotection / dementia prevention: **not established**.

## Decision and next actions

**Decision: retain as a secondary, hypothesis-generating neurotrophic evidence branch; do not elevate to a primary FAAH mechanism or clinical claim.**

1. Obtain and inspect Supplementary Tables S1, S3–S9 and S32 to verify the exact rs324420 instrument, effect allele, exposure/outcome scales, BDNF source, harmonisation, instrument strength and colocalization priors/results.
2. Compare the preprint's rs324420→BDNF estimate with independent BDNF GWAS/proteomic resources, if compatible summary statistics and allele coding are available.
3. Keep the ADNI carrier × amyloid interaction study separate; extract interaction coefficients, confidence intervals, covariates, attrition/missingness and multiplicity from the full article/supplement before interpreting.
4. Do not combine BDNF beta with NAE beta or ARIC DiHDPA beta.
5. Update the main MOL-FAAH-001 evidence table only after supplement-level verification.

## Primary sources

- Javidnia et al. 2026 preprint: https://doi.org/10.64898/2026.09.08.26362514
- McGurk et al. 2021: https://doi.org/10.1093/hmg/ddab002
- Rhee et al. 2023: https://doi.org/10.1038/s42003-023-05159-5
- Mori-Fegan et al. 2026: https://doi.org/10.1097/WAD.0000000000000723

---
*This audit is a structured reading of the cited preprint and related published studies. It is not a preregistered systematic review, independent reanalysis of participant-level data, or peer-reviewed conclusion.*


## Addendum — version control for supplementary material (2026-12-12)

A version-2 medRxiv landing-page record states that the manuscript was revised to improve clarity/presentation, update analyses and interpretation, and that supplementary materials were also updated. Therefore, any future extraction of Supplementary Tables S1–S9 or S32 must be from the **v2 supplement matching the 17 November 2026 manuscript**, not from the earlier v1 supplement posted in September. The v1 landing page is discoverable, but it is not an acceptable substitute for v2 source verification.

**Current status:** Main-text v2 findings are reviewed; v2 supplementary workbook/table contents have not yet been independently extracted. Keep instrument details, exact source GWAS rows, BDNF protein assay details and complete colocalization table values marked pending until the matching v2 supplement is obtained.

Source version note: https://www.medrxiv.org/content/10.64898/2026.09.08.26362514v2
