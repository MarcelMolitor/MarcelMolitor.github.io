# FAAH rs324420: haplotype and linkage-disequilibrium audit

**Date:** 2026-12-12  
**Project:** MOL-FAAH-002  
**Status:** literature-based LD audit; no new genotype-level LD calculation performed.

## Findings

### 1. rs324420 and rs2295632

Müller et al. (2010), in a German family-based study, reported **r² = 0.69** between FAAH rs324420 and rs2295632 in the combined set of 603 obesity families. rs2295632 is located in the 3′ untranslated region (3′UTR). Their two-marker haplotype analysis also showed a nominal association with childhood obesity (omnibus p = 0.0387), but the individual-family replication subset did not independently confirm the initial signals, and adult-obesity analyses were null.

Interpretation: r² = 0.69 indicates appreciable but incomplete correlation in that particular study population. It does not mean the variants are interchangeable, does not identify which variant is causal, and cannot be transferred to other ancestries or cohorts without population-specific LD data.

Source: Müller et al. *BMC Medical Genetics* (2010), 11:2. DOI: 10.1186/1471-2350-11-2. PMID: 20051178

### 2. FAAH-wide tag-SNP structure

A separate family-based FAAH analysis described a single LD block across its region of interest. Five tag SNPs (rs324418, rs324420, rs1984490, rs2145408 and rs4141964) were used to cover the observed linkage structure. In that cohort, rs324420 was associated with BMI, fasting triglycerides and HDL cholesterol, while the other selected tag SNPs did not show additional associations with those traits.

Interpretation: this supports the importance of considering the local FAAH haplotype, but the LD block and tag-SNP coverage are specific to the study sample and marker selection. It does not establish that rs324420 is universally the causal variant.

Source: “Obesity-related dyslipidemia associated with FAAH, independent of insulin response, in multigenerational families of Northern European descent.” PMC: PMC3003434.

## Population frequency is not population LD

Published frequency summaries show that rs324420-A frequency differs across ancestry groups. For example, a 2023 review reports approximate frequencies of 36.8% in African, 35.2% in American, 21.1% in European, 19.5% in South Asian and 17.6% in East Asian population groupings. These are allele-frequency estimates, not pairwise LD estimates. Different allele frequencies alone do not tell us whether rs324420 is more or less correlated with rs2295632 in a given population.

Source: *FAAH rs324420 Polymorphism: Biological Pathways...* (Genes, 2023), DOI: 10.3390/genes14101946.

## What remains unmeasured

No verified population-stratified r²/D′ values for rs324420 versus rs2295632 in 1000 Genomes or gnomAD were obtained in this audit. No user-cohort genotype data were available for direct LD estimation. Therefore, do not report population-specific LD values yet.

## Next analysis protocol

1. Confirm genome build and allele orientation for both variants (GRCh38 preferred; rs324420 is chr1:46,405,089 C>A on GRCh38).
2. Retrieve phased genotypes or a documented LD resource for 1000 Genomes superpopulations (AFR, AMR, EAS, EUR, SAS).
3. Calculate/report r² and D′ separately for each population, including sample count and allele frequencies.
4. Check whether rs2295632 is consistently present and well-called in each population.
5. Where possible, test conditional association models (rs324420 adjusted for rs2295632 and vice versa) in the same cohort. Avoid inferring causality from LD alone.
6. Keep AZGP1 analyses separate unless direct shared-cohort genotype/protein evidence is available.

## Decision

**Current conclusion:** published evidence establishes cohort-specific LD between rs324420 and rs2295632 (r² = 0.69 in one German family sample) and supports FAAH haplotype-aware analysis. It does not yet establish ancestry-specific LD patterns or resolve causal attribution.

**Research priority:** obtain population-stratified LD estimates before interpreting rs324420 as an isolated causal signal across cohorts.


## Population-stratified LD retrieval: status update (2026-12-12)

The official NCI LDlink documentation confirms that LDpop calculates pairwise R² and D′ from 1000 Genomes reference haplotypes and can report population-specific results for AFR, AMR, EAS, EUR and SAS. It also emphasizes that LD is population-specific and that R² is sensitive to allele frequency.

**Important distinction:** the LDlink service and its population panels are available, but this audit did not obtain a completed LDpop result for rs324420–rs2295632. Consequently, no AFR/AMR/EAS/EUR/SAS numerical estimates are reported here. The previously reported r² = 0.69 remains the only pairwise LD estimate currently verified for this exact pair, and it comes from the German family-based study.

### Reproducible query specification

- Tool: LDlink LDpop (official NCI service)
- Variant 1: rs324420
- Variant 2: rs2295632
- Genome build: select and record explicitly (GRCh38 preferred if both variants resolve; otherwise document GRCh37)
- Populations: AFR, AMR, EAS, EUR, SAS separately
- Metrics: R² and D′
- Record: allele frequencies, sample/haplotype counts, build, service date, and any missing-variant warnings.

Do not combine super-populations before inspecting their individual LD patterns. Do not interpret a missing or monomorphic variant as R² = 0. If rs2295632 is absent or not biallelic in a reference panel, record the result as unavailable.

Official resources:
- LDlink help and data/calculation definitions: https://ldlink.nih.gov/help
- LDpop interface: https://ldlink.nih.gov/ldpop
- NCI overview of LDlink and its Phase 3 1000 Genomes population data: https://dceg.cancer.gov/tools/analysis/ldlink

**Decision remains unchanged:** population-specific LD is pending; the German cohort estimate must not be generalized.


## Access requirement and exact execution route (verified 2026-12-12)

The official LDlink API documentation confirms that programmatic LDpop requests require a registered LDlink API access token. The public browser form exposes the two-variant query fields, but the documented REST endpoint requires the token parameter. Therefore, a numeric LDpop result cannot be honestly claimed from this session without an authorized token or a completed browser-form result.

Exact API request template (do not place a real token in a public repository):

```text
https://ldlink.nih.gov/LDlinkRest/ldpop?var1=rs324420&var2=rs2295632&pop=AFR%2BAMR%2BEAS%2BEUR%2BSAS&r2_d=r2&genome_build=grch38&token=YOUR_PRIVATE_TOKEN
```

A second sequential request can set `r2_d=d` for D′. LDlink asks users to wait for each calculation to return before sending another API request. Keep the token in a local environment variable or password manager; never commit it to GitHub or paste it into a public issue.

Official API access instructions: https://ldlink.nih.gov/apiaccess  
Official LDpop interface: https://ldlink.nih.gov/ldpop

**Action required to finish the calculation:** the account owner must register for a free LDlink API token (or run the public LDpop form and provide the downloaded result). Once the result is available, record the returned per-population N, allele frequencies, R² and D′, plus genome build and date. Until then, population-specific estimates remain pending.
