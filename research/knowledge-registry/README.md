# MOLITOR ECS Knowledge Registry — starter

**Created:** 2026-12-12  
**Purpose:** minimum viable, traceable index for ECS research. This registry links to source artifacts; it does not replace project protocols, raw data, analysis files or publication records.

## Registry rules

1. Use stable identifiers: project IDs (e.g. MOL-ECS-001), gene symbols, rsIDs, UniProt accessions, PDB IDs, GEO/PRIDE accessions, DOI and PMID.
2. Every factual record must carry a source URL or repository path and a last-checked date.
3. Record evidence status explicitly: hypothesis, literature-reported, exploratory, validated, independently replicated, externally reviewed, null/negative, or unknown.
4. Distinguish a dataset being identified from data being downloaded, inspected, analyzed or independently reproduced.
5. Never infer biological sample size from file/library counts without provenance.
6. Keep third-party data licensing and access conditions attached to the source record. User-owned report licensing does not transfer to source datasets.
7. Do not store credentials, private contact details, sensitive data or unpublished confidential material in this public repository.
8. Update records only after checking the source and relevant project artifact. Keep dated changes in Git history.

## Entity record schema

| Field | Required | Meaning |
|---|---|---|
| id | Yes | Stable registry ID |
| entity_type | Yes | project, gene, variant, receptor, ligand, protein, pathway, paper, dataset, structure, method |
| label | Yes | Human-readable name |
| stable_identifier | Yes where available | HGNC symbol, rsID, DOI, PMID, accession, PDB ID, UniProt ID |
| project_id | Yes where applicable | Linked MOLITOR project |
| source_url | Yes | Original source or maintained artifact |
| evidence_status | Yes | Controlled status from rules above |
| species_tissue_assay | When relevant | Species, tissue/cell type and assay |
| license_access | When relevant | Verified terms, access restrictions or unknown |
| limitations | Yes | What the record does not establish |
| last_checked | Yes | ISO date |
| next_action | Yes | Next verifiable action or none |

## Seed records — initial, deliberately conservative

| Registry ID | Type | Label / identifier | Linked project | Status | Source | Limitation / next action |
|---|---|---|---|---|---|---|
| VAR-FAAH-rs324420 | variant | FAAH rs324420; GRCh38 chr1:46405089 C>A | FAAH rs324420 | literature-reported; cross-cohort evidence synthesis documented | [FAAH cross-cohort evidence report](../faah-rs324420/faah-rs324420-cross-cohort-lipid-evidence-2026-12-12.md) | Population-specific LD values remain pending; avoid causal claims beyond evidence. |
| STR-GPR55-9TC7 | structure | PDB 9TC7 | GPR55 structural biology | public structure identified | [RCSB 9TC7](https://www.rcsb.org/structure/9TC7) | Engineered construct; record mutations and chain mapping before quantitative comparison. |
| STR-GPR55-9TC8 | structure | PDB 9TC8 | GPR55 structural biology | public structure identified | [RCSB 9TC8](https://www.rcsb.org/structure/9TC8) | Verify construct and chain mapping before comparison. |
| STR-GPR55-9TC9 | structure | PDB 9TC9 | GPR55 structural biology | public structure identified | [RCSB 9TC9](https://www.rcsb.org/structure/9TC9) | N171Q active Gα13 complex; comparisons to inactive structures are confounded. |
| DATA-GPR55-PXD078417 | dataset | PRIDE PXD078417 | GPR55 glycoproteomics | accession identified; raw-file manifest not yet audited | [PRIDE PXD078417](https://www.ebi.ac.uk/pride/archive/projects/PXD078417) | Verify file manifest, checksums, sample mapping, replicate structure and license before reanalysis. |
| DATA-MOL-AGE-GSE208386 | dataset | GEO GSE208386 | MOL-AGE-001 | metadata audit documented; inferential bulk modeling currently NO-GO | [GEO GSE208386](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE208386) | Resolve sample-to-animal/pool provenance, matrix scale, annotation and batch structure before modeling. |
| HYP-MOL-ECS-001 | hypothesis | CB2 effects depend on cell state and intervention duration | MOL-ECS-001 | hypothesis / validation pending | [Strategic masterplan V7.0](../strategic-masterplan-v7.md) | Do not describe as confirmed mechanism; retain project-specific validation protocol. |

## Next registry actions

1. Add project-level records for every active portfolio project, linking to its current protocol and latest verified artifact.
2. Add genes, variants, ligands and pathways only when they are directly relevant to a documented analysis.
3. Add source-level metadata for accessions, including sample mapping and licensing.
4. Introduce machine-readable CSV/JSON exports only after the field definitions stabilize.
5. Add a periodic consistency review to existing strategic reporting; do not create a new scheduled automation without approval.

## Governance

This is a public working index, not a curated scientific database and not peer reviewed. Registry status labels describe the state of documentation and evidence, not truth probabilities. Corrections must preserve the audit trail. The V7.0 masterplan and project-specific protocols govern prioritization and scientific interpretation.
