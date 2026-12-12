# ECS-Network source-data quality audit — 2026-12-12

## Scope and provenance

This is an independent, read-only audit of the public source files accompanying:

Shridhar A, Dixit SM, Torres A, Gaudino R. *Integrative network analysis reveals organizational principles of the endocannabinoid system*. Journal of Cannabis Research 8, 83 (2026). DOI: 10.1186/s42238-026-00447-3; PMID 42129940.

Source repository: https://github.com/aanyashridhar/ECS-Network

Files inspected directly from the repository:
- `data/Nodes/ecs_chemical_nodes.csv`
- `data/Nodes/ecs_protein_nodes.csv`
- `data/Edges/ecs_protein_to_chemical_edges.csv`
- `data/Edges/ecs_protein_to_protein_edges.csv`
- Combined-network centrality CSVs and Louvain summary/communities.

The repository README describes 40 proteins, 40 chemicals, STRING PPI confidence >=0.7, ChEMBL protein–chemical associations, and NetworkX centrality/clustering/perturbation analyses. The paper describes an 80-node, 218-edge combined graph with unweighted, undirected edges.

## Critical finding 1 — chemical identity/descriptor inconsistencies

The chemical node table contains 40 rows. A direct inspection of the stored labels, PubChem CIDs, IUPAC names, SMILES and molecular formulas identifies multiple serious mismatches. These are not cosmetic spelling errors: some rows pair an ECS chemical label with a different chemical class, different molecular formula and/or different structure.

| Stored label | Repository record | Independent identity reference | Assessment |
|---|---|---|---|
| OEA | CID 5286420; C27H30N4O3S; thiazolopyrimidine IUPAC | Oleoylethanolamide: CID 5283454; C20H39NO2 | Major mismatch |
| PEA | CID 10467; icosanoic acid; C20H40O2 | Palmitoylethanolamide: CID 4671; C18H37NO2 | Major mismatch |
| THCV | CID 644011; C17H24NO4PS; phosphorus-containing IUPAC | Tetrahydrocannabivarin: CID 93147; C19H26O2 | Major mismatch |
| CBD | CID 6440190; C18H28ClNO | Cannabidiol: CID 644019; C21H30O2 | Major mismatch |
| AA | CID 5283678; C27H42O2; steroid-like IUPAC | Arachidonic acid: CID 444899; C20H32O2 | Major mismatch |
| Δ8-THC | CID 644019; cannabidiol-like record | Δ8-THC label is not cannabidiol | Major mismatch |
| THCA | CID 644017; C17H21NO4; tropane-ester IUPAC | Tetrahydrocannabinolic acid | Major mismatch |
| NAGly | CID 23667530; C16H12KNO5S; potassium/sulfate-containing record | N-arachidonoylglycine | Major mismatch |
| NADA | CID 5311436; C21H26O6; acetate-rich terpene-like IUPAC | N-arachidonoyl dopamine | Major mismatch |
| LEA | CID 5283387; C18H35NO; octadecenamide (oleamide) | Linoleoylethanolamide label | Major mismatch |
| Virodhamine | CID 6443013; hydroxy-octadecadienoic-acid IUPAC | Virodhamine is an arachidonoyl ethanolamine | Major mismatch |

Additional cannabinoid rows (including CBDA, CBDV, CBG, CBGA, CBC and CBL) also show formulas/IUPAC structures inconsistent with the stored labels on direct inspection. The table therefore needs a complete record-by-record reconciliation, not isolated manual fixes.

Independent reference records:
- PubChem OEA: https://pubchem.ncbi.nlm.nih.gov/compound/5283454
- PubChem PEA: https://pubchem.ncbi.nlm.nih.gov/compound/4671
- PubChem THCV: https://pubchem.ncbi.nlm.nih.gov/compound/93147
- PubChem CBD: https://pubchem.ncbi.nlm.nih.gov/compound/644019
- PubChem arachidonic acid: https://pubchem.ncbi.nlm.nih.gov/compound/444899

## Critical finding 2 — topology and connected components

The edge files were parsed independently and their endpoints matched against the 40 protein and 40 chemical node labels.

- Protein nodes: 40
- Chemical nodes: 40
- PPI edges: 92
- Protein–chemical edges: 126
- Combined nodes: 80
- Combined edges: 218
- Connected components: 8
- Component sizes: 73, 1, 1, 1, 1, 1, 1, 1
- Isolated nodes: HSPA1A, SLCO2B1, SLC22A5, Noladin, Virodhamine, CBL and 5-HPETE
- Edge endpoints not found in the declared node tables: 0

This means seven nodes are isolates in the combined graph. Closeness and eigenvector centrality values must be interpreted with the disconnected-component structure in mind; cross-component rankings can be misleading or mathematically dominated by the largest component. The repository's reported centrality CSVs include many exact zero closeness/eigenvector values, which is consistent with the need for component-aware reporting.

## Consequences for interpretation

1. **Do not treat the combined graph's chemical centrality rankings as biologically validated.** If the chemical node identity/structure mapping is wrong, centrality labels such as CBD, THCV, OEA or PEA may be attached to a different molecule.
2. **Do not reuse the published chemical descriptors or chemical identity table** in an independent ECS knowledge graph without re-curation.
3. Protein-only PPI analysis is not automatically invalidated by chemical metadata errors, but it requires its own audit of STRING identifiers, confidence semantics, source evidence and graph construction.
4. Even after correcting identities, the combined network remains static, unweighted and undirected. It does not encode activation/inhibition, assay context, tissue, cell state, potency, dose or time.
5. The published node-removal analysis is topological graph surgery, not a biological knockout experiment or evidence of compensatory signaling.

## Decision and priority

**Status: HIGH-PRIORITY DATA-QUALITY BLOCKER.**

- Combined network: NO-GO for mechanistic interpretation or citation of chemical-node rankings until all 40 chemical records and all 126 protein–chemical edges are reconciled.
- Chemical metadata: NO-GO for reuse pending PubChem/ChEMBL cross-validation of CID, canonical/isomeric SMILES, InChIKey, formula, stereochemistry and synonym.
- Protein-only network: conditional HOLD pending independent PPI source/provenance audit.
- Candidate MOL-ECS-NET-001: retain only as a proposed research question. Do not claim that this paper validates a cell-state-dependent network mechanism.

## Recommended reproducible repair workflow

1. Freeze a copy of the original CSVs and record repository commit/hash before changes.
2. For each of the 40 chemical labels, resolve the intended entity against PubChem and ChEMBL using exact synonyms, CAS, ChEBI/HMDB/LipidMaps where available.
3. Store canonical CID, InChIKey, canonical/isomeric SMILES, molecular formula, exact mass, stereochemistry and source accession as separately verified fields.
4. Reject a record if label-to-structure mapping is ambiguous; do not silently substitute a nearby synonym.
5. Rebuild chemical nodes from verified structures, then audit all 126 protein–chemical edges against the cited ChEMBL assay/target records. Keep assay type, species, activity type, value, units, relation operator, target mapping and source ID.
6. Recalculate network topology only after identity and edge provenance pass. Report connected components and centrality within components or use a clearly justified disconnected-graph method.
7. Compare repaired results with the published results and report all changes transparently.

## Status of this audit

This is a read-only source-data audit based on direct repository CSV inspection and independent PubChem reference records. No edits were made to the original authors' repository. No corrected network has been constructed, and no new biological mechanism is claimed.


## Expanded identity cross-checks — additional records (2026-12-12)

Further checks against current PubChem records confirm that the issue extends beyond the initial examples:

| Repository label | Repository CID / formula / IUPAC summary | PubChem reference | Finding |
|---|---|---|---|
| Noladin | CID 5311103; C28H26N4O3; polycyclic nitrogen-rich compound | Noladin ether CID 6483057; C23H40O3 | Does not represent the named endocannabinoid |
| Δ8-THC | CID 644019; CBD IUPAC and CBD-like SMILES; C21H30O2 | CID 644019 is cannabidiol | Wrong identity for Δ8-THC |
| 12-HETE | CID 444899; IUPAC arachidonic acid; C20H32O2 | A 12-HETE reference record is CID 13786989; C20H32O3 | Wrong identity |
| 15-HETE | CID 5280734; pteridine/phosphate IUPAC; C7H11N5O8P2 | Label is a hydroxy-eicosatetraenoic acid | Wrong identity |
| LTB4 | CID 5280934; IUPAC octadecatrienoic acid; C18H30O2 | PubChem LTB4 CID 5280492; C20H32O4 | Wrong identity |
| NADA | CID 5311436; terpene-acetate-like IUPAC; C21H26O6 | N-arachidonoyl dopamine CID 5282105; C28H41NO3 | Wrong identity |

Independent PubChem / specialist reference records:
- Noladin ether: https://pubchem.ncbi.nlm.nih.gov/compound/6483057
- Cannabidiol (CID 644019): https://pubchem.ncbi.nlm.nih.gov/compound/644019
- 12-HETE: https://pubchem.ncbi.nlm.nih.gov/compound/13786989
- Leukotriene B4 (CID 5280492): https://pubchem.ncbi.nlm.nih.gov/compound/5280492
- N-arachidonoyl dopamine (CID 5282105): https://pubchem.ncbi.nlm.nih.gov/compound/5282105
- NADA specialist ligand record: https://www.guidetopharmacology.org/GRAC/LigandDisplayForward?ligandId=4261

The repository's 12-HETE row is especially revealing: its CID and IUPAC name both point to arachidonic acid, while its display label says 12-HETE. The LTB4 row is not a leukotriene structure. These errors directly affect the chemical identity layer, not merely presentation labels.

## Clarification on scope

This is now a confirmed set of multiple identity mismatches based on spot checks, not a fully enumerated 40/40 reconciliation. The audit must not report a final error percentage until every row has been resolved against authoritative identifiers and structure hashes. The earlier recommendation remains unchanged: freeze reuse of the combined chemical network pending complete reconciliation.
