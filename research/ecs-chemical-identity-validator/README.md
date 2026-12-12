# MOLITOR ECS Chemical Identity Validator

**Version:** 0.2.0  
**Status:** implementation scaffold; audit-only, not a repaired chemical dataset.

## Purpose

Reproducibly screen the ECS-Network chemical node table against the PubChem record referenced by each *existing* CID, and check whether protein–chemical edge labels resolve to declared chemical-node labels. The tool deliberately does **not** infer that a CID is the correct identity for a label and does not validate pharmacological interactions.

## Source provenance (upstream originals; do not modify)

Repository: https://github.com/aanyashridhar/ECS-Network

| Input | Upstream Git blob SHA at audit retrieval |
|---|---|
| `data/Nodes/ecs_chemical_nodes.csv` | `2f10da436fe35db3d9f5ec2fe601e976f1715d87` |
| `data/Edges/ecs_protein_to_chemical_edges.csv` | `1d9e2bd4b1ad1df9cf2235e52251342427683d1f` |

These are Git blob SHAs, not SHA-256 file hashes. The script calculates SHA-256 for the exact local inputs at runtime and records them in its report.

## Files

- `validate_chemical_identities.py` — Python 3 standard-library CLI.
- `identity_review_manifest.csv` — 40 source labels, intentionally unresolved until manual curation.
- `test_validator.py` — network-free unit tests for deterministic duplicate detection.

## Run on Windows

Download the two original CSVs from the upstream repository without editing them. Keep them in a dedicated input directory, e.g. `data\upstream\`. Then run:

```powershell
py validate_chemical_identities.py --nodes data\upstream\ecs_chemical_nodes.csv --edges data\upstream\ecs_protein_to_chemical_edges.csv --manifest identity_review_manifest.csv --outdir audit-output
```

The first run queries PubChem for each existing CID. Subsequent runs reuse JSON responses in `audit-output\cache\`. PubChem requests are deliberately throttled (default 0.35 seconds between uncached lookups); do not increase request frequency. The script uses no third-party Python packages.

## Outputs

- `audit-output/audit_report.json` — input SHA-256, full retrieved PubChem properties, flags, counts and limitations.
- `audit-output/chemical_identity_flags.csv` — compact per-label review queue.
- `audit-output/protein_chemical_edge_label_audit.csv` — node-label membership check only.
- `audit-output/cache/` — cached PubChem responses.

## Interpretation rules

- `FORMULA_MISMATCH`: strong structural inconsistency requiring investigation.
- `CID_DIFFERS_FROM_HUMAN_REVIEWED_EXPECTATION`: the current CID differs from a manually curated expectation; review the evidence and manifest history.
- `SMILES_STRING_DIFFERS_REVIEW_REQUIRED`: serialization/canonicalization may differ; compare standardized structures/InChIKey before deciding.
- `IUPAC_NAME_DIFFERS_REVIEW_REQUIRED`: naming differences require manual review; this alone does not establish a different molecule.
- Duplicate chemical labels, CIDs, manifest labels and edge pairs are counted as structural warnings. Duplicate or blank protein labels are surfaced in the edge-label audit.
- `NO_AUTOMATED_DISCREPANCY_DETECTED_NOT_IDENTITY_VALIDATION`: not a pass. It only means the limited automated comparisons did not flag a difference.

The manifest intentionally leaves expected entities and CIDs blank and sets every status to `unresolved`. Never fill these from a single guessed synonym. Resolve ambiguous lipids and cannabinoid forms with authoritative identifiers (PubChem plus specialist sources such as ChEBI, LIPID MAPS, HMDB or ChEMBL as applicable), record citations/accessions and reviewer/date, then change status explicitly.

## Protein–chemical edge limitation

The upstream edge CSV contains only chemical and protein labels. This tool can check spelling/membership against the node table, but **cannot validate any of the 126 biological associations**. A separate evidence table is required for every edge, including ChEMBL assay/record ID, target accession and species, assay type, activity type/value/units, relation operator, source publication and evidence date. Do not treat node identity repair as edge validation.

## Scientific safeguards

- Read-only: never edits the upstream CSVs or silently replaces identifiers.
- No automatic label-to-CID identity inference.
- No interaction/affinity/agonism/antagonism claims.
- No centrality recalculation.
- A clean automated comparison is not proof of identity.
- Preserve the original source snapshot and its hashes alongside all future curated versions.

## API reference

PubChem PUG REST property retrieval: https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest  
The script requests molecular formula, IUPAC name, InChIKey, SMILES and exact mass for each existing CID. PubChem's API documentation describes these properties and its shared-service rate limits. See the MOLITOR audit report for the independent source-data findings.


## Continuous integration

GitHub Actions workflow: [`.github/workflows/ecs-chemical-identity-validator.yml`](../../.github/workflows/ecs-chemical-identity-validator.yml). It runs on pushes and pull requests that touch this validator directory or its workflow, and can also be started manually. It compiles the Python files and runs the network-free unit tests on Python 3.13. It does not call PubChem or inspect scientific input CSVs. Check the [workflow run history](https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/workflows/ecs-chemical-identity-validator.yml) for the actual pass/fail result.


## ChEMBL activity/assay/document retrieval pilot

- `fetch_chembl_evidence.py` — read-only, standard-library downloader for the bounded AEA/2-AG and species-specific CNR1/CNR2 target crosswalk. It retrieves activity rows, then the referenced assay and document records, follows pagination, caches raw JSON by request URL, and exports separate CSV files plus a retrieval manifest.
- `test_fetch_chembl_evidence.py` — network-free tests for query construction and preservation of essential assay context.

Run from this directory on Windows:

```powershell
py fetch_chembl_evidence.py --outdir chembl-pilot-output
py -m unittest -v test_fetch_chembl_evidence.py
```

The default target list includes human, rat and mouse target IDs where identified. The downloader is deliberately a retrieval tool, not an evidence classifier. Review every activity with its assay and document record; keep species and assay classes separate. It does not change `interaction_evidence_register.csv` automatically. ChEMBL API documentation: https://chembl.gitbook.io/chembl-interface-documentation/web-services/chembl-data-web-services


## Assay-context review queue

After the downloader finishes, join the retrieved files into a review queue without pooling measurements:

```powershell
py summarize_chembl_evidence.py --indir chembl-pilot-output --outdir chembl-pilot-review
py -m unittest -v
```

This produces `chembl_review_queue.csv` with activity, assay and document context side by side, plus `chembl_review_summary.json` grouped by molecule, target, organism, assay class, measurement type and units. The summary intentionally keeps measurement classes and units separate and explicitly warns that database activity rows are not biological replicates. The utility does not adjudicate source-network edges or automatically update the evidence register.
