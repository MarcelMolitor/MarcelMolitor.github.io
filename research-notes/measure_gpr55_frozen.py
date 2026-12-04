#!/usr/bin/env python3
"""Measure frozen GPR55 descriptors on explicitly reviewed mmCIF chains."""
import argparse
import hashlib
import json
import math
from pathlib import Path
from Bio.PDB.MMCIF2Dict import MMCIF2Dict

POSITIONS = {119: "ARG", 239: "PHE", 274: "MET", 288: "TYR"}
THRESHOLDS = (9.65, 14.00, 11.84)

def measure(path, chain):
    d = MMCIF2Dict(str(path))
    prefix = "_struct_ref_seq."
    keys = ["pdbx_db_accession", "pdbx_strand_id", "seq_align_beg",
            "seq_align_end", "db_align_beg", "db_align_end"]
    mapping = {}
    for acc, chains, b, e, u, v in zip(*(d[prefix+k] for k in keys), strict=True):
        if acc != "Q9Y2T6" or chain not in chains.split(","):
            continue
        b, e, u, v = map(int, (b, e, u, v))
        if e-b != v-u:
            raise ValueError("Nonlinear alignment requires manual mapping")
        for seq, pos in zip(range(b,e+1), range(u,v+1)):
            if seq in mapping and mapping[seq] != pos:
                raise ValueError("Conflicting mapping")
            mapping[seq] = pos
    coords = {}
    asym = set()
    keys = ["auth_asym_id", "label_asym_id", "label_seq_id", "label_comp_id",
            "label_atom_id", "pdbx_PDB_model_num", "occupancy", "label_alt_id",
            "Cartn_x", "Cartn_y", "Cartn_z"]
    for ch, label, seq, res, atom, model, occ, alt, x,y,z in zip(
            *(d["_atom_site."+k] for k in keys), strict=True):
        if ch != chain or atom != "CA" or model != "1" or not seq.isdigit():
            continue
        pos = mapping.get(int(seq))
        if pos not in POSITIONS:
            continue
        if res != POSITIONS[pos] or alt not in (".","?") or pos in coords:
            raise ValueError(f"Ambiguous or unexpected residue {pos}")
        xyz = tuple(map(float,(x,y,z)))
        occupancy = float(occ)
        if not math.isfinite(occupancy) or occupancy <= 0 or not all(map(math.isfinite,xyz)):
            raise ValueError(f"Invalid coordinate at {pos}")
        coords[pos] = xyz
        asym.add(label)
    if set(coords) != set(POSITIONS) or len(asym) != 1:
        raise ValueError("Missing positions or ambiguous chain")
    m = math.dist(coords[274], coords[239])
    r = math.dist(coords[119], coords[288])
    values = (m,r,(m+r)/2)
    return {"file": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "auth_chain": chain, "label_chain": next(iter(asym)),
            "uniprot": "Q9Y2T6", "distances_A": dict(zip(
                ("M274_F239","R119_Y288","mean"),values)),
            "thresholds_A": THRESHOLDS,
            "predictions": ["inactive_reference" if x>t else "comparison"
                            for x,t in zip(values,THRESHOLDS)],
            "warning": "Mapping must be reviewed against the source sequence. Predictions are geometric, not biological state labels."}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cif", type=Path)
    parser.add_argument("--chain", required=True, help="Manually reviewed author chain")
    args = parser.parse_args()
    print(json.dumps(measure(args.cif,args.chain),indent=2))
