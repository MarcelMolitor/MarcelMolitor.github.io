"""Check overlap of harmonized, authorized ACTIBATE exports without fitting a model."""

import argparse
import csv
import json
import math
from pathlib import Path


LIPID_FIELDS = ("baseline_2ag", "baseline_pge2")
IL6_FIELDS = ("baseline_il6", "week24_il6")


def read_participants(path, fields):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        headers = reader.fieldnames or []
        required = {"participant_id", *fields}
        if len(set(headers)) != len(headers) or not required.issubset(headers):
            raise ValueError(f"{path.name}: expected unique columns including {', '.join(sorted(required))}")

        participants = {}
        for record in reader:
            if None in record or any(value is None for value in record.values()):
                raise ValueError(f"{path.name}: wrong column count at line {reader.line_num}")
            participant_id = record["participant_id"].strip()
            if not participant_id or participant_id in participants:
                raise ValueError(f"{path.name}: missing or duplicate key at line {reader.line_num}")
            participants[participant_id] = {field: record[field].strip() for field in fields}
    return participants


def usable_number(value):
    try:
        number = float(value)
    except ValueError:
        return False
    return math.isfinite(number) and number >= 0


def summarize(lipids, inflammation):
    shared = lipids.keys() & inflammation.keys()
    unusable = {field: 0 for field in (*LIPID_FIELDS, *IL6_FIELDS, "trial_arm")}
    complete = 0
    for participant_id in shared:
        record = lipids[participant_id] | inflammation[participant_id]
        invalid = [field for field in (*LIPID_FIELDS, *IL6_FIELDS) if not usable_number(record[field])]
        if not record["trial_arm"]:
            invalid.append("trial_arm")
        for field in invalid:
            unusable[field] += 1
        if not invalid:
            complete += 1
    return {
        "lipid_participants": len(lipids),
        "il6_participants": len(inflammation),
        "matched_participants": len(shared),
        "complete_matched_participants": complete,
        "missing_or_unusable_among_matched": unusable,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lipids", type=Path, help="CSV: participant_id, baseline_2ag, baseline_pge2")
    parser.add_argument("inflammation", type=Path,
                        help="CSV: participant_id, baseline_il6, week24_il6, trial_arm")
    args = parser.parse_args()
    try:
        lipids = read_participants(args.lipids, LIPID_FIELDS)
        inflammation = read_participants(args.inflammation, (*IL6_FIELDS, "trial_arm"))
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        parser.exit(2, f"Input validation failed: {error}\n")
    print(json.dumps(summarize(lipids, inflammation), indent=2))


if __name__ == "__main__":
    main()
