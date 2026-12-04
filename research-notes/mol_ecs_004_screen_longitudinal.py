"""Screen harmonized long-format data for temporal MOL-ECS-004 eligibility.

Aggregate counts only. No modeling, unit conversion or biological validation.
Only authorized, pseudonymous biological-unit identifiers should be used.
"""
import argparse
import csv
import json
import math
from collections import Counter
from pathlib import Path

FIELDS = {"unit_id", "time_hours", "analyte", "value", "unit", "status"}
ANALYTES = {"2-AG", "PGE2", "IL-6"}
STATUSES = {"quantified", "below_lloq", "missing"}


def finite_number(value):
    try:
        number = float(value)
    except (TypeError, ValueError):
        raise ValueError("Expected a finite numeric value.") from None
    if not math.isfinite(number):
        raise ValueError("Expected a finite numeric value.")
    return number


def screen(path, early, late, units):
    if not math.isfinite(early) or not math.isfinite(late) or late <= early:
        raise ValueError("The outcome time must be strictly later than the predictor time.")
    if set(units) != ANALYTES or any(not v.strip() for v in units.values()):
        raise ValueError("Explicit harmonized units are required for all three analytes.")
    slots = {"2-AG": early, "PGE2": early, "IL-6": late}
    people, selected = set(), {}
    unavailable = Counter()
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        headers = reader.fieldnames or []
        if len(headers) != len(set(headers)) or not FIELDS.issubset(headers):
            raise ValueError("CSV requires unique columns: " + ", ".join(sorted(FIELDS)))
        for row in reader:
            if None in row or any(v is None for v in row.values()):
                raise ValueError(f"Wrong column count at line {reader.line_num}.")
            key, analyte = row["unit_id"].strip(), row["analyte"].strip()
            if not key:
                raise ValueError(f"Missing biological-unit key at line {reader.line_num}.")
            people.add(key)
            if analyte not in ANALYTES:
                continue
            time = finite_number(row["time_hours"])
            if time != slots[analyte]:
                continue
            pair = (key, analyte)
            if pair in selected:
                raise ValueError(f"Duplicate selected measurement at line {reader.line_num}; reconcile replicates upstream.")
            status = row["status"].strip()
            if status not in STATUSES:
                raise ValueError(f"Unknown measurement status at line {reader.line_num}.")
            if row["unit"].strip() != units[analyte]:
                raise ValueError(f"Unit mismatch for {analyte} at line {reader.line_num}; harmonize upstream.")
            if status == "quantified":
                value = finite_number(row["value"])
                if value < 0:
                    raise ValueError(f"Negative concentration at line {reader.line_num}.")
                selected[pair] = True
            else:
                selected[pair] = False
                unavailable[f"{analyte}:{status}"] += 1
    complete = 0
    for key in people:
        for analyte in ANALYTES:
            if (key, analyte) not in selected:
                unavailable[f"{analyte}:absent"] += 1
        if all(selected.get((key, a), False) for a in ANALYTES):
            complete += 1
    return {
        "biological_units": len(people),
        "complete_temporal_units": complete,
        "predictor_time_hours": early,
        "outcome_time_hours": late,
        "expected_units": units,
        "unavailable_selected_measurements": dict(sorted(unavailable.items())),
        "scope": "Technical temporal screening only; no statistical or scientific eligibility conclusion."
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--early-hours", type=float, required=True)
    parser.add_argument("--late-hours", type=float, required=True)
    for name in ("2ag", "pge2", "il6"):
        parser.add_argument("--unit-" + name, required=True)
    args = parser.parse_args()
    units = {"2-AG": args.unit_2ag, "PGE2": args.unit_pge2, "IL-6": args.unit_il6}
    try:
        result = screen(args.csv_file, args.early_hours, args.late_hours, units)
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        parser.exit(2, f"Screening failed: {exc}\n")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
