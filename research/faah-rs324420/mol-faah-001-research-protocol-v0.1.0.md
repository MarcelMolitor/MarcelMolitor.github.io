# MOL-FAAH-001 — FAAH rs324420 and circulating N-acyl lipids

> **Protocol status:** Draft for retrospective evidence synthesis  
> **Protocol version:** 0.1.0  
> **Created:** 2026-12-12  
> **Execution status:** Not yet executed as a systematic review or meta-analysis  
> **Project scope:** Human FAAH rs324420 evidence, circulating N-acyl lipids and explicitly separated context-dependent phenotypes  
> **Related project page:** https://marcelmolitor.github.io/research-notes/transparency-center.html  
> **Repository:** https://github.com/MarcelMolitor/MarcelMolitor.github.io

## 1. Research question and rationale
What is the strength, consistency and context-dependence of human evidence linking FAAH rs324420 genotype to circulating N-acyl ethanolamines (NAEs), and what separate evidence exists for other lipid phenotypes or state-dependent responses?

The core biological evidence stream concerns targeted NAE measurements. Conventional serum lipids, brain imaging and other phenotypes are separate evidence domains and must not be pooled with NAE outcomes.

## 2. Hypotheses and competing explanations
- Primary synthesis question: Does the rs324420 A allele show a consistent association with circulating NAE concentrations across human cohorts?
- Secondary question: Do study context, population, sex, diet, disease state or sampling design modify reported associations?
- Competing explanations: population-specific linkage disequilibrium, phenotype/assay differences, confounding, selection, small subgroup sizes, winner's curse and publication bias.
- Falsification/weakening criteria: well-powered, well-measured independent cohorts showing null or directionally inconsistent associations after harmonised allele and phenotype definitions would weaken generality.
- Exploratory: relationships with conventional lipid panels, PET tracer binding or clinical phenotypes. These cannot substitute for NAE measurements.

## 3. Study design and analysis units
- Design: retrospective structured evidence review; systematic-review status is not claimed.
- Population: human studies with rs324420 genotype and lipid or explicitly labelled secondary phenotype.
- Unit: participant-level estimate as reported by each source; family clustering, repeated measures and intervention phases must be recorded.
- Biological and technical replicates: extract the source's actual sampling and assay units; do not infer independent participants from repeated samples.
- Inclusion: human primary studies with identifiable rs324420 genotype and relevant measured outcome.
- Exclusion from core NAE synthesis: conventional cholesterol/triglyceride outcomes, PET binding outcomes, animal/cell models and studies without NAE measurements. These may be catalogued as separate contextual streams.
- No pooled estimate until allele coding, lipid species identity, units, assay methods, population overlap and model adjustments are harmonised.

## 4. Data provenance
Initial evidence sources include:
- McGurk et al. 2021, *Human Molecular Genetics*, DOI 10.1093/hmg/ddab002; PMID 33437986; 999 members of 196 British families; targeted plasma NAE/CER lipidomics.
- JHS 2023, JBC, PMID 36945562; N-oleoylglycine associations.
- Feofanova et al. 2020, AJHG, DOI 10.1016/j.ajhg.2020.09.003; N-oleoyltaurine evidence in HCHS/SOL and ARIC.
- Cheng et al. 2025, *Cell Genomics*, DOI 10.1016/j.xgen.2024.100743; N-myristoylglycine association in a Han Chinese metabolomics GWAS.
- Shen et al. 2025, *Cytokine*, DOI 10.1016/j.cyto.2025.156986; small dietary intervention with conventional serum lipids; contextual, not core NAE evidence.
- Mori-Fegan et al. 2026, DOI 10.1097/WAD.0000000000000723; ADNI cognitive/neuroanatomical phenotype; separate phenotype stream.
- Poluga et al. 2026, FAAH PET during short cannabis abstinence; separate imaging/state stream.

For each study record source version/date, ancestry/population, sample size, overlap risk, genotype coding, assay, lipid identity, units, effect estimate, uncertainty, covariates, missingness, license and access restrictions.

## 5. Methods and extraction
- Search bibliographic sources for rs324420, C385A, P129T, FAAH and lipid-specific synonyms.
- Screen titles/abstracts, then inspect full text and supplements before quantitative extraction.
- Preserve exact lipid nomenclature. In particular, DHEA in this literature means N-docosahexaenoyl ethanolamide, not dehydroepiandrosterone.
- Record effect allele and reference allele exactly as reported; harmonise only with verifiable strand/build information.
- Separate direct NAE measurements from conventional serum lipids, imaging and clinical outcomes.
- Preserve primary-source citations, tables, figure references and extracted page/line locations.
- Do not infer missing values from figures unless digitisation is documented as exploratory and checked.

## 6. Statistical and synthesis plan
- Primary output: structured evidence table and narrative synthesis.
- No meta-analysis in version 0.1.0.
- If sufficient harmonised independent estimates emerge, predefine model, effect scale, heterogeneity assessment, ancestry stratification, sensitivity analyses and overlap handling in a new protocol version before pooling.
- Do not combine different lipid species into a single outcome without a justified common estimand.
- Distinguish nominal, corrected and genome-wide significance.
- Extract confidence intervals or standard errors; p-values alone are insufficient for effect synthesis.
- Consider multiplicity, subgroup analysis and selective reporting.

## 7. Deviations and change log
| Date | Version | Change | Reason | Impact |
|---|---|---|---|---|
| 2026-12-12 | 0.1.0 | Initial retrospective synthesis protocol | Standardise evidence review | No analysis executed |

## 8. Current evidence status
- McGurk et al. 2021 provides the strongest core NAE lipidomics evidence currently catalogued: 999 family members; reported rs324420 associations with DHEA, PEA, LEA, VEA and sumNAE.
- Other cohort findings concern distinct N-acyl species and require exact phenotype and allele harmonisation.
- The 2025 high-carbohydrate intervention is a small conventional-lipid study; it is not NAE replication.
- The 2026 PET study measures tracer binding, not circulating NAE concentration or direct enzyme activity.
- No pooled analysis has been run under this protocol.

## 9. Interpretation boundaries
This protocol does not establish causality, clinical utility, diet recommendations, disease risk or a unified state-dependent FAAH mechanism. Observational genetic associations and short interventions are not interchangeable. Population-specific effects and phenotype heterogeneity must remain visible.

## 10. Outputs and reproducibility
- Evidence reports: `research/faah-rs324420/`
- Source code: only where explicitly linked in the project directory.
- Extraction workbook/database: not yet created.
- Data/code DOI: none assigned to this protocol.
- Peer review: not peer-reviewed.
- Independent replication: not assessed as a single unified finding.

## 11. Next decision
**CONDITIONAL GO** for full-text/supplement extraction and structured evidence-table completion.  
**NO-GO** for meta-analysis or mechanistic/clinical claims until harmonisation and independence checks are complete.

## 12. Review
Human curation and independent methodological review pending.
