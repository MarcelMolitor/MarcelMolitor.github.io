# AEA / 2-AG × CB1 / CB2 — primary evidence pilot

**Date:** 2026-12-12  
**Scope:** Four source-network edges only: AEA–CNR1, AEA–CNR2, 2-AG–CNR1, 2-AG–CNR2.  
**Status:** bounded primary-literature screen; human curation and exact ChEMBL activity-record reconciliation remain pending.

## Executive result

The pilot found primary functional evidence for all four ligand–receptor pairs, but in two different biological systems:

- **CB1:** Savinainen et al. (2001) compared AEA and 2-AG in rat cerebellar membranes using agonist-stimulated [35S]-GTPγS binding. Both compounds were tested in a native-tissue CB1-dependent G-protein assay. 2-AG showed full-efficacy agonism, with its apparent potency affected by substantial enzymatic degradation; AEA was stable in the reported membrane incubation and showed partial agonist efficacy in the study's comparative framework.
- **CB2:** Sugiura et al. (2000) examined human HL-60 cells expressing endogenous CB2. 2-AG caused a rapid transient intracellular Ca2+ response; this was blocked by the CB2-selective antagonist SR144528, not by the CB1 antagonist SR141716A, and was abolished by pertussis toxin. AEA was described as a weak partial agonist in the same response system.

These observations support the four source label pairs as **context-specific functional pharmacology**, not as interchangeable direct binding interactions.

## Evidence table

| Source edge | Primary source | System / species | Assay and result | Interpretation limit |
|---|---|---|---|---|
| ECSNET-001 AEA–CNR1 | Savinainen et al. 2001; PMID 11588122; DOI 10.1038/sj.bjp.0704297 | Rat cerebellar membranes / brain sections | Agonist-stimulated [35S]-GTPγS; AEA tested, partial agonist efficacy described | Native tissue; GDP and assay context affect efficacy; not a Ki |
| ECSNET-002 AEA–CNR2 | Sugiura et al. 2000; PMID 10617657; DOI 10.1074/jbc.275.1.605 | Human HL-60 cells expressing endogenous CB2 | Intracellular Ca2+ response; AEA weak partial agonist | Functional pharmacology, not purified/recombinant receptor binding |
| ECSNET-007 2-AG–CNR2 | Sugiura et al. 2000; PMID 10617657; DOI 10.1074/jbc.275.1.605 | Human HL-60 cells expressing endogenous CB2 | Ca2+ transient blocked by SR144528, not SR141716A; pertussis toxin abolished response | Supports CB2-dependent signaling in this cell system; no binding affinity inferred |
| ECSNET-008 2-AG–CNR1 | Savinainen et al. 2001; PMID 11588122; DOI 10.1038/sj.bjp.0704297 | Rat cerebellar membranes / brain sections | Agonist-stimulated [35S]-GTPγS; 2-AG full-efficacy agonist | 2-AG is labile; enzymatic degradation materially changes apparent potency |

## Critical methodological points

1. **Do not pool assay classes.** [35S]-GTPγS and intracellular Ca2+ readouts are functional signaling assays, not direct ligand-binding assays.
2. **Do not transfer species.** The CB1 evidence here is rat native tissue. The CB2 evidence is a human cell line with endogenous receptor expression. These are not equivalent to recombinant human CNR1/CNR2 assays.
3. **Do not invent numeric potency.** No single Ki, Kd, IC50 or EC50 is entered from these primary-paper summaries. A numeric value requires extraction of the exact figure/table and assay conditions.
4. **2-AG degradation is a key confounder.** Savinainen et al. monitored degradation by HPLC; PMSF inhibited degradation and increased apparent agonist potency. Assay duration and FAAH/esterase inhibition must be recorded.
5. **The source network's chemical identity problem remains open.** These literature records do not validate the source repository's PubChem CIDs or chemical descriptors.

## Evidence-register updates

The following rows in `interaction_evidence_register.csv` were updated with source provenance and bounded findings:

- ECSNET-001 — AEA / CNR1
- ECSNET-002 — AEA / CNR2
- ECSNET-007 — 2-AG / CNR2
- ECSNET-008 — 2-AG / CNR1

For these four rows, evidence status is `primary_assay_verified`; chemical identity remains `candidate_source_found`; target mapping is `context_limited`. Reviewer status explicitly says AI-assisted source extraction and human curation pending.

## Primary sources

- Savinainen JR, Järvinen T, Laine K, Laitinen JT. 2001. *Despite substantial degradation, 2-arachidonoylglycerol is a potent full efficacy agonist mediating CB1 receptor-dependent G-protein activation in rat cerebellar membranes.* British Journal of Pharmacology. DOI: [10.1038/sj.bjp.0704297](https://doi.org/10.1038/sj.bjp.0704297). PMID: [11588122](https://pubmed.ncbi.nlm.nih.gov/11588122/). Full text: [PMC1572991](https://pmc.ncbi.nlm.nih.gov/articles/PMC1572991/).
- Sugiura T, Kondo S, Kishimoto S, et al. 2000. *Evidence that 2-arachidonoylglycerol but not N-palmitoylethanolamine or anandamide is the physiological ligand for the cannabinoid CB2 receptor: comparison of the agonistic activities of various cannabinoid receptor ligands in HL-60 cells.* Journal of Biological Chemistry. DOI: [10.1074/jbc.275.1.605](https://doi.org/10.1074/jbc.275.1.605). PMID: [10617657](https://pubmed.ncbi.nlm.nih.gov/10617657/).

## Next decisive action

Human curator should inspect the full figures/tables and supplement of both primary papers, transcribe exact concentration-response values (if available) and assay details, then query ChEMBL by the confirmed molecule and target identifiers to reconcile individual activity IDs with assay and document records. Until then, retain qualitative functional evidence only and do not assign potency rankings.


## ChEMBL / IUPHAR crosswalk extension (2026-12-12)

The IUPHAR/BPS Guide to Pharmacology ligand activity charts provide a useful cross-database index to ChEMBL-linked ligand and species-specific target records:

| Ligand | ChEMBL molecule | Target | Species | ChEMBL target | UniProt |
|---|---|---|---|---|---|
| AEA | CHEMBL15848 | CNR1 | Human | CHEMBL218 | P21554 |
| AEA | CHEMBL15848 | CNR2 | Human | CHEMBL253 | P34972 |
| 2-AG | CHEMBL122972 | CNR1 | Human | CHEMBL218 | P21554 |
| 2-AG | CHEMBL122972 | CNR1 | Rat | CHEMBL3571 | P20272 |
| 2-AG | CHEMBL122972 | CNR2 | Human | CHEMBL253 | P34972 |
| 2-AG | CHEMBL122972 | CNR2 | Mouse | CHEMBL5373 | P47936 |
| 2-AG | CHEMBL122972 | CNR2 | Rat | CHEMBL2470 | Q9QZN9 |

The 2-AG identity page cross-references PubChem CID 5282280, ChEBI CHEBI:52392 and InChIKey RCRCTBLIHCHWDZ-DOFZRALJSA-N. This provides a reference identity candidate for 2-AG, but does not by itself reconcile the upstream ECS-Network CID/SMILES row.

The activity charts show that the literature contains both binding (B) and functional (F) assay records. Examples for 2-AG include human CB1 binding records (e.g. PMIDs 21675776 and 22044209), human CB2 binding records (e.g. PMIDs 21675776, 22044209 and 23865723), and functional activity records in CB1 NG108-15 and CB2 HL-60 cells (PMID 17110113). These are additional evidence leads, not a single comparable potency series. The chart also shows multiple species and assay systems.

**Important limitation:** the indexed activity chart does not expose the individual ChEMBL activity IDs and assay IDs in the retrieved view. Therefore `chembl_activity_id` and `chembl_assay_id` remain blank in the register. We record molecule and target crosswalks, and linked source papers, but do not claim record-level ChEMBL reconciliation. The four edge rows retain human-curation-pending status.

Sources: [AEA IUPHAR activity chart](https://www.guidetopharmacology.org/GRAC/LigandActivityRangeVisForward?ligandId=2364), [2-AG IUPHAR activity chart](https://www.guidetopharmacology.org/GRAC/LigandActivityRangeVisForward?ligandId=729), [2-AG identity record](https://www.guidetopharmacology.org/GRAC/LigandDisplayForward?ligandId=729&tab=summary), [CB2 species-specific target mapping](https://dev.guidetoimmunopharmacology.org/GRAC/ObjectDisplayForward?objectId=57).


## Reproducible ChEMBL record retrieval utility

A read-only downloader has been added: `fetch_chembl_evidence.py`. It queries the explicit ChEMBL molecule and species-specific target IDs, follows API pagination, caches raw JSON, then retrieves referenced assay and document records and exports separate CSV files plus a retrieval manifest. Network-free tests are in `test_fetch_chembl_evidence.py`. The tool does not update the evidence register automatically and has **not yet been run against the live API** in this environment. See the [README instructions](README.md#chembl-activityassaydocument-retrieval-pilot).

The ChEMBL API supports filtered activity queries and linked assay/document resources; the retrieval workflow follows the official API model. The activity chart crosswalk alone does not provide the individual activity and assay IDs needed to close this audit.
