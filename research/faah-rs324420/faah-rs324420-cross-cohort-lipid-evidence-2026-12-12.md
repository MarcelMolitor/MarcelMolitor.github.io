# FAAH rs324420 — cross-cohort lipid evidence update

- Date: 2026-12-12
- Workstream: FAAH rs324420
- Scope: literature synthesis of human circulating lipid associations; no new genotype or metabolomics analysis performed.
- Evidence stage: published association evidence; not a new discovery by MOLITOR Research.
- Revision: 2026-12-12 source-table verification corrected the HCHS/SOL and ARIC beta/MAF transcription.

## Executive finding

The strongest defensible interpretation is that FAAH rs324420 is associated with multiple circulating N-acyl lipid species across several human cohorts. The measured metabolites differ by study, so the results support a broader FAAH-lipidome signal rather than replication of one single metabolite across all cohorts.

A useful exact-metabolite cross-cohort result is N-oleoyltaurine: a GWAS association was reported in HCHS/SOL and also in ARIC. Separately, the Jackson Heart Study (JHS) reported very strong rs324420 associations with N-oleoylglycine and N-oleoylserine. A British family cohort reported associations with four N-acyl ethanolamines.

## Evidence map

| Cohort / study | Sample | Reported FAAH-locus result | Interpretation |
|---|---:|---|---|
| British family NAE GWAS (McGurk et al., 2021) | 999 participants, 196 families | rs324420 associated at GWAS significance with DHEA, PEA, LEA, VEA and sumNAE | Direct NAE evidence in a family-based cohort |
| JHS N-acyl amino-acid GWAS (2023) | N=2,463 for N-oleoylglycine; N=2,101 for N-oleoylserine | rs324420: N-oleoylglycine p=5.7×10⁻⁶⁴, β=0.54; N-oleoylserine p=3.6×10⁻³², β=0.38 | Strong evidence for two distinct N-acyl amino acids in an African-American cohort |
| HCHS/SOL and ARIC metabolomics GWAS (2020) | HCHS/SOL n=3,926; ARIC n=1,509 | N-oleoyltaurine, rs324420: HCHS/SOL MAF=0.319, β=0.28, p=2.05×10⁻³¹; ARIC MAF=0.202, β=0.19, p=5.84×10⁻⁵ | Same-metabolite cross-cohort association with consistent positive beta; ARIC result meets the study's stated replication threshold but is not genome-wide significant by itself |
| Han Chinese serum metabolome GWAS (2025) | pooled discovery cohorts; N=2,887 for this trait | rs324420-A associated with N-myristoylglycine, β=0.79, p=1.34×10⁻¹⁰⁷ | Strong discovery association; N-myristoylglycine is not among the four metabolites explicitly reported as replicated in the independent GNHS cohort |

## HCHS/SOL–ARIC table correction and interpretation

The published Table 1 header gives the order MAF, Beta, p Value for each cohort. For N-oleoyltaurine the row reads:
- HCHS/SOL: MAF 0.319; beta 0.28; p=2.05×10⁻³¹.
- ARIC: MAF 0.202; beta 0.19; p=5.84×10⁻⁵.

An earlier internal version transcribed the MAF values as betas. That was incorrect and is corrected here. The table labels the allele pair as A/C under its M/O column; the exact beta allele coding should be confirmed from the full model/supplement before any cross-study effect-direction meta-analysis. The paper's replication section defines generalized effect using p≤2.48×10⁻⁴ in either European-ancestry replication dataset and consistent direction in discovery and replication. ARIC's p=5.84×10⁻⁵ meets that criterion. The authors describe the discovery population as Hispanic/Latino and the ARIC replication population as European ancestry.

## Important interpretation controls

1. DHEA in the British NAE paper means N-docosahexaenoyl ethanolamide, not steroid dehydroepiandrosterone.
2. These are chemically distinct lipid endpoints: NAEs, N-acyl amino acids and N-acyl taurine. Do not combine their effect sizes or call them a single replicated phenotype.
3. The JHS results are distinct from the British family study and support a wider FAAH-associated N-acyl lipid profile. They do not prove that FAAH directly controls every measured circulating lipid in the same way.
4. The HCHS/SOL–ARIC N-oleoyltaurine association is the clearest same-metabolite cross-cohort result identified in this review. Cohort-specific effect estimates should not be pooled without harmonized alleles, phenotype units, transformations and covariates.
5. The Han Chinese N-myristoylglycine result remains a discovery-set association in this synthesis; do not describe it as independently replicated. The paper's replication section reports 115 metabolites also measured in GNHS, with 12 showing genome-wide significant signals; N-myristoylglycine is not listed among the four specifically named replicable metabolite findings.
6. rs324420 is the missense C385A / Pro129Thr variant. Allele orientation must be harmonized before comparing reported betas across papers.

## AZGP1 status

No direct rs324420–AZGP1 eQTL or pQTL association was established in this literature pass. A previously checked deCODE plasma-protein query returned a non-significant rs324420 result for AZGP1 (β=-0.0092, p=0.393522, N=35,939). This is one resource/query and does not establish absence of an AZGP1 relationship.

The exploratory AZGP1 knockout/rescue observation in the user's cellular work is a separate evidence stream. It must not be presented as evidence that rs324420 alters AZGP1 in humans.

## Next decisive analyses

- Harmonize rs324420 alleles and effect directions across HCHS/SOL, ARIC, JHS, British family and Han Chinese results.
- Obtain the underlying GWAS summary-statistic rows and confirm phenotype transformations, covariates, ancestry, imputation quality and correction thresholds.
- Search a defined set of human plasma pQTL/eQTL resources for AZGP1 with explicit variant or LD-proxy matching; report each resource and ancestry rather than infer a null from an unsuccessful search.
- Keep FAAH→N-acyl lipid associations and AZGP1 KO/rescue observations as separate lines until a direct molecular bridge is tested.

## Primary sources

- McGurk et al. (2021), *Human Molecular Genetics*, DOI: https://doi.org/10.1093/hmg/ddab002 ; full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC8101358/
- JHS N-acyl amino-acid study (2023), *CYP4F2 is a human-specific determinant of circulating N-acyl amino acid levels*: https://pmc.ncbi.nlm.nih.gov/articles/PMC10318452/
- HCHS/SOL metabolome GWAS (2020): https://pmc.ncbi.nlm.nih.gov/articles/PMC7675000/
- Han Chinese serum metabolome GWAS (2025), DOI: https://doi.org/10.1016/j.xgen.2024.100743 ; PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC11872534/

## Status and rights

Internal literature synthesis only. No raw cohort data were downloaded or reanalyzed; no meta-analysis, new p-value, causal inference or independent validation was performed. No public claim, journal submission or external contact was made. Third-party study data and summary statistics retain their respective source terms.
