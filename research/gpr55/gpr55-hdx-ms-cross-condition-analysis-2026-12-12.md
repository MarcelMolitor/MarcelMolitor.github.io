# GPR55 HDX-MS: cross-condition interpretation note

**Date:** 2026-12-12  
**Project:** MOLITOR Research / GPR55 structural biology  
**Status:** Literature-derived analytical note; not an independent reanalysis of raw HDX-MS data.

## Source and scope

Claff et al., *Nature Communications* 17, 11079 (2026), DOI: https://doi.org/10.1038/s41467-026-78538-1. The article reports six HDX-MS conditions, 88% sequence coverage in the receptor region, quadruplicate measurements at six labeling time points (30 s, 100 s, 1,000 s, 10,000 s, 28,800 s, 43,200 s), and 99% confidence intervals. The authors used manually curated peptide isotope profiles and a 66% deuterium-recovery back-exchange correction.

## Directly reported observations

1. **Global dynamics:** The active GPR55–G13 complex (ML184-bound) showed the highest flexibility across multiple receptor peptides at the longest labeling time. Apo GPR55 often overlapped with the active-state complex, which the authors interpret as consistent with high constitutive activity.
2. **N171Q–BI-6229:** The N171Q active-state complex showed greater protection across multiple peptides than the ML184-bound active complex, sometimes approaching the protection of the inactive-state-stabilized construct. This is an important warning against equating the label “active state” with uniformly higher HDX.
3. **Ligand-pocket/ECL2 region:** BI-6229 and BI-8310 reduced deuterium uptake in peptides #37–47 relative to ML184 and apo, consistent with stabilization of the extracellular ECL2-adjacent ligand-binding region by the pyrrolo[3,4-c]pyrazole scaffold.
4. **ECL2 glycopeptides:** HDX-MS detected only non-glycosylated ECL2 peptides. The authors suggest low signal intensity and glycan heterogeneity as likely reasons glycosylated peptides were not identified. Therefore HDX-MS does not directly measure the dynamics of the glycosylated N171 peptide population.
5. **Helix VII/VIII switch:** The I292–E294 peptide around the VII/VIII kink had lower uptake in the inactive-state-stabilized construct than in the active samples, consistent with a more continuous helix and reduced solvent exposure in the inactive construct. The M297–I299 helix VIII peptide remained highly deuterated across conditions.
6. **G-protein interface:** Gα13 showed extensive deuteration, including its receptor-contacting α5 helix, but the study did not include isolated G13 as a comparator. The data therefore do not establish how much protection or exposure is caused by receptor binding.

## Analytical interpretation (inference, not direct author claim)

The HDX dataset supports a **region- and ligand-dependent conformational ensemble**, not a single scalar “activation flexibility” measure. Three separable axes should be kept distinct:

- extracellular pocket/ECL2 stabilization by antagonist-like ligands;
- the VII/VIII kink state associated with the inactive-state-stabilized construct;
- global receptor flexibility/constitutive activity across apo and active G13-bound conditions.

The N171Q–BI-6229 result is particularly important: a G13-coupled complex can display comparatively strong protection in several regions. This may reflect ligand-specific stabilization and the engineered N171Q background, rather than a contradiction of activation. Because N171Q removes the glycosylation sequon and changes the amino acid, glycan loss cannot be isolated from local sequence/structural effects.

## Key confounders and limits

- The inactive construct includes bRIL in ICL3 and S108K; its reduced flexibility is not attributable to ligand or activation state alone.
- N171Q is a sequence mutation, not a clean enzymatic deglycosylation manipulation.
- Glycosylated ECL2 peptides were not observed in HDX-MS; the central glycan-bearing segment is therefore not directly resolved by this assay.
- The Gα13 comparison lacks an isolated G13 reference.
- Quadruplicate HDX measurements are technical measurements as reported; do not treat them as four independent biological replicates.
- This note does not reprocess Supplementary Data 4 or Source Data and reports no new statistical tests.

## Highest-value next analysis

1. Retrieve Supplementary Data 4 (HDX data table) and the article Source Data workbook.
2. Extract peptide sequence, residue mapping, condition, time point, uptake, uncertainty, and missingness without collapsing conditions.
3. Prioritize peptides #37–47 (extracellular pocket/ECL2-adjacent), the I292–E294 VII/VIII kink peptide, M297–I299, and the reported active-state flexible peptide set.
4. Reconstruct condition-by-time uptake profiles and effect contrasts, retaining the authors' correction and uncertainty metadata.
5. Keep glycopeptide MS/MS evidence (Supplementary Data 1) separate from HDX evidence; integrate only at the level of mapped receptor region and with explicit caveats.

## Research question generated

**MOL-GPR55-004 (candidate):** Do ligand-dependent protection patterns around ECL2 and the VII/VIII switch predict distinct GPR55 conformational ensembles independently of the N171 glycosylation state?

This is a candidate question, not a validated hypothesis or discovery. Test it only after extracting the underlying supplementary tables and checking peptide coverage and condition comparability.

## Sources

- Main article: https://www.nature.com/articles/s41467-026-78538-1
- Supplementary file description: https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41467-026-78538-1/MediaObjects/41467_2026_78538_MOESM2_ESM.pdf
- PMC supplementary file index: https://pmc.ncbi.nlm.nih.gov/articles/PMC13695653/


## Addendum — residue-level exception in the inactive construct (2026-12-12)

### Direct article observation
The article identifies peptide **F276–C281 (7.41–7.46)** as an exception to the overall low-flexibility pattern of the inactive-state-stabilized construct: this peptide showed markedly increased deuterium uptake in that construct compared with all other samples. The segment includes **N278 (7.43)**. In the active-state structural model, N278 engages in a hydrogen bond with **Y101 (3.32)**, forming a lid over the peptide. In the inactive state, this interaction is absent and ECL2 is displaced from the binding pocket; the authors suggest that this may increase solvent exposure from the extracellular side.

### Why this matters
This is a region-specific exception to any simple model in which the inactive construct is uniformly more protected. The same construct can be globally less flexible while one extracellular peptide is more solvent-exposed. This strengthens the need to analyze HDX by mapped peptide region and not by a single receptor-wide flexibility score.

### Testable MOLITOR research question (candidate, not validated)
**MOL-GPR55-005:** Is the solvent exposure of the F276–C281 / N278 region coupled to the Y101–N278 interaction and ECL2 position, and does that local relationship persist across ligand conditions?

A valid test requires:
1. Extracting the F276–C281 uptake values and uncertainty at all six time points across all six conditions from Supplementary Data 4.
2. Mapping the peptide and N278/Y101 geometry consistently onto the relevant deposited structures, while recording construct mutations and missing residues.
3. Comparing local uptake with the ECL2-adjacent peptide set (#37–47) and the I292–E294 VII/VIII kink peptide.
4. Avoiding causal language: HDX reports exchange/protection, while the structural hydrogen bond is a static model observation. The combined evidence can motivate a coupling model but does not prove that the hydrogen bond causes the uptake difference.

### Boundary
No peptide-level values were extracted in this update, no new statistical test was run, and this candidate must not be presented as a discovery. The source supports the qualitative observation and structural rationale; the quantitative reproduction remains pending.
