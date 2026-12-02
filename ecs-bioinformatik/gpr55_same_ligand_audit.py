"""Compare BI-6229 ligand contacts in 9TC7 and 9TC9."""
import argparse
import hashlib
import json
from math import dist
from pathlib import Path

from gpr55_raw_audit import extract, threshold_counts


def compare(inactive_path, active_path):
    selections = (
        (inactive_path, "A", "1202", ((282, 493, 1), (600, 690, 216))),
        (active_path, "R", "401", ((282, 600, 1),)),
    )
    distances = []
    for path, chain, ligand_position, ranges in selections:
        receptor, ligand = extract(path, chain, "A1JU1", ligand_position, ranges)
        distances.append({key: min(dist(a, b) for a in atoms for b in ligand)
                          for key, atoms in receptor.items()})
    inactive, active = distances
    shared = inactive.keys() & active.keys()
    return {
        "input_sha256": {pdb: hashlib.sha256(path.read_bytes()).hexdigest()
                         for pdb, path in (("9TC7", inactive_path), ("9TC9", active_path))},
        "common_identical_positions": len(shared),
        "position_171_included": any(position == 171 for position, _ in shared),
        "thresholds": threshold_counts("9TC7", "9TC9", inactive, active, shared),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdb_9tc7", type=Path)
    parser.add_argument("pdb_9tc9", type=Path)
    args = parser.parse_args()
    print(json.dumps(compare(args.pdb_9tc7, args.pdb_9tc9), indent=2))
