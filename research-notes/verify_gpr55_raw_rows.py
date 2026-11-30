"""Compare newly generated coordinate distances against the archived matrices."""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TOL = 1e-6
SOURCES = (("9tc8-contact-matrix.csv", "9TC8"), ("bi6229_contacts.csv", None), ("gpr55_distances.csv", None))
COUNTS = {"9TC7":267,"9TC8":267,"9TC9":284,"9GE2":291,"9GE3":289,"8ZX4":288}

def load(path, fallback=None):
    records = {}
    with path.open(newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            key = (row.get("pdb") or fallback, int(row.get("uniprot_position") or row["canonical_position"]))
            distance = float(row.get("min_distance_A") or row["distance_A"])
            if key in records or not math.isfinite(distance) or distance < 0:
                raise ValueError(f"{path}: duplicate or invalid record {key}")
            records[key] = (row["residue"], row["receptor_atom"], row["ligand_atom"], distance)
    return records

def compare(actual, expected):
    if actual.keys() != expected.keys():
        raise ValueError(f"Missing keys: {sorted(expected.keys()-actual.keys())}; extra keys: {sorted(actual.keys()-expected.keys())}")
    summary = {}
    failures = []
    for key in sorted(expected):
        a, e = actual[key], expected[key]
        error = abs(a[3]-e[3])
        count, maximum = summary.get(key[0], (0, 0.0))
        summary[key[0]] = (count+1, max(maximum,error))
        if a[:3] != e[:3] or error > TOL:
            failures.append((key,a,e,error))
    if {k:v[0] for k,v in summary.items()} != COUNTS:
        raise ValueError(f"Unexpected structure counts: {summary}")
    for pdb,(count,maximum) in sorted(summary.items()):
        print(f"{pdb}: {count} rows; max absolute error {maximum:.9g} A")
    if failures:
        raise ValueError(f"{len(failures)} mismatches; first five: {failures[:5]}")
    print("PASS: 1686 rows, residue identities and closest atom names")

def main():
    expected = {}
    for filename,pdb in SOURCES:
        records = load(ROOT/"gpr55-data"/filename,pdb)
        if expected.keys() & records.keys():
            raise ValueError("Duplicate reference keys across sources")
        expected.update(records)
    compare(load(ROOT/"gpr55_raw_distances.csv"),expected)

if __name__ == "__main__":
    main()
