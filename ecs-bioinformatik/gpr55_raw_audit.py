"""Recalculate the archived 9TC8/9GE3 ligand contact comparison."""
import argparse
import csv
import hashlib
import json
import math
from collections import defaultdict
from pathlib import Path
import shlex


# (author chain, ligand component, ligand residue, label-sequence to UniProt ranges)
STRUCTURES = (
    ("9TC8", "A", "A1JU4", "1202", ((282, 493, 1), (600, 690, 216))),
    ("9GE3", "R", "A1IKT", "401", ((282, 600, 1),)),
)
ACTIVE_COMPARISON = ("9GE2", "R", "A1IKH", "401", ((282, 600, 1),))


def atom_sites(path):
    # These deposited atom-site loops use one row per line.
    columns = []
    with path.open(encoding="utf-8") as file:
        for line in file:
            if line.startswith("_atom_site."):
                columns.append(line.split()[0].removeprefix("_atom_site."))
            elif columns and line.startswith(("ATOM ", "HETATM ")):
                fields = shlex.split(line)
                if len(fields) != len(columns):
                    raise ValueError(f"{path}: unexpected atom-site row")
                yield dict(zip(columns, fields))
            elif columns and line.startswith("#"):
                break


def extract(path, chain, compound, ligand_number, ranges):
    mapping = {
        label: start + label - first
        for first, last, start in ranges
        for label in range(first, last + 1)
    }
    receptor = defaultdict(list)
    ligand = []
    for atom in atom_sites(path):
        if (atom["auth_asym_id"] != chain or atom["pdbx_PDB_model_num"] != "1"
                or atom["type_symbol"] in {"H", "D"} or float(atom["occupancy"]) <= 0):
            continue
        coords = tuple(float(atom["Cartn_" + axis]) for axis in "xyz")
        if atom["group_PDB"] == "ATOM":
            position = mapping.get(int(atom["label_seq_id"]))
            if position is not None:
                receptor[(position, atom["label_comp_id"])].append(coords)
        elif (atom["label_comp_id"] == compound and atom["auth_seq_id"] == ligand_number):
            ligand.append(coords)
    if not receptor or not ligand:
        raise ValueError(f"{path}: missing receptor or ligand")
    return receptor, ligand


def threshold_counts(left_id, right_id, left, right, shared):
    rows = []
    for cutoff in (3, 3.5, 4, 4.5, 5):
        a = {key for key in shared if left[key] <= cutoff}
        b = {key for key in shared if right[key] <= cutoff}
        rows.append({"angstrom": cutoff, left_id: len(a), right_id: len(b),
                     "shared": len(a & b), "union": len(a | b)})
    return rows


def audit(paths, published, active_path=None):
    inputs = []
    matrices = []
    selections = STRUCTURES
    if active_path is not None:
        paths = (*paths, active_path)
        selections = (*selections, ACTIVE_COMPARISON)
    for path, (pdb, *selection) in zip(paths, selections):
        receptor, ligand = extract(path, *selection)
        inputs.append({"pdb": pdb, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                       "modeled_receptor_positions": len(receptor), "ligand_heavy_atoms": len(ligand)})
        matrices.append({key: min(math.dist(a, b) for a in atoms for b in ligand)
                         for key, atoms in receptor.items()})
    left, right = matrices[:2]
    shared = left.keys() & right.keys()
    thresholds = threshold_counts("9TC8", "9GE3", left, right, shared)
    recalculated = {key for key in shared if min(left[key], right[key]) <= 4}
    with published.open(encoding="utf-8", newline="") as file:
        archived = {(int(row["uniprot_position"]), row["residue"]):
                    (float(row["min_distance_A_9TC8"]), float(row["min_distance_A_9GE3"]))
                    for row in csv.DictReader(file)}
    difference = max((max(abs(left[key] - archived[key][0]), abs(right[key] - archived[key][1]))
                      for key in recalculated & archived.keys()), default=None)
    result = {"inputs": inputs, "common_identical_positions": len(shared), "thresholds": thresholds,
              "archived_contact_union_matches": recalculated == archived.keys(),
              "max_archived_distance_difference_A": difference}
    if active_path is not None:
        active = matrices[2]
        active_pair = active.keys() & right.keys()
        all_three = shared & active_pair
        result["active_pair"] = {
            "common_identical_positions": len(active_pair),
            "thresholds": threshold_counts("9GE2", "9GE3", active, right, active_pair),
        }
        result["common_three_structure_positions"] = {
            "count": len(all_three),
            "9GE2_vs_9GE3": threshold_counts("9GE2", "9GE3", active, right, all_three),
            "9TC8_vs_9GE3": threshold_counts("9TC8", "9GE3", left, right, all_three),
        }
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdb_9tc8", type=Path)
    parser.add_argument("pdb_9ge3", type=Path)
    parser.add_argument("archived_csv", type=Path)
    parser.add_argument("--pdb-9ge2", type=Path, help="Optional same-state comparison with ML184")
    args = parser.parse_args()
    print(json.dumps(audit((args.pdb_9tc8, args.pdb_9ge3), args.archived_csv, args.pdb_9ge2), indent=2))
