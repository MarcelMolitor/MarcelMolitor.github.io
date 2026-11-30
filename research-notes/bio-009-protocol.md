# BIO-009 — Active versus inactive receptor structure comparison

Status: proposed analysis; no experimental RMSD result. / Geplante Analyse; kein experimenteller RMSD-Wert.

Candidate pair from BIO-008: GPR55 PDB 9GE3 and 9TC8. Independently confirm entry identity, ligand, activation state, receptor chain and construct before inclusion.

## Protocol / Vorgehen
1. Download versioned mmCIF coordinates and validation reports from RCSB. Record date, resolution, accession, author chain ID and SHA-256.
2. Map both receptor chains to human UniProt Q9Y2T6 using SIFTS or independently checked sequence mapping. Exclude engineered partners, missing coordinates and ambiguous alternate conformations. Document exclusions.
3. Predefine shared transmembrane reference positions, with GPCRdb generic annotations where available. Do not equate PDB residue numbers across constructs without checking.
4. Fit shared C-alpha positions using Kabsch; report number of matched residues, coverage of each receptor construct, RMSD and per-position distances.
5. For a separate activation-state analysis, fit a prespecified stable core and measure TM6/TM7 displacement on withheld positions. This is a future extension, not implemented in the present fitting script.
6. Repeat with alternative justified residue sets and report sensitivity. No functional or causal inference solely from RMSD.

## Mapping input
CSV header (no invented residue correspondences):

```csv
a_resseq,a_icode,b_resseq,b_icode
```

Populate using curated author residue IDs and insertion codes. Blank insertion codes are allowed. Keep evidence for each correspondence in a separate mapping audit. The blank template intentionally cannot generate a result.

## Execution

```bash
python -m pip install numpy==2.2.6 biopython==1.85
python research-notes/structure_alignment_bio009.py --self-test
python research-notes/structure_alignment_bio009.py --a A.cif --b B.cif --chain-a VERIFIED_A --chain-b VERIFIED_B --mapping curated.csv
```

Replace placeholders with verified inputs. Report all deviations from this plan. A synthetic rigid transform test checks numerical behavior only, not biological validity.
