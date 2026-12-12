# MOL-FAAH-002 — FAAH-associated lipid signals: substrate-class specificity map

- Date: 2026-12-12
- Status: hypothesis and literature synthesis; no new wet-lab or cohort-level analysis performed.
- Parent workstream: MOL-FAAH-001 / rs324420 human evidence synthesis.
- Core question: do FAAH-associated genetic effects differ by lipid head group, acyl chain and cellular compartment?

## Executive conclusion

The current evidence suggests that the phrase “FAAH affects N-acyl lipids” is too broad. Two complementary human metabolomics datasets point to chemical-class specificity:

1. In the British family N-acyl ethanolamine (NAE) GWAS, rs324420 is associated with four ethanolamine conjugates carrying different fatty-acyl chains: DHEA, LEA, PEA and VEA, plus summed NAEs.
2. In the Jackson Heart Study, rs324420 is strongly associated with two oleoyl amino acids (N-oleoylglycine and N-oleoylserine), whereas the study identifies CYP4F2 rather than FAAH as the major human genetic/enzymatic node for N-oleoylleucine and N-oleoylphenylalanine.

This is not yet a controlled head-to-head substrate experiment. The two datasets differ in cohorts, metabolomics platforms, study design and metabolite classes. The pattern is a testable hypothesis, not proof of a universal substrate rule.

## 1. Chemical structure axes

| Lipid class | Head group | Acyl-chain variation in cited study | Examples | Human genetic signal |
|---|---|---|---|---|
| N-acyl ethanolamines (NAEs) | Ethanolamine | Multiple chains | PEA (C16:0), LEA (C18:2), VEA (C18:1 family), DHEA (C22:6) | rs324420 associated with all four in McGurk et al. |
| N-acyl amino acids (NAAAs) | Amino acid varies | Oleoyl chain held constant in JHS comparison | N-oleoylglycine, N-oleoylserine, N-oleoylleucine, N-oleoylphenylalanine | FAAH locus for glycine/serine; CYP4F2 for leucine/phenylalanine |

This comparison is informative because it varies different structural dimensions across studies: the NAE panel varies the acyl chain while keeping ethanolamine fixed; the JHS NAAA panel holds oleoyl constant while varying the amino-acid head group. It does not isolate those dimensions experimentally because the studies are not a single factorial design.

## 2. Human genetic evidence

### McGurk et al. 2021 — N-acyl ethanolamines

In 999 members of 196 British Caucasian families, rs324420 was associated at genome-wide significance with:
- DHEA (N-docosahexaenoyl ethanolamide): beta 0.30, SE 0.053, p=2.15×10^-8.
- LEA (N-linoleoyl ethanolamide): beta 0.31, SE 0.055, p=1.01×10^-8.
- PEA (N-palmitoyl ethanolamide): beta 0.30, SE 0.051, p=5.30×10^-9.
- VEA (N-vaccinoyl ethanolamide): beta 0.31, SE 0.049, p=1.24×10^-10.
- sumEA: beta 0.32, SE 0.053, p=1.36×10^-9.

The supplement labels A1=A and A2=C. The A allele is the missense rs324420 allele. The study describes reduced cellular stability of the P129T variant, rather than a simple change in intrinsic catalytic properties.

### Jackson Heart Study — N-acyl amino acids

Tanzo et al. (2023) report:
- N-oleoylglycine: rs324420, beta 0.54, p=5.7×10^-64, n=2,463.
- N-oleoylserine: rs324420, beta 0.38, p=3.6×10^-32, n=2,101.
- The FAAH locus is not the corresponding signal for N-oleoylleucine and N-oleoylphenylalanine; the study reports CYP4F2 as a human-specific genetic and enzymatic determinant for these two compounds.

The article's abstract and main text support the distinction by head group. Effect allele coding for the JHS beta values must still be verified from the underlying summary statistics before cross-study direction harmonization.

### CRIC — oleoylglycine

CRIC provides further oleoylglycine evidence in a CKD-enriched population:
- White subgroup: rs324420, coded A, beta +0.39, SE 0.05, p=1.7×10^-14, n=822.
- Black subgroup: nearby indel rs35686500, coded CAG, beta −0.34, SE 0.05, p=8.2×10^-13, n=687.

The Black subgroup result is nearby-variant locus support, not exact rs324420 replication. Do not compare its beta sign with rs324420 as though both refer to the same allele.

## 3. Enzymatic and compartment evidence

A 2020 mechanistic study, *Cooperative enzymatic control of N-acyl amino acids by PM20D1 and FAAH*, identifies FAAH as an intracellular N-acyl amino-acid synthase/hydrolase for a narrower subset of substrates than PM20D1. Genetic ablation and pharmacological inhibition in vivo support FAAH as a regulator of intracellular, but not extracellular, N-acyl amino-acid pools in the tested mouse systems.

The JHS paper adds a human-specific CYP4F2 mechanism: CYP4F2 hydroxylates N-oleoylleucine and N-oleoylphenylalanine, producing structurally diverse metabolites. This offers a plausible explanation for why those two head groups show a different genetic architecture from glycine and serine.

Boundary: these mechanistic results do not prove that the human plasma rs324420 associations are caused solely by FAAH hydrolysis, nor do they identify the relevant tissue or distinguish synthesis from degradation in humans.

## 4. Working model and falsifiable predictions

**MOL-FAAH-002 hypothesis:** rs324420-associated changes in circulating lipid species depend on both lipid class and molecular structure; FAAH-related signals are stronger for selected NAE and N-acyl amino-acid species, while alternative enzymes (including CYP4F2) can dominate other head-group subclasses.

Predictions:
1. Within NAE species, rs324420 effect estimates should show a coherent direction across several acyl-chain species after allele and phenotype harmonization.
2. Within oleoyl N-acyl amino acids, rs324420 effects should be stronger for glycine/serine than for leucine/phenylalanine, while CYP4F2 variation should show the complementary pattern.
3. Enzyme perturbation experiments should distinguish changes in synthesis, hydrolysis and downstream oxidation/hydroxylation rather than relying on steady-state abundance alone.
4. Intracellular and extracellular measurements may diverge; plasma concentrations cannot be assumed to mirror intracellular substrate pools.

Falsification / weakening:
- The pattern disappears after effect-allele, assay and phenotype-scale harmonization.
- Independent cohorts fail to reproduce the head-group-specific pattern.
- Perturbation experiments show no differential dependence on FAAH versus CYP4F2 after accounting for substrate availability and compartment.
- Apparent effects are explained by correlated metabolites, platform artifacts, ancestry-specific LD or population structure.

## 5. Next analysis plan

1. Obtain JHS and CRIC source summary-statistic metadata, including effect allele, dosage orientation, phenotype transformation and covariates.
2. Build a metabolite identity sheet: exact analyte name, isomer/species definition, fatty-acyl chain, head group, platform, units and transformation.
3. Keep NAE, N-acyl amino acid and N-acyl taurine endpoints in separate analysis strata.
4. Harmonize allele and scale before any quantitative synthesis; do not pool raw beta values from these studies now.
5. For a future experimental design, use a small factorial panel: matched acyl chains across head groups and matched head groups across acyl chains; measure substrate disappearance and product formation separately in FAAH and CYP4F2 perturbation conditions.
6. Include intracellular and extracellular fractions, with biological replicates and prespecified enzyme-specific controls.

## 6. Decision

- GO: maintain MOL-FAAH-002 as a testable, chemically structured hypothesis.
- GO: pursue summary-statistic and metabolite-identity harmonization.
- NO-GO: claim a newly discovered universal FAAH substrate preference from these cross-study associations.
- NO-GO: infer causality or a direct plasma-to-cell mechanism from the human genetic associations.
- NO-GO: meta-analyze NAE and N-acyl amino-acid beta values together.

## Primary sources

- McGurk et al. 2021, *Human Molecular Genetics*, DOI 10.1093/hmg/ddab002; https://pmc.ncbi.nlm.nih.gov/articles/PMC8101358/
- Tanzo et al. 2023, *Journal of Biological Chemistry*, “CYP4F2 is a human-specific determinant of circulating N-acyl amino acid levels”; https://pmc.ncbi.nlm.nih.gov/articles/PMC10318452/
- *Cooperative enzymatic control of N-acyl amino acids by PM20D1 and FAAH* (2020); https://pmc.ncbi.nlm.nih.gov/articles/PMC7145423/
- Rhee et al. 2022, CRIC metabolomics GWAS, DOI 10.1016/j.kint.2022.01.014; https://pmc.ncbi.nlm.nih.gov/articles/PMC8940669/

## Provenance and status

Literature synthesis only. No raw cohort data, individual-level genotype data or metabolomics matrices were analyzed. No meta-analysis, new p-value or causal estimate was generated. The report is an internal research hypothesis and audit, not a peer-reviewed discovery.
