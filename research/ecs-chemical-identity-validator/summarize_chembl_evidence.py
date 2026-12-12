#!/usr/bin/env python3
"""Create a conservative, assay-context-preserving review queue from ChEMBL exports.

This script joins activity rows to assay and document metadata. It does not rank
ligands, pool potency values, or decide whether a source-network edge is valid.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

ACTIVITY_FILE = "chembl_activity_records.csv"
ASSAY_FILE = "chembl_assay_records.csv"
DOCUMENT_FILE = "chembl_document_records.csv"

JOIN_FIELDS = [
    "activity_id", "molecule_chembl_id", "target_chembl_id", "target_organism",
    "assay_type", "standard_type", "standard_relation", "standard_value",
    "standard_units", "pchembl_value", "data_validity_comment",
    "assay_chembl_id", "assay_description", "assay_organism", "assay_tissue",
    "assay_cell_type", "assay_subcellular_fraction", "confidence_score",
    "confidence_description", "bao_format", "bao_label",
    "document_chembl_id", "document_title", "document_doi", "pubmed_id",
]

def read_csv(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))

def index_by(rows: list[dict], key: str) -> dict[str, dict]:
    return {row[key]: row for row in rows if row.get(key)}

def join_records(activities: list[dict], assays: list[dict], documents: list[dict]) -> list[dict]:
    assay_index = index_by(assays, "assay_chembl_id")
    document_index = index_by(documents, "document_chembl_id")
    output = []
    for activity in activities:
        assay = assay_index.get(activity.get("assay_chembl_id", ""), {})
        document_id = activity.get("document_chembl_id") or assay.get("document_chembl_id", "")
        document = document_index.get(document_id, {})
        row = {field: activity.get(field, "") for field in JOIN_FIELDS}
        for field in ("assay_description", "assay_organism", "assay_tissue", "assay_cell_type",
                      "assay_subcellular_fraction", "confidence_score", "confidence_description",
                      "bao_format", "bao_label"):
            row[field] = assay.get(field, "")
        row["document_chembl_id"] = document_id
        row["document_title"] = document.get("title", "")
        row["document_doi"] = document.get("doi", "")
        row["pubmed_id"] = document.get("pubmed_id", "")
        output.append(row)
    return output

def summarize(rows: list[dict]) -> dict:
    groups = Counter((
        r.get("molecule_chembl_id", ""), r.get("target_chembl_id", ""),
        r.get("target_organism", ""), r.get("assay_type", ""),
        r.get("standard_type", ""), r.get("standard_units", "")
    ) for r in rows)
    validity_flags = Counter((r.get("data_validity_comment") or "none") for r in rows)
    return {
        "activity_row_count": len(rows),
        "unique_molecules": sorted({r.get("molecule_chembl_id", "") for r in rows if r.get("molecule_chembl_id")}),
        "unique_targets": sorted({r.get("target_chembl_id", "") for r in rows if r.get("target_chembl_id")}),
        "unique_assays": len({r.get("assay_chembl_id", "") for r in rows if r.get("assay_chembl_id")}),
        "unique_documents": len({r.get("document_chembl_id", "") for r in rows if r.get("document_chembl_id")}),
        "validity_comment_counts": dict(validity_flags),
        "measurement_context_groups": [
            {"molecule": k[0], "target": k[1], "target_organism": k[2],
             "assay_type": k[3], "standard_type": k[4], "units": k[5], "records": v}
            for k, v in sorted(groups.items())
        ],
        "interpretation_guardrails": [
            "Counts are database records, not independent biological replicates.",
            "Do not average or rank Ki, Kd, IC50, EC50 or pChEMBL across assay contexts.",
            "Inspect target organism, assay organism, tissue, cell type, construct and document before evidence adjudication.",
            "A missing record or field is not evidence of biological absence.",
            "This output is a review queue, not validation of a source-network interaction.",
        ],
    }

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--indir", default="chembl-pilot-output")
    parser.add_argument("--outdir", default="chembl-pilot-review")
    args = parser.parse_args()
    indir, outdir = Path(args.indir), Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    activities = read_csv(indir / ACTIVITY_FILE)
    assays = read_csv(indir / ASSAY_FILE)
    documents = read_csv(indir / DOCUMENT_FILE)
    rows = join_records(activities, assays, documents)
    with (outdir / "chembl_review_queue.csv").open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=JOIN_FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    report = summarize(rows)
    (outdir / "chembl_review_summary.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
