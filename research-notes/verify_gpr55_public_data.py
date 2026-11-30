"""Reproduce the six archived GPR55 indices from public repository CSVs."""
import csv
import math
from pathlib import Path
from gpr55_proximity import calculate

ROOT = Path(__file__).resolve().parent
SOURCES = [
    ("9tc8-contact-matrix.csv", "9TC8", 267),
    ("bi6229_contacts.csv", None, 551),
    ("gpr55_distances.csv", None, 868),
]

def main():
    actual = {}
    for filename, pdb, count in SOURCES:
        with (ROOT / "gpr55-data" / filename).open(newline="", encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
        if len(rows) != count:
            raise ValueError(f"{filename}: unexpected row count {len(rows)}")
        for structure, ligand, glu, arg, delta in calculate(rows, pdb):
            if structure in actual:
                raise ValueError(f"Duplicate structure {structure}")
            actual[structure] = (glu, arg, delta)
    with (ROOT / "gpr55-reproduced-results.csv").open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    expected = {r["pdb"]: tuple(float(r[k]) for k in ("glu98_A", "arg253_A", "D_A")) for r in rows}
    if len(rows) != 6 or len(expected) != 6 or set(actual) != set(expected):
        raise ValueError("Unexpected structure set")
    for pdb in sorted(expected):
        for observed, reference in zip(actual[pdb], expected[pdb]):
            if not math.isclose(observed, reference, rel_tol=0, abs_tol=1e-8):
                raise ValueError(f"{pdb}: {observed} != {reference}")
        print(f"{pdb}: {actual[pdb][2]:+.6f} A")
    print("PASS: 6 structures, 18 numerical comparisons, 1686 input rows")

if __name__ == "__main__":
    main()
