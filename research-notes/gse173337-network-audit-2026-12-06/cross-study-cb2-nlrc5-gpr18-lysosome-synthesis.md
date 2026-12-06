# Cross-study synthesis: CB2, NLRC5, GPR18 and the autophagy–lysosome axis

**MOLITOR Research · 6 December 2026 · literature synthesis and validation plan**

## New evidence located

### 1. NLRC5 can regulate lysosomal function in microglia under ischemic stress

Xu et al., Journal of Neuroinflammation (31 October 2025), DOI 10.1186/s12974-025-03585-2, report that microglial NLRC5 contributes to lysosomal dysfunction, impaired autophagic flux and post-stroke neuroinflammation in an OGD/R and ischemia-related context. Their reported experiments include NLRC5 loss/knockdown, lysosomal acidification measurements, tandem mRFP-GFP-LC3 flux monitoring, mature CTSB/CTSD protein measurements and an ISG15-dependent mechanism. NLRC5 deletion/knockdown improved autophagic-flux and lysosomal readouts in their model. This is direct mechanistic support for studying NLRC5 as a regulator of the microglial autophagy–lysosome system, but it does not establish that the same mechanism operates after CB2 loss or in GVHD.

### 2. GPR18 regulates macrophage resolution programs and lysosome-associated transcripts

Mena et al., PNAS (13 October 2026), DOI 10.1073/pnas.2612173123, report that GPR18 is induced in murine bone-marrow-derived macrophages by LPS, several TLR agonists and IFN-γ. Their data implicate NF-κB p65 in LPS-driven induction and IRF1 in IFN-γ-driven induction. Myeloid Gpr18 deficiency altered resolution-phase macrophage phenotypes and reduced a set of transcripts associated with lipid processing, lysosome function and phagocytosis, including Ctsd, Atp6v1c1 and Cd68. Gpr18-deficient resolution-phase macrophages also showed broader changes in inflammatory, IFN/TLR and reparative-state genes. The study is in macrophages and peritonitis, not microglia; it therefore supplies a mechanistic analogy and a publicly available validation dataset, not direct proof of a microglial GPR18 effect.

The study deposited sorted resolution-phase macrophage bulk RNA-seq under GEO accession GSE319753. The published methods describe n=3 per genotype for the RNA-seq comparison.

### 3. Context-dependent regulation remains central

Moe et al., JCI (2024), DOI 10.1172/JCI175205, reported CB2R-associated differences in GVHD microglia. Our extraction of Supplemental Table 4 found higher NLRC5 in the CB2R−/− group (avg_log2FC −0.17247 in the WT-versus-knockout direction convention; adjusted P 3.61×10⁻⁷), while GPR18 showed no differential-expression signal (avg_log2FC −0.01478; adjusted P=1). Selected lysosome-associated transcripts including Ctsd and Cd63 were WT-enriched. However, the cells were pooled from five mice per sample and the GEO record has one library per genotype, so these published cell-level statistics are not animal-level replicated inference.

## Integrated working model (not yet demonstrated)

The literature now supports two separate mechanistic links:
- NLRC5 → lysosomal/autophagic dysfunction in an ischemic microglia model (Xu et al., 2025).
- GPR18 → macrophage resolution phenotype and expression of selected lysosome/phagocytosis-associated genes (Mena et al., 2026).

The CB2/GVHD study adds a third observation: CB2R deficiency is associated with higher NLRC5 transcript abundance and lower expression of selected lysosome-associated transcripts in pooled GVHD microglia (Moe et al., 2024).

These three observations motivate, but do not prove, a model in which inflammatory context and CB2 status shape NLRC5-associated lysosomal programs, while GPR18 supports macrophage resolution and lysosome/phagocytosis gene expression. There is no direct evidence yet for a CB2→GPR18→NLRC5 linear pathway, nor for GPR18 regulating NLRC5. The directionality may be parallel, state-dependent or cell-type-specific.

## Priority public validation dataset: GSE319753

GSE319753 is the bulk RNA-seq dataset deposited with the 2026 GPR18 macrophage study. It profiles sorted resolution-phase peritoneal macrophages after zymosan-induced peritonitis in control and myeloid Gpr18-deficient mice, with n=3 per genotype in the RNA-seq comparison. It is the strongest next public dataset for independently inspecting the GPR18–lysosome/phagocytosis arm.

Predeclared genes to inspect:
- Lysosome/autophagy: Ctsd, Ctsb, Ctsl, Lamp1, Cd63, Hexb, Npc2, Laptm5, Atp6v1c1, Sqstm1, Map1lc3b.
- Phagocytosis/resolution: Cd68, Gpnmb, Pparg, Nr1h3, Igf1, Egr2, Gdf15.
- Inflammatory/IFN context: Stat1, Irf1, Irf8, Gbp2, Gbp3, Tnf, Il1b.
- Bridge candidates: Nlrc5, Ciita, B2m, Tap1, H2-K1.

The analysis must use biological samples as replicates (not genes or cells), check the exact sample design and normalization, and report effect sizes with confidence intervals and multiple-testing correction. Because GSE319753 is a macrophage rather than microglia dataset, results should be labelled cross-myeloid validation.

## Falsifiable predictions

1. If GPR18 supports lysosome/phagocytosis gene expression during resolution, Gpr18-deficient GSE319753 macrophages should show lower expression of at least a subset of the predeclared lysosome/phagocytosis genes.
2. If NLRC5 is a shared bridge between CB2 and lysosomal dysfunction, NLRC5-related changes should co-occur with lysosome/autophagy changes in independent datasets, but the direction may depend on stimulus and cell state.
3. If the proposed relationship is merely a general IFN-state effect, conditioning on robust IFN-response measurements should substantially attenuate the NLRC5/lysosome association.
4. A direct GPR18–NLRC5 regulatory relationship requires perturbation and rescue; observational RNA-seq alone cannot establish it.

## Recommended experiment

Use matched-background primary microglia with factorial perturbations: control, Cnr2 loss, Gpr18 loss, Nlrc5 loss and appropriate rescue conditions. Apply vehicle, LPS, IFN-γ and combined LPS+IFN-γ in separate arms with time courses. Measure:
- RNA: Nlrc5, Gpr18, Ctsd, Ctsb, Lamp1, Cd63, Hexb, Npc2, B2m, Tap1, H2-K1, Ciita, Stat1, Irf1, Isg15.
- Protein/function: mature CTSB/CTSD, lysosomal pH/acidification, mRFP-GFP-LC3 autophagic flux, surface MHC-I, viability and inflammatory cytokines.
- Design: biological replicate as the unit, blinded processing, predeclared primary contrasts and correction for multiple comparisons.

The primary causal contrast should be whether Cnr2 perturbation changes the NLRC5/lysosomal phenotype, and whether that effect is rescued by Nlrc5 loss or altered by Gpr18 perturbation. Do not assume the direction in advance.

## Sources

- Xu et al. 2025, Journal of Neuroinflammation, DOI 10.1186/s12974-025-03585-2: https://doi.org/10.1186/s12974-025-03585-2
- Mena et al. 2026, PNAS, DOI 10.1073/pnas.2612173123: https://doi.org/10.1073/pnas.2612173123
- GEO GSE319753 (GPR18-deficient resolution-phase macrophage RNA-seq): https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE319753
- Moe et al. 2024, JCI, DOI 10.1172/JCI175205: https://doi.org/10.1172/JCI175205
- MOLITOR extraction of Moe et al. Supplemental Table 4: `gse252964-table4-gpr18-nlrc5-lysosome-extraction.md`


## Addendum: directionality across the three studies

A useful refinement is to compare the direction of selected lysosomal transcripts, not merely note that all studies mention lysosomes.

- In the Moe et al. (2024) GVHD microglia supplement, NLRC5 is higher in the CB2R−/− group (WT-versus-knockout avg_log2FC −0.17247), while CTSD and CD63 are higher in WT. GPR18 is not differentially expressed in that table.
- In Xu et al. (2025), NLRC5 knockdown/knockout increased several lysosomal hydrolase transcripts including Ctsd, and improved lysosomal acidification/autophagic-flux readouts in their ischemia/OGD-R model. This direction is compatible with the Moe table's inverse NLRC5-versus-CTSD expression pattern, but cross-study concordance is not causal proof.
- In Mena et al. (2026), myeloid Gpr18 deficiency reduced Ctsd and other lysosome/phagocytosis-associated transcripts in resolution-phase macrophages. This suggests GPR18 may support a lysosome-associated resolution program in that macrophage context.

The resulting candidate model is not a single linear pathway. It is that **NLRC5 may restrain selected lysosomal functions in an ischemic microglia context, whereas GPR18 may support selected lysosome/phagocytosis-associated gene expression during macrophage resolution**. CB2 deficiency in GVHD microglia is associated with higher NLRC5 and lower selected lysosomal transcripts, while GPR18 transcript abundance itself is unchanged in the published table. These may be parallel, opposing or context-specific regulatory influences. Direct interaction between CB2, GPR18 and NLRC5 has not been shown.

This directional comparison is a hypothesis-generating synthesis only. The Moe dataset has pooled group libraries; the Xu and Mena studies use distinct disease and cell contexts. It would be inappropriate to infer a common causal mechanism from cross-paper directions alone.
