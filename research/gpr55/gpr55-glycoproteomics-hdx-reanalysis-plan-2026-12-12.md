# MOL-GPR55: glycoproteomics and HDX-MS data reanalysis plan

**Date:** 2026-12-12  
**Status:** public-data discovery and analysis plan; no raw-data reanalysis performed  
**Related structures:** PDB 9TC7, 9TC8, 9TC9  
**Primary paper:** Claff et al., Nature Communications (2026), DOI 10.1038/s41467-026-78538-1

## New public data resource identified

The paper's data-availability statement links its raw LC-MS/MS files for site-specific glycan characterization to ProteomeXchange/PRIDE accession **PXD078417**, titled *Site-specific Glycan Pattern Characterization of GPR55 Using LC-IMS-MS/MS*.

The indexed dataset description identifies:
- Human GPR55 expressed in insect (Trichoplusia ni) and HEK293 cells, plus the N171Q mutant.
- Site-specific comparison of N5 and N171 glycosylation.
- Host-dependent glycan composition, glycoform diversity, fucosylation and relative site occupancy.
- LC-IMS-MS/MS glycoproteomics.

This creates a route to inspect the underlying evidence for the reported expression-system-dependent and site-specific glycosylation differences.

**Data access status:** the accession and dataset description are verified in public index records, but the complete PRIDE file manifest, raw-file sizes, SDRF/sample-to-file mapping, and downloaded raw files have not yet been inspected in this work session. No spectra have been reprocessed and no new glycan assignments or occupancy estimates have been calculated.

## Additional supplementary data from the paper

The supplementary-file description identifies:
1. **Supplementary Data 1:** MS/MS spectra of GPR55 glycopeptides, including site-specific glycosylation across expression systems and receptor mutants.
2. **Supplementary Data 2:** HDX-MS deuterium-uptake plots for GPR55 peptides across six conditions; quadruplicate measurements and 99% confidence intervals are described.
3. **Supplementary Data 3:** HDX-MS deuterium-uptake plots for the Gβ₂-Gα₁₃ portion.
4. **Supplementary Data 4:** HDX-MS data table for GPR55 and Gβ₂-Gα₁₃ peptides.
5. **Supplementary Movie 1:** structural morph of the inactive-to-active BI-6229-bound receptor comparison.

These supplements may permit a more direct audit of peptide coverage, missingness, uncertainty and condition-specific HDX patterns before raw-file reprocessing.

## Proposed reanalysis workflow

### A. Metadata and provenance gate
- Retrieve the complete PXD078417 project record and file manifest.
- Record raw-file names, file types, sizes, checksums, instrument/run metadata and sample labels.
- Resolve which files correspond to insect-cell WT, HEK-cell WT and N171Q preparations.
- Check whether biological replicates are present and distinguish them from technical injections.
- Determine whether an SDRF-Proteomics experimental-design file is available.
- Preserve the dataset's own terms of use; do not assume CC BY 4.0.

### B. Glycopeptide evidence audit
- Obtain Supplementary Data 1 and map spectra to peptide sequence, glycosite (N5 or N171), glycoform and expression condition.
- Check diagnostic oxonium ions and peptide-plus-glycan fragment evidence where annotated.
- Inspect site localization confidence and ambiguous peptide assignments.
- Compare glycoform diversity and fucosylation by expression system only where the underlying denominators and replicate structure support it.
- Treat occupancy as a quantitative estimate only if the measurement and normalization design supports that inference; spectral counts alone are not automatically occupancy.

### C. HDX-MS evidence audit
- Retrieve Supplementary Data 2–4.
- Build a peptide-by-condition coverage matrix for GPR55 and Gβ₂-Gα₁₃.
- Explicitly retain missing peptide/condition combinations; do not interpret absence as zero uptake or no structural change.
- Recheck reported uncertainty and replicate structure before any reanalysis.
- Prioritize ECL2/N171-adjacent coverage and the proposed helix VII/VIII switch, but do not claim direct N171 glycan dynamics if the peptide is absent or not glycosylated in the HDX experiment.

### D. Structural integration
- Keep the 9TC7/9TC8 inactive structures separate from 9TC9, which is an N171Q active Gα₁₃ complex.
- Any comparison of 9TC7/9TC9 is confounded by mutation, receptor state, G-protein engagement and construct composition.
- Use glycoproteomics to characterize biochemical context, not to erase those structural confounders.
- Distinguish direct observations, authors' interpretations and new hypotheses.

## Research questions enabled

**MOL-GPR55-003:** Does native-cell GPR55 glycosylation regulate receptor maturation and pathway-specific signaling?

**MOL-GPR55-008:** Are the reported N5/N171 glycoform differences robust across expression systems when assessed at the spectrum and peptide level?

**MOL-GPR55-009:** Does the published HDX-MS peptide coverage independently support localized changes around ECL2 and the helix VII/VIII activation network?

These are research questions, not established findings.

## Current decision

**GO:** inspect supplementary spectra, HDX tables and PRIDE metadata/file manifest.

**NO-GO for new quantitative claims:** until sample-to-file mapping, replicate structure, raw files and processing metadata are checked.

## Sources
- Claff T et al. (2026). *Molecular insights into GPR55 modulation reveal an atypical activation mechanism and glycosylation-dependent efficacy regulation.* Nature Communications 17. DOI: [10.1038/s41467-026-78538-1](https://doi.org/10.1038/s41467-026-78538-1).
- PRIDE/ProteomeXchange: [PXD078417](https://www.ebi.ac.uk/pride/archive/projects/PXD078417).
- Indexed dataset summary: [OmicsDI PXD078417](https://www.omicsdi.org/dataset/pride/PXD078417).
- Supplementary-file descriptions: [Supplementary Data description PDF](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41467-026-78538-1/MediaObjects/41467_2026_78538_MOESM2_ESM.pdf).
