# MOL-ECS-004 — TREM2–SYK–PLCγ2 signaling and 2-AG turnover in human iPSC-microglia

**Status:** literature-grounded research hypothesis and analysis plan; not an original replication.  
**Date:** 2026-12-07.

## Triggering evidence

van Egmond et al. reported in *Science Signaling* (1 December 2026; 19(966); DOI: 10.1126/scisignal.aee6142) that activation of TREM2 in human iPSC-derived microglia stimulated SYK phosphorylation followed by PLCγ2 phosphorylation and a transient increase in the endocannabinoid 2-arachidonoylglycerol (2-AG). Despite the 2-AG increase, prostaglandin production did not rise, including under inflammatory conditions; it was reduced, in part through MAGL-mediated 2-AG degradation. The authors report that the responses were absent in PLCG2-null iMG and that PLCγ2 P522R iMG phenocopied key aspects of the response.

This is a newly published primary study and provides direct functional evidence for a TREM2-to-endocannabinoid signaling connection in human iPSC-microglia. It is substantially more direct than inferring ECS involvement from transcript abundance alone.

**Primary citation:** van Egmond N, Pavlovic A, Sudharshan T, Stephanus J, Ruf I, Olivieri D, Hierl M, Banfai B, Gutbier S, van der Stelt M, Wanke F, Collin L. “PLCγ2 activity links TREM2 activation to the endocannabinoid system but not to prostaglandin production in human iPSC-derived microglia.” *Science Signaling*. 2026;19(966). DOI: 10.1126/scisignal.aee6142. PMID: 43118263.

## Mechanistic map (as reported)

TREM2 agonist → SYK phosphorylation → PLCγ2 phosphorylation → transient 2-AG increase → MAGL-mediated 2-AG turnover (contributes to reduced prostaglandin output).

The abstract supports the pathway order and reported effects above. It does not by itself establish every intermediate enzyme responsible for 2-AG synthesis, the exact kinetics, or a universal response across microglial states. Those details require full-text methods/results and independent replication.

## Relevance to existing MOLITOR work

1. **GSE306820 marker audit:** the author-provided DEG table for a separate TREM2 agonist-antibody experiment showed no FDR-significant canonical ECS transcript in our 57-marker panel, with selective LAMP3 induction. This does not conflict with a transient 2-AG increase: metabolite abundance and enzyme activity can change without detectable mRNA changes. Do not describe the two agonist experiments as the same intervention or dataset.
2. **GSE219284 TREM2-ASO xenograft:** FAAH was higher at one week and GPR18 at four weeks in the TREM2-ASO arm. This is a different perturbation (knockdown/ASO), model environment and time course. The new paper motivates testing whether TREM2 loss changes lipid mediator turnover, but does not validate our RNA-seq observations mechanistically.
3. **MOL-ECS-003:** revise the framing. TREM2 perturbation can influence ECS function even when canonical ECS transcripts do not pass differential-expression thresholds. The question is not simply whether ECS genes change, but whether TREM2–PLCG2 signaling changes 2-AG synthesis/turnover and downstream eicosanoid balance.

## Updated hypothesis

**MOL-ECS-004:** TREM2 activation regulates microglial 2-AG availability through a SYK–PLCγ2-dependent signaling response and MAGL-associated turnover, producing a dissociation between transient endocannabinoid abundance and prostaglandin output. This functional lipid response may be poorly captured by steady-state ECS transcriptomics.

This is a literature-derived hypothesis, not a new discovery by MOLITOR.

## Testable predictions

- TREM2 agonism should produce a time-dependent 2-AG response that may be missed by a single late sampling point.
- PLCG2 loss should attenuate or abolish the TREM2-associated 2-AG response, as reported by van Egmond et al.
- MAGL activity and 2-AG turnover should help explain why prostaglandins do not rise in parallel with 2-AG.
- Inflammatory co-stimulation may change the magnitude or duration of the lipid response without necessarily reversing the reported prostaglandin direction.
- FAAH/AEA should be measured as a parallel branch, but the cited study's abstract specifically highlights 2-AG/MAGL; it does not establish an AEA response.

## MOLITOR analysis plan

1. Obtain the full text, supplement, exact agonist identity, concentrations, stimulation durations, inflammatory co-stimuli, replicate counts, lipidomics assay details, and raw/processed data availability.
2. Extract time-resolved values for 2-AG, arachidonic acid, prostaglandins and other measured lipid mediators; preserve units, normalization and replicate structure.
3. Extract PLCγ2 phosphorylation, SYK phosphorylation, MAGL activity/protein, and PLCG2 genotype/KO comparisons.
4. Build a data provenance table distinguishing measured values, author-reported qualitative findings, and MOLITOR interpretations.
5. Search for independent human iPSC-microglia datasets with TREM2 agonism, PLCG2 perturbation, MAGL perturbation and targeted lipidomics.
6. Only perform quantitative reanalysis if raw or tabulated data with adequate sample-level metadata are available. Do not digitize plots as if they were raw data without labeling uncertainty.
7. Design a future matched experiment with early time points, vehicle/isotype controls, TREM2 agonist, PLCG2 loss/rescue, MAGL perturbation, ± inflammatory stimulus, targeted 2-AG/AEA/eicosanoid lipidomics, enzyme activity and viability controls.

## Essential limitations

- The evidence is in vitro human iPSC-derived microglia, not a clinical trial or patient outcome study.
- A transient 2-AG increase does not imply a sustained increase in ECS tone or CB1/CB2 receptor activation.
- Reduced prostaglandins despite increased 2-AG is a study-specific functional result; do not generalize to all cell types, stimuli or time points.
- MAGL contribution is reported as partial; do not imply MAGL is the sole mechanism.
- The paper's results do not prove that the GSE219284 FAAH/GPR18 transcript changes are downstream of the same pathway.
- No therapeutic recommendation follows from these cell experiments.

## Research conclusion

The strongest current evidence for a direct TREM2–ECS connection is functional rather than transcriptional: TREM2–SYK–PLCγ2 signaling is linked to a transient 2-AG increase, while prostaglandin output is not increased and is instead reduced in the reported human iPSC-microglia experiments. MOLITOR should now prioritize time-resolved lipid mediator and enzyme-activity evidence alongside RNA-seq.

## Sources

- Primary paper DOI: https://doi.org/10.1126/scisignal.aee6142
- PMID: https://pubmed.ncbi.nlm.nih.gov/43118263/
- Bibliographic record and abstract: https://www.scilit.com/publications/05014d6596ae8ac6bcb0d44b4bb68a92
- Related MOLITOR analysis: [GSE306820_TREM2_MARKER_RESULTS.md](GSE306820_TREM2_MARKER_RESULTS.md)
- Related MOLITOR analysis: [GSE219284_HUMAN_MICROGLIA_ECS_AUDIT.md](GSE219284_HUMAN_MICROGLIA_ECS_AUDIT.md)


## Deeper extraction — agonist modality, kinetics and inflammatory context (2026-12-07)

A secondary technical briefing summarizing the paper's experimental details reports the following; these details must be checked against the publisher full text and supplement before quantitative reuse:

- The small-molecule agonist SM 3969 / VG-3927 produced a transient 2-AG increase at approximately 30 minutes. The large-molecule agonist (LM Alector) activated proximal signaling but did not produce the same 2-AG increase.
- The briefing reports 10 nM LM Alector and 100 nM SM 3969 for proximal signaling comparisons; it separately reports 1 μM SM 3969 in the LPS/prostaglandin experiment. These are distinct experimental conditions.
- In the LPS paradigm, 25 ng/mL LPS for 6 h increased PGD2 in WT iMG, while SM 3969 reduced PGD2 below baseline. PGE2 did not significantly increase with SM 3969 + LPS. These are condition-specific cellular results.
- Partial MAGL inhibition (MAGLi 432, reported 100 nM) increased 2-AG further in combination with SM 3969 compared with MAGL inhibition alone; the briefing reports activity-based target engagement with LEI-463.
- PLCγ2P522R reportedly had higher basal 2-AG, arachidonic acid and PGE2. Baseline abundance must be distinguished from agonist-induced change.

### Revised interpretation

The study is not simply evidence that “TREM2 activation increases 2-AG.” The response appears agonist-modality-dependent and transient. Proximal SYK/PLCγ2 phosphorylation is not sufficient by itself to infer a 2-AG increase. Receptor clustering, signaling duration, compartmentalization and downstream MAGL activity are possible determinants, but remain hypotheses pending primary-source verification.

### Required verification before quantitative reuse

1. Obtain the publisher full text and supplementary files.
2. Verify agonist identities, concentrations, exposure times, genotypes and replicate numbers from figure legends/methods.
3. Locate the authors' LC-MS and NanoString datasets reportedly deposited on Dryad; retrieve sample-level tables and metadata.
4. Recalculate contrasts only where sample-level data and normalization details permit.
5. Separate PGD2 and PGE2, cellular versus secreted fractions, basal versus stimulated levels, and WT versus edited genotypes.

**Provenance note:** Abstract-level conclusions are supported by the primary bibliographic record. The added condition-level numbers above were surfaced in a secondary technical briefing and are provisional pending primary-source verification. They are not a MOLITOR reanalysis.
