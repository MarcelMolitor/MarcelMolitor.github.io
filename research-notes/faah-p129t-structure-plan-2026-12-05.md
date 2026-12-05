# FAAH rs324420 / Pro129Thr structural research plan — 2026-12-05

## Literature basis
- [Sipe et al. 2002](https://pmc.ncbi.nlm.nih.gov/articles/PMC123078/): increased trypsin sensitivity of P129T human FAAH.
- [Chiang et al. 2004](https://pubmed.ncbi.nlm.nih.gov/15254019/): reduced cellular expression and activity.
- [Boileau et al. 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4527995/): P129 located on cytoplasmic loop near catalytic Lys142; PET binding affinity effects cannot be excluded. These mechanisms are not novel discoveries of this programme.

## Candidate structural resources
| Resource | Type | Use |
|---|---|---|
| [O00519](https://www.uniprot.org/uniprotkb/O00519/entry) | Human reference sequence | canonical numbering |
| [AF_AFO00519F1](https://www.rcsb.org/structure/AF_AFO00519F1) | Predicted human FAAH | reference local geometry, not experiment |
| [2VYA](https://www.rcsb.org/structure/2VYA) | Humanized rat FAAH, 2.75 Å | experimental homolog, not human WT |
| [3QKV](https://www.rcsb.org/structure/3QKV) | Rat FAAH | experimental homolog |

No experimentally matched human P129 versus T129 pair was identified in this preliminary search. This is not exhaustive.

## Proposed analysis
1. Download canonical human and rat sequences and coordinates; archive SHA-256, accession, model version, chain and construct. Align sequences before selecting homologous positions.
2. Verify P129 and catalytic residues K142, S217, S241 against human reference; report missing atoms and mapping ambiguity.
3. Compute P129 backbone phi/psi, solvent-accessible surface area, nonlocal contacts within 4/6/8 Å and minimum heavy-atom distances to catalytic residues. Separate predicted monomer from experimental oligomers and record local pLDDT versus crystallographic quality metrics.
4. Only then consider matched P129T models using the same modeling pipeline and replicate initializations. Static models cannot establish proteolysis rates or folding free energies. No direct comparison of genotype-specific brain activity from coordinates.
5. Seek independent biochemical validation; retain negative results.

Deutsch: Die Position P129 liegt laut Literatur in einer zytoplasmatischen Schleife nahe K142. Ziel ist eine nachvollziehbare Kartierung, nicht die erneute Behauptung eines bekannten Mechanismus. Keine Koordinatenmessung oder Mutantensimulation wurde in dieser Runde ausgeführt.
