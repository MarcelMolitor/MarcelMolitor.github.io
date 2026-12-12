# MOL-GPR55: HDX-MS methods audit and comparison matrix

**Date:** 2026-12-12  
**Status:** methods-level audit from the primary article; no raw spectra or supplementary tables reanalysed  
**Primary source:** Claff et al., Nature Communications (2026), DOI 10.1038/s41467-026-78538-1

## Verified experimental design

The article's HDX-MS methods describe six GPR55 sample conditions:

1. GPR55–Gα13β1γ2–ScFv16 with ML184.
2. GPR55-N171Q–Gα13β1γ2 with BI-6229.
3. GPR55 with BI-6229.
4. GPR55 with BI-8310.
5. Apo GPR55.
6. Inactive-state-stabilized GPR55-bRIL with BI-6229.

Deuterium labelling was performed at 25 °C at six time points: 30 s, 100 s, 1,000 s, 10,000 s, 28,800 s and 43,200 s. The methods state that quadruplicate samples were prepared at each time point. The article reports 66% deuterium recovery/back-exchange correction, manual inspection and curation of peptide isotopic profiles, and HDExaminer v3.4.2 analysis. Significance was assessed using a 99% confidence interval, p<0.01 and Welch's unequal-variance t-test on replicate uptake measurements.

**Interpretation caution:** “quadruplicate” describes the replicate measurements in this HDX experiment. The available methods text does not establish that these are four independent biological preparations. They must not be presented as n=4 biological replicates without sample-preparation provenance.

## What this design permits — and what it does not

- BI-6229-bound GPR55 versus BI-8310-bound GPR55 is the most direct ligand-associated comparison among the listed conditions, but protein preparation, receptor state and other experimental factors still need to be checked in the supplement.
- Apo versus ligand-bound WT-like GPR55 can inform ligand-associated protection patterns, subject to construct and preparation matching.
- GPR55-N171Q–Gα13β1γ2–BI-6229 versus WT-like GPR55–Gα13β1γ2–ML184 changes both receptor mutation and ligand; it is not an isolated N171Q effect.
- Inactive bRIL-stabilized GPR55 versus other GPR55 conditions includes a construct/stabilization difference. Do not attribute all uptake differences solely to receptor conformation.
- HDX-MS does not directly measure the glycan composition at N171. Glycopeptide MS/MS and HDX-MS answer related but distinct questions.

## Coverage and missingness rules

The supplementary descriptions state that missing peptide/condition combinations are explicitly indicated in the uptake plots. Therefore:
- retain a peptide-by-condition coverage matrix;
- do not impute absent peptides as zero uptake;
- do not interpret a missing peptide as evidence of no structural change;
- prioritize ECL2/N171-adjacent peptides only if actually identified and confidently mapped;
- distinguish peptide-level uptake from residue-level localization, because overlapping peptides and exchange kinetics limit residue-specific inference.

## Next analysis sequence

1. Download Supplementary Data 1 and map every glycopeptide spectrum to peptide, glycosite, glycoform and condition.
2. Download Supplementary Data 4 and extract peptide sequence, condition, time point, uptake, uncertainty and missingness.
3. Reconcile Supplementary Tables 9–10 with Data 4; record all differences and thresholds.
4. Build a six-condition peptide coverage matrix and identify which regions span ECL2, N171, TM7 and helix VIII.
5. Reproduce selected reported contrasts only after the replicate structure and table schema are understood.
6. Integrate with 9TC7/9TC8/9TC9 only after accounting for mutation, ligand, G-protein and fusion/stabilization differences.

## Current decision

**GO:** supplement extraction, metadata audit, peptide mapping and coverage analysis.

**NO-GO:** claiming a new conformational mechanism, independent replication, residue-level dynamics, or biological n=4 based only on the methods description.

## Sources

- Claff T et al. (2026). *Molecular insights into GPR55 modulation reveal an atypical activation mechanism and glycosylation-dependent efficacy regulation.* Nature Communications 17, 11079. DOI: [10.1038/s41467-026-78538-1](https://doi.org/10.1038/s41467-026-78538-1). Methods and data availability: [PubMed PMID 42926240](https://pubmed.ncbi.nlm.nih.gov/42926240/); [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13695653/).
- Supplementary-file descriptions: [MOESM2 PDF](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41467-026-78538-1/MediaObjects/41467_2026_78538_MOESM2_ESM.pdf).
- Raw glycoproteomics dataset: [PRIDE PXD078417](https://www.ebi.ac.uk/pride/archive/projects/PXD078417).
