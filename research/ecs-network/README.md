# MOLITOR ECS Chemical Identity Validator

A conservative, reproducible audit tool for chemical node identity and graph endpoint integrity in the public ECS-Network CSV exports.

## Scope

The validator compares source chemical records with a **curator-approved reference manifest**. It checks:
- chemical labels are unique;
- PubChem CIDs match the approved reference CID;
- molecular formulas match;
- reference InChIKey and SMILES are supplied;
- if RDKit is installed, source and reference SMILES are parsed and converted to InChIKeys for structure-level comparison;
- protein–chemical and protein–protein edge endpoints resolve to declared node labels;
- duplicate CIDs and duplicate edge rows are flagged.

It does not guess the intended molecule, replace incorrect CIDs, retrieve references automatically, validate biological relevance, or verify ChEMBL assay evidence. A passing result means only that the supplied, approved identity fields are internally consistent.

## Files

- `tools/validate_chemical_identities.py` — validator (Python standard library; optional RDKit for structure comparison).
- `data/reference_manifest_template.csv` — 40 source labels pre-populated with blank curator-reference fields and status `pending`.

## Prepare the reference manifest

For every chemical label, a curator must resolve the intended entity using authoritative source records. Populate:

| Column | Requirement |
|---|---|
| Chemical | Exact source-node label |
| Reference PubChem CID | Resolved PubChem compound identifier |
| Reference InChIKey | Structure identifier from the reference record |
| Reference MolecularFormula | Formula from the same reference record |
| Reference SMILES | Isomeric/canonical SMILES from the same reference record |
| Reference Source | Exact record URL or accession, with access date |
| Curation Status | Use `verified` only after manual identity resolution; otherwise keep `pending` or `ambiguous` |

Do not mark a row verified merely because the source CID resolves. Confirm that the resolved record represents the chemical intended by the label, considering synonyms, stereochemistry, salts/solvates, protonation and lipid nomenclature. Preserve ambiguous cases for expert review.

PubChem PUG REST supports retrieval of MolecularFormula, InChIKey, SMILES and IUPACName by CID. Follow NCBI's current service-use policy; do not exceed five requests per second. Documentation: https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest

## Run on Windows

Download the four original CSVs from the authors' public repository:
https://github.com/aanyashridhar/ECS-Network/tree/main/data

Then run from the project directory:

```powershell
py tools/validate_chemical_identities.py `
  --chemical-nodes data/ecs_chemical_nodes.csv `
  --protein-nodes data/ecs_protein_nodes.csv `
  --protein-chemical-edges data/ecs_protein_to_chemical_edges.csv `
  --protein-protein-edges data/ecs_protein_to_protein_edges.csv `
  --reference-manifest data/reference_manifest.csv `
  --outdir results/identity-audit
```

For structure-level SMILES comparison, install RDKit in the Python environment used to run the script. Without RDKit, the tool still checks CID, formula and graph endpoints, but records structure comparison as requiring review.

## Outputs

- `chemical_identity_audit.json` — summary, status and all findings.
- `chemical_identity_comparison.csv` — row-wise source/reference comparisons.
- `audit_findings.csv` — machine-readable issue list.

Exit codes: `0` PASS; `1` REVIEW; `2` BLOCKED or execution error.

## Interpretation and governance

- `BLOCKED`: at least one blocker/high-severity issue remains, such as a missing or unapproved reference, CID/formula mismatch, invalid SMILES or structure InChIKey mismatch.
- `REVIEW`: no blocker/high finding, but manual review remains (for example, duplicate edges or unavailable RDKit structure comparison).
- `PASS`: no flagged findings under the supplied manifest. This is not a biological validation certificate.

Never silently overwrite original source files. Keep the authors' raw files immutable, version the curated manifest, record source URLs/access dates and reviewer identity, and preserve the original-to-corrected mapping. All corrections must be traceable.

## Current status

The validator and blank 40-row manifest template are committed. The manifest is intentionally uncurated; the validator has not yet been run against the original CSV exports with an approved reference manifest. No corrected network or new biological mechanism is claimed.
