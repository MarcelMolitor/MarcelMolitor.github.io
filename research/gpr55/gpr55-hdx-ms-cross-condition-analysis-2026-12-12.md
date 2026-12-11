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
