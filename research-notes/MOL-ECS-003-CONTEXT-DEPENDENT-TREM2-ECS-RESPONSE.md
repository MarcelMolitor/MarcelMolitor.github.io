# MOL-ECS-003 — context-dependent TREM2/ECS transcriptional response
**Status:** exploratory cross-study synthesis; AI-assisted secondary analysis, not peer-reviewed.  
**Date:** 2026-12-07.

## Question
Does perturbing TREM2 produce a consistent canonical ECS transcriptional signature in human iPSC-derived microglia, or does the response depend on perturbation direction, time and model context?

## Evidence set A — GSE219284 (TREM2-targeting ASO xenograft)
The completed DESeq2 audit used human-only reads from sorted human iPSC-derived microglia xenotransplanted into APP-NL-G-F mouse brain (n=4/group/time; 1 and 4 weeks). TREM2-ASO was associated with:
- FAAH: +1.42 log2FC at 1 week, FDR 0.018; not significant at 4 weeks.
- GPR18: +1.02 log2FC at 4 weeks, FDR 0.021; not significant at 1 week.
- Other highlighted canonical ECS markers CNR2, GPR55 and DAGLA did not pass FDR in the reported contrasts.
This is a knockdown/ASO perturbation in a xenograft environment, not acute receptor agonism in vitro.

Source audit: [GSE219284_HUMAN_MICROGLIA_ECS_AUDIT.md](GSE219284_HUMAN_MICROGLIA_ECS_AUDIT.md).

## Evidence set B — GSE306820 (TREM2 agonist antibody in vitro)
The author-provided DEG table audit extracted 57 prespecified genes. In TREM2 agonist vs isotype IgG:
- No canonical ECS gene in the panel passed whole-transcriptome BH FDR < 0.05.
- LAMP3 increased (+1.725 log2FC; FDR 7.24e-06).
- CCL22, TNC, NR4A3 and CCL1 increased; LGI2 decreased (all FDR < 0.05).
- In IgG vs untreated control, none of the 57 selected markers passed FDR < 0.05.
This is an agonist-antibody intervention over 24 h in cultured iPSC-derived microglia; it is not equivalent to TREM2 knockdown.

Source audit: [GSE306820_TREM2_MARKER_RESULTS.md](GSE306820_TREM2_MARKER_RESULTS.md).

## Synthesis
The two datasets do **not** support a universal canonical ECS transcript response to all TREM2 perturbations. They nominate a more specific hypothesis: ECS enzyme/receptor transcript changes may be time- and context-dependent during TREM2 loss/ASO exposure, while acute TREM2 agonism may produce a stronger chemokine/extracellular-matrix and selective LAMP3 response without detectable canonical ECS transcriptional changes.

This is not a direct contradiction and does not establish a causal TREM2→ECS pathway: perturbation direction (loss vs agonism), duration (weeks vs 24 h), environment (xenograft vs culture), donor/cell model and sequencing pipeline differ.

## Next tests
1. Retrieve and analyze raw GSE306820 counts with sample-level metadata, if possible, to independently reproduce the author tables and compare the four groups.
2. Seek a separate dataset with TREM2 loss and agonism in a matched microglial model and comparable time point.
3. Examine endocannabinoid lipid mediator concentrations (AEA, 2-AG and relevant precursors/products), FAAH/MAGL enzyme activity and receptor protein/signaling; RNA alone cannot resolve functional ECS tone.
4. Pre-register gene sets and contrast directions; report effect sizes, confidence intervals and BH FDR, with donor/batch structure respected.

## Conclusion
MOL-ECS-003 is a testable, evidence-calibrated hypothesis of context-dependent ECS transcription under TREM2 perturbation. It is not a new mechanistic discovery and should remain labelled exploratory until matched replication and functional measurements are available.


## Update 2026-12-07 — functional evidence changes the framing

A newly published primary study by van Egmond et al. (*Science Signaling*, 1 Dec 2026; DOI 10.1126/scisignal.aee6142; PMID 43118263) reports TREM2→SYK→PLCγ2 signaling, a transient increase in 2-AG, and reduced rather than increased prostaglandin output, partly through MAGL-mediated 2-AG degradation, in human iPSC-derived microglia. The response was absent in PLCG2-null cells and key features were phenocopied by PLCγ2 P522R.

This means the earlier emphasis on canonical ECS mRNA was incomplete: ECS function and lipid mediator abundance can change without significant steady-state ECS transcript changes. The GSE306820 marker audit and this newly published functional study are different experiments and must not be conflated. The TREM2-ASO transcript observations in GSE219284 remain separate and do not establish this mechanism.

The refined question is whether perturbation direction, duration, microglial state and PLCγ2/MAGL activity determine the relationship between ECS transcript abundance, 2-AG availability and prostaglandin output. See [MOL-ECS-004](MOL-ECS-004-TREM2-PLCG2-2AG-LIPID-SIGNALING.md) for the detailed evidence and analysis plan.
