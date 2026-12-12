#!/usr/bin/env python3
"""Audit Buckley et al. (2023) hash-label age parsing against MOL-AGE-001 metadata."""
from __future__ import annotations
import argparse, json, re, sys
from collections import Counter
from pathlib import Path

BATCH1_AGE = {
    "Sample1-TGTGATGG": 4.7,
    "Sample2-TCAATGGC": 6.7,
    "Sample3-CTCTAGAC": 20.8,
    "Sample4-ACCAATGC": 29.0,
}

def parse_age(sample_id: str, batch: str) -> float:
    # Batch 1 uses explicit labels; batches 2-4 mirror the published R transforms.
    if batch == "Batch-1":
        if sample_id not in BATCH1_AGE:
            raise ValueError(f"Unknown Batch-1 sample label: {sample_id}")
        return BATCH1_AGE[sample_id]
    patterns = {
        "Batch-2": r"^BC[0-9]+.-",
        "Batch-3": r"BC[1-8]-",
        "Batch-4": r"BC[0-9]*-",
    }
    if batch not in patterns:
        raise ValueError(f"Unexpected orig.ident: {batch}")
    age_text = re.sub(patterns[batch], "", sample_id)
    age_text = re.sub(r"-[ATCG]*$", "", age_text)
    return float(age_text)

def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("audit_json", type=Path, help="mol-age-001-buckley-raw-audit-results-2026-12-11.json")
    args = p.parse_args()
    data = json.loads(args.audit_json.read_text(encoding="utf-8"))
    rows = data["sample_metadata"]
    assert len(rows) == 28, f"Expected 28 labels, found {len(rows)}"
    seen, counts, mismatches = set(), Counter(), []
    for row in rows:
        sid = row["sample_id"]
        batches, ages = row["orig_ident"], row["age_continuous"]
        assert len(batches) == len(ages) == 1, f"Non-scalar metadata: {sid}"
        batch, expected = batches[0], float(ages[0])
        key = (batch, sid)
        assert key not in seen, f"Duplicate label within batch: {key}"
        seen.add(key)
        counts[batch] += 1
        observed = parse_age(sid, batch)
        if observed != expected:
            mismatches.append((sid, batch, expected, observed))
    assert len(seen) == 28
    assert dict(counts) == {"Batch-1": 4, "Batch-2": 8, "Batch-3": 8, "Batch-4": 8}, dict(counts)
    assert not mismatches, mismatches
    print(json.dumps({
        "status": "PASS",
        "sample_labels": len(rows),
        "unique_batch_sample_pairs": len(seen),
        "labels_per_batch": dict(sorted(counts.items())),
        "age_parse_mismatches": 0,
        "interpretation": "age labels reproduce; animal identity is not independently established"
    }, indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
