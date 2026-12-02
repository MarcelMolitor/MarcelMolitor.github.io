"""Compare BI-6229 ligand contacts in 9TC7 and 9TC9."""
import argparse
import hashlib
import json
from math import dist
from pathlib import Path

from gpr55_raw_audit import ACTIVE_COMPARISON, STRUCTURES, extract, threshold_counts


def distances_for(path, chain, compound, ligand_position, ranges):
    receptor, ligand = extract(path, chain, compound, ligand_position, ranges)
    return {key: min(dist(a, b) for a in atoms for b in ligand)
            for key, atoms in receptor.items()}


def contacts_excluded_by_one_structure(matrices, common, cutoff):
    extra = {pdb: [] for pdb in matrices}
    for key in sorted(common):
        outside = [pdb for pdb, matrix in matrices.items() if matrix[key] > cutoff]
        if len(outside) == 1:
            pdb = outside[0]
            extra[pdb].append({"position": key[0], "residue": key[1],
                               "omitted_structure_distance_A": matrices[pdb][key]})
    return extra


def shared_contacts(matrices, common):
    return {
        str(cutoff): [{"position": key[0], "residue": key[1],
                       "distances_A": {pdb: matrix[key] for pdb, matrix in matrices.items()},
                       "largest_minimum_distance_A": max(matrix[key] for matrix in matrices.values())}
                      for key in sorted(common)
                      if all(matrix[key] <= cutoff for matrix in matrices.values())]
        for cutoff in (3, 3.5, 3.9, 4, 4.1, 4.5, 5)
    }


def compare(inactive_path, active_path, reference_paths=None, external_path=None):
    if external_path is not None and reference_paths is None:
        raise ValueError("The external check requires all three reference structures.")
    inactive = distances_for(inactive_path, "A", "A1JU1", "1202", ((282, 493, 1), (600, 690, 216)))
    active = distances_for(active_path, "R", "A1JU1", "401", ((282, 600, 1),))
    shared = inactive.keys() & active.keys()
    paths = {"9TC7": inactive_path, "9TC9": active_path}
    result = {
        "common_identical_positions": len(shared),
        "position_171_included": any(position == 171 for position, _ in shared),
        "thresholds": threshold_counts("9TC7", "9TC9", inactive, active, shared),
    }
    if reference_paths is not None:
        matrices = {"9TC7": inactive, "9TC9": active}
        for path, (pdb, *selection) in zip(reference_paths, (*STRUCTURES, ACTIVE_COMPARISON)):
            paths[pdb] = path
            matrices[pdb] = distances_for(path, *selection)
        common = set.intersection(*(set(matrix) for matrix in matrices.values()))
        pairs = (("9TC8", "9GE3"), ("9GE2", "9GE3"), ("9TC7", "9TC9"))
        result["five_structure_comparison"] = {
            "common_identical_positions": len(common),
            "shared_contacts_by_threshold": shared_contacts(matrices, common),
            "additional_contacts_if_one_omitted_at_4A": contacts_excluded_by_one_structure(
                matrices, common, 4
            ),
            "pairs": {f"{left}_vs_{right}": threshold_counts(
                left, right, matrices[left], matrices[right], common
            ) for left, right in pairs},
        }
    if external_path is not None:
        paths["8ZX4"] = external_path
        external = distances_for(external_path, "R", "A1D9E", "301", ((1, 297, 1),))
        six_structure_positions = common & external.keys()
        lpi_reference = matrices["9GE3"]
        lpi_positions = lpi_reference.keys() & external.keys()
        result["external_8ZX4_check"] = {
            "common_identical_positions": len(six_structure_positions),
            "lpi_pair": {
                "common_identical_positions": len(lpi_positions),
                "thresholds": threshold_counts("9GE3", "8ZX4", lpi_reference, external, lpi_positions),
                "different_contact_class_at_4A": [
                    {"position": key[0], "residue": key[1],
                     "distances_A": {"9GE3": lpi_reference[key], "8ZX4": external[key]}}
                    for key in sorted(lpi_positions)
                    if (lpi_reference[key] <= 4) != (external[key] <= 4)
                ],
            },
            "shared_contacts_by_threshold": shared_contacts(
                {**matrices, "8ZX4": external}, six_structure_positions
            ),
        }
    result["input_sha256"] = {pdb: hashlib.sha256(path.read_bytes()).hexdigest()
                              for pdb, path in paths.items()}
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdb_9tc7", type=Path)
    parser.add_argument("pdb_9tc9", type=Path)
    parser.add_argument("--reference-structures", type=Path, nargs=3,
                        metavar=("9TC8", "9GE3", "9GE2"))
    parser.add_argument("--pdb-8zx4", type=Path, help="External LPI comparator; requires reference structures")
    args = parser.parse_args()
    if args.pdb_8zx4 and not args.reference_structures:
        parser.error("--pdb-8zx4 requires --reference-structures")
    print(json.dumps(compare(args.pdb_9tc7, args.pdb_9tc9, args.reference_structures, args.pdb_8zx4), indent=2))
