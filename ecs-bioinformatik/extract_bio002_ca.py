"""Extract observed carbon-alpha atoms from candidate mmCIF polymer chains.

Requires Biopython. Candidate-chain membership is not verified residue mapping.
All alternate conformations and model identifiers are retained.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
from Bio.PDB.MMCIF2Dict import MMCIF2Dict

def extract(path, chains):
    data = MMCIF2Dict(str(path))
    fields = ("label_atom_id", "type_symbol", "label_asym_id", "label_seq_id",
              "label_comp_id", "label_alt_id", "auth_asym_id", "auth_seq_id",
              "pdbx_PDB_ins_code", "pdbx_PDB_model_num", "Cartn_x", "Cartn_y",
              "Cartn_z", "occupancy")
    cols = {key: data["_atom_site." + key] for key in fields}
    if len({len(v) for v in cols.values()}) != 1:
        raise ValueError("Inconsistent atom-site columns")
    rows = []
    seen = set()
    for values in zip(*(cols[k] for k in fields)):
        a = dict(zip(fields, values))
        if a["label_asym_id"] not in chains or a["label_atom_id"] != "CA" or a["type_symbol"].upper() != "C":
            continue
        if a["label_seq_id"] in (".", "?"):
            continue
        pos = int(a["label_seq_id"])
        xyz = [float(a[k]) for k in ("Cartn_x", "Cartn_y", "Cartn_z")]
        occ = float(a["occupancy"])
        if pos < 1 or not all(math.isfinite(x) for x in xyz) or not 0 <= occ <= 1:
            raise ValueError("Invalid atom record")
        key = (a["pdbx_PDB_model_num"], a["label_asym_id"], pos, a["label_alt_id"])
        if key in seen:
            raise ValueError("Duplicate atom identity")
        seen.add(key)
        rows.append({"model":key[0],"label_asym_id":key[1],"label_seq_id":pos,
                     "alternate_id":key[3],"author_chain":a["auth_asym_id"],
                     "author_residue":a["auth_seq_id"],"insertion_code":a["pdbx_PDB_ins_code"],
                     "residue":a["label_comp_id"],"xyz_angstrom":xyz,"occupancy":occ})
    if not rows:
        raise ValueError("No matching observed C-alpha atoms")
    return rows

def analyze(root, candidates):
    report = {}
    for pdb, entry in candidates["entries"].items():
        chains = {c for e in entry["candidate_entities"] for c in e["label_asym_ids"]}
        path = root / (pdb + ".cif")
        rows = extract(path, chains)
        report[pdb] = {"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
                       "candidate_chains":sorted(chains),"observed_ca_rows":len(rows),"atoms":rows}
    return {"protocol":"BIO-002-CA-v1","entries":report,
            "limitations":"Observed candidate-chain atoms only; may include fusion residues. No missing atoms reconstructed, alternate conformers collapsed, UniProt residue correspondence inferred, or RMSD computed."}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("cache", type=Path)
    p.add_argument("candidate_report", type=Path)
    args = p.parse_args()
    print(json.dumps(analyze(args.cache,json.loads(args.candidate_report.read_text(encoding="utf-8"))),indent=2))
