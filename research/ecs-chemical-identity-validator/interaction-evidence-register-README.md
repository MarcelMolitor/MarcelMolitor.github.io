# MOLITOR ECS Interaction Evidence Register

**Status:** blank evidence-review register; no biological edge has been validated.  
**Source snapshot:** `aanyashridhar/ECS-Network`, `data/Edges/ecs_protein_to_chemical_edges.csv`, Git blob `1d9e2bd4b1ad1df9cf2235e52251342427683d1f`.

## Purpose

This register turns each of the source network's protein–chemical label pairs into a separately traceable review record. It is an evidence ledger, not a claim that the source associations are true. The source edge table contains only two columns (`Chemical`, `Protein`); it does not itself provide an assay, activity value, species, target accession or publication for an individual edge.

## Files

- `interaction_evidence_register.csv`: one pre-created row per upstream edge, stable IDs `ECSNET-001` onward.
- `schema.json`: field descriptions, allowed status vocabularies and evidence requirements.

## Required review order

1. **Chemical identity:** resolve the label against the separate chemical identity manifest. Do not query ChEMBL using a label that is still ambiguous.
2. **Target identity:** resolve the protein symbol to a species-specific accession (preferably UniProt) and confirm the ChEMBL target's components and organism. A family/complex target is not automatically equivalent to a single protein.
3. **Primary evidence:** retrieve ChEMBL activity and assay records where available. Record activity ID, assay ID, document ID, target, molecule, assay type, endpoint, relation, value, units and pChEMBL where supplied. The ChEMBL API exposes Activity, Assay, Target, Molecule and Document resources; the activity record must be interpreted together with its assay and source document. See [ChEMBL Web Services documentation](https://chembl.gitbook.io/chembl-interface-documentation/web-services/chembl-data-web-services).
4. **Context:** record species, cell line/system, construct, concentration, exposure, agonist/antagonist/other endpoint and experimental conditions as reported. Do not infer missing values.
5. **Publication:** record DOI/PMID and the exact figure/table/page or supplementary record supporting the claim.
6. **Independent review:** reviewer and date, plus concise rationale and unresolved caveats.

## Status vocabulary

- `unassessed`: no review performed.
- `candidate_source_found`: a potentially relevant source found; not yet verified.
- `identity_verified`: chemical or target identity independently reconciled.
- `primary_assay_verified`: primary assay record and target/molecule linkage checked.
- `context_limited`: evidence exists but model/species/construct/assay context limits interpretation.
- `contradicted`: inspected evidence conflicts with the proposed edge; document why.
- `not_found`: bounded search performed, no suitable evidence located (include search date and scope).
- `ambiguous`: multiple plausible records or unresolved mapping.
- `not_applicable`: only with explicit justification.

An edge is **not validated** merely because a ChEMBL record or target name exists. Direct binding, functional activity, agonism, antagonism, enzyme substrate status, expression association and pathway membership are distinct evidence classes and must not be conflated.

## Analysis policy

- Keep all 126 source edges, even when evidence is absent or contradictory; never silently drop them.
- One edge may require multiple evidence rows in a future normalized database. If more than one assay/document supports a pair, preserve every record rather than averaging values across different assay systems.
- Do not combine Ki, Kd, IC50, EC50, percent effect or qualitative activity into a single potency measure without an explicit justified protocol.
- Do not interpret absence from ChEMBL as evidence of biological absence.
- Keep source-reported evidence separate from MOLITOR interpretation.
- This register is not a repaired copy of the upstream network and must not be used to recompute centrality until identities and evidence have been reviewed.

## Snapshot integrity

The upstream Git blob SHA is recorded in every row. At analysis time, also retain the downloaded original CSV and its SHA-256 in the audit output. Never edit the upstream authors' repository.


## First bounded literature pilot

Four edge records have initial primary-paper evidence entries: AEA–CNR1 (ECSNET-001), AEA–CNR2 (ECSNET-002), 2-AG–CNR2 (ECSNET-007), and 2-AG–CNR1 (ECSNET-008). The evidence is functional and context-specific, not a common direct-binding dataset. See [the pilot report](aea-2ag-cnr1-cnr2-evidence-pilot-2026-12-12.md). These rows remain subject to human figure/table extraction and ChEMBL activity/assay/document reconciliation; numeric potency fields were deliberately left blank.
