# Mechanistic deep dive: NLRC5–ISG15–lysosome–autophagic flux axis

**MOLITOR Research · 6 December 2026 · primary-literature evidence extraction**

## Core question

Does NLRC5 influence lysosomal function by stabilizing ISG15, and how should this mechanism shape our CB2/GPR18 research?

## What Xu et al. (2025) directly demonstrated

Xu et al., *Journal of Neuroinflammation* 22:253 (2025), DOI 10.1186/s12974-025-03585-2, studied ischemic stroke and OGD/R in microglia, including microglia-specific Nlrc5 knockout mice.

The paper reports the following mechanistic chain:

1. Ischemia/OGD-R increases NLRC5 in activated microglia.
2. NLRC5 interacts with ISG15. Co-immunoprecipitation, proximity ligation and related experiments support this interaction; the NLRC5 CARD domain is implicated in binding.
3. NLRC5 stabilizes ISG15 by shielding it from autophagy–lysosome-mediated degradation. In cycloheximide chase experiments, ISG15 degradation was accelerated in Nlrc5-knockout microglia. Chloroquine and bafilomycin A1, but not MG132, reversed the reduction of ISG15 after Nlrc5 deletion.
4. Higher NLRC5/ISG15 is associated with impaired lysosomal function and autophagic flux. Nlrc5 deletion restored lysosomal acidification, mature CTSB/CTSD protein and autophagic clearance readouts in OGD/R microglia.
5. The paper reports that Nlrc5 deletion increased Ctsb, Ctsd, Galc, Ctsc and Clta mRNA. NLRC5 overexpression reduced mature CTSB/CTSD in an ISG15-dependent manner.
6. Isg15 deletion abolished the NLRC5-overexpression effects on mature CTSB/CTSD and inflammatory readouts, supporting ISG15 dependence in this model.

The paper distinguishes autophagosome formation from degradation: Nlrc5 deletion did not materially change ATG3/ATG7 or BAF-associated LC3-II accumulation, supporting an effect on autophagosome clearance/lysosomal degradation rather than initiation.

## Important interpretation

This is stronger than a simple expression correlation: the paper reports physical interaction, perturbation, rescue/epistasis and functional lysosomal/autophagy readouts. It supports a causal NLRC5→ISG15 stabilization→lysosomal dysfunction mechanism in the ischemia/OGD-R microglia model.

It does not show that CB2 regulates NLRC5 or ISG15, and it does not show that GPR18 lies upstream or downstream of this axis. Those are separate hypotheses for MOLITOR to test.

## Connection to our GSE252964 observation

Our extraction of Moe et al. (2024) Supplemental Table 4 found higher Nlrc5 transcript in CB2R−/− GVHD microglia (WT-versus-knockout avg_log2FC −0.17247; adjusted P 3.61×10⁻⁷), with Gpr18 unchanged and selected lysosomal-associated transcripts (including Ctsd and Cd63) WT-enriched.

The direction is compatible with the Xu mechanism: higher NLRC5 in the knockout-labelled group could, in principle, associate with lower lysosomal hydrolase expression/function. But the studies use different disease contexts and the Moe samples were pooled by genotype. The Moe table is transcript-level and does not measure ISG15 protein stability, lysosomal pH, mature cathepsins or autophagic flux. It is not a mechanistic replication.

## Connection to GPR18

Mena et al. (2026), DOI 10.1073/pnas.2612173123, report that myeloid Gpr18 deficiency reduces selected lysosome/phagocytosis/resolution-associated transcripts during inflammatory resolution in macrophages, including Ctsd and Atp6v1c1. This suggests GPR18 may support a resolution-associated macrophage program. It does not show GPR18 regulates NLRC5 or ISG15.

A cautious model therefore has two potentially distinct arms:
- NLRC5–ISG15 can impair lysosomal degradation/autophagic flux in ischemic microglia.
- GPR18 can support selected lysosome/phagocytosis-associated gene expression during macrophage resolution.

CB2 may influence the inflammatory state in which these arms operate, but the connecting edges are unproven.

## Falsifiable MOLITOR predictions

A. In matched-background primary microglia, Cnr2 loss under a defined stimulus may alter Nlrc5 and Isg15 protein abundance; this should be tested independently at RNA and protein levels.

B. If the NLRC5–ISG15 mechanism is active, Nlrc5 perturbation should alter ISG15 protein half-life, mature CTSB/CTSD, lysosomal acidification and autophagic flux. Rescue by ISG15 re-expression should restore the phenotype; Isg15 deletion should block NLRC5-overexpression effects.

C. If GPR18 is a separate resolution arm, Gpr18 perturbation may change Ctsd/Atp6v1c1/Cd68/Gpnmb expression without necessarily changing NLRC5–ISG15 protein stability. A factorial Cnr2 × Gpr18 × Nlrc5 perturbation is needed to test interaction.

D. A transcript-only result is insufficient to claim lysosomal function. Include functional assays and protein maturation.

## Proposed experiment

Use primary microglia from matched-background littermate controls and Cnr2-deficient mice. Apply vehicle, LPS, IFN-γ, LPS+IFN-γ and OGD/R as distinct stimulus arms. Within each, include control, Nlrc5 loss, Isg15 loss, Gpr18 loss and rescue/overexpression conditions as feasible.

Primary readouts:
- RNA: Nlrc5, Isg15, Gpr18, Ctsb, Ctsd, Ctsc, Galc, Clta, Lamp1, Cd63, Nlrc5, Ciita, B2m, Tap1, Stat1, Irf1.
- Protein: NLRC5, ISG15, mature/pro-CTSB and CTSD, LAMP1.
- Function: lysosomal pH/acidification, tandem mRFP-GFP-LC3 flux with and without bafilomycin, ISG15 half-life by CHX chase, cytokine release and viability.
- Statistics: biological replicate is the unit; predefine the primary contrasts and correct secondary gene panels for multiple testing.

## Limitations and confidence

- High confidence that Xu et al. report an NLRC5–ISG15-dependent lysosomal/autophagy mechanism in their ischemia/OGD-R microglia model.
- Moderate confidence that the GSE252964 transcript direction is compatible with this mechanism; pooled libraries and context differences limit inference.
- Low confidence in any CB2→NLRC5 or GPR18→NLRC5 causal edge; these have not been demonstrated.
- GSE319753 is macrophage cross-validation, not microglia replication.

## Primary sources

- Xu et al. 2025, full text: https://link.springer.com/article/10.1186/s12974-025-03585-2
- Xu et al. PubMed: https://pubmed.ncbi.nlm.nih.gov/41174779/
- Xu et al. open-access PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC12577297/
- Moe et al. 2024, JCI: https://www.jci.org/articles/view/175205
- Mena et al. 2026: https://pmc.ncbi.nlm.nih.gov/articles/PMC13660429/
