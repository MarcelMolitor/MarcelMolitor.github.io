"""Compute GPR55 differential proximity from an archived CSV distance matrix.
Usage: python gpr55_proximity.py input.csv --pdb 9TC8
For multi-structure CSVs, omit --pdb if a pdb column is present.
No raw-coordinate calculation or ligand-class inference.
"""
import argparse
import csv
import math
from collections import defaultdict

def calculate(rows, pdb=None):
    groups = defaultdict(dict)
    for row in rows:
        pos = int(row.get("uniprot_position") or row["canonical_position"])
        if pos not in (98, 253):
            continue
        structure = (row.get("pdb") or pdb or "").strip().upper()
        if not structure:
            raise ValueError("Missing PDB identifier")
        ligand = row.get("ligand", "")
        residue = row["residue"].strip().upper()
        if residue != {98: "GLU", 253: "ARG"}[pos]:
            raise ValueError(f"{structure}: unexpected residue at {pos}: {residue}")
        distance = float(row.get("min_distance_A") or row["distance_A"])
        if not math.isfinite(distance) or distance < 0:
            raise ValueError("Invalid distance")
        key = (structure, ligand)
        if pos in groups[key]:
            raise ValueError(f"Duplicate position {pos} for {key}")
        groups[key][pos] = distance
    if not groups:
        raise ValueError("No target positions found")
    for (structure, ligand), values in sorted(groups.items()):
        if set(values) != {98, 253}:
            raise ValueError(f"Missing target position for {structure}")
        yield structure, ligand, values[98], values[253], values[253]-values[98]

def self_test():
    rows = [{"pdb":"TEST","canonical_position":"98","residue":"GLU","min_distance_A":"3"},
            {"pdb":"TEST","canonical_position":"253","residue":"ARG","min_distance_A":"7"}]
    assert list(calculate(rows))[0][-1] == 4
    alternative = [{**{k: v for k, v in r.items() if k != "min_distance_A"}, "distance_A": r["min_distance_A"]} for r in rows]
    assert list(calculate(alternative))[0][-1] == 4
    for bad in (rows[:1], rows + rows[:1], [dict(rows[0], min_distance_A="nan"), rows[1]]):
        try:
            list(calculate(bad))
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid input accepted")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", nargs="?")
    p.add_argument("--pdb")
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    if args.self_test:
        self_test()
        print("Synthetic self-tests passed")
    else:
        if not args.input:
            p.error("input required")
        import sys
        with open(args.input, newline="", encoding="utf-8-sig") as f:
            results = list(calculate(csv.DictReader(f), args.pdb))
        w = csv.writer(sys.stdout)
        w.writerow(["pdb","ligand","glu98_A","arg253_A","D_A"])
        w.writerows(results)
