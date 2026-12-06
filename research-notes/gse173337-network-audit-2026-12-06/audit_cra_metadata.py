#!/usr/bin/env python3
"""Inventory GSA/iSeq metadata before any sequencing-data download.

Usage:
  python audit_cra_metadata.py CRA048855.metadata.csv CRA048855.metadata.xlsx
Outputs:
  CRA048855_metadata_inventory.txt
  CRA048855_metadata_rows.csv

This script does NOT infer biological replicate counts from sequencing runs.
Review Sample/Experiment/Run links manually before modeling.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd

KEY_TERMS = (
    "sample", "biosample", "experiment", "run", "accession", "title",
    "genotype", "strain", "treatment", "condition", "group", "tissue",
    "organ", "cell", "source", "replicate", "animal", "subject", "library"
)

def load_tables(paths):
    tables = []
    for path in paths:
        p = Path(path)
        if not p.exists():
            raise FileNotFoundError(p)
        if p.suffix.lower() == ".csv":
            tables.append((p.name, pd.read_csv(p, dtype=str, keep_default_na=False)))
        elif p.suffix.lower() in {".xlsx", ".xls"}:
            book = pd.ExcelFile(p)
            for sheet in book.sheet_names:
                tables.append((f"{p.name}::{sheet}", pd.read_excel(p, sheet_name=sheet, dtype=str).fillna("")))
        else:
            raise ValueError(f"Unsupported file: {p}")
    return tables

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("files", nargs="+", help="iSeq metadata CSV and/or XLSX files")
    ap.add_argument("--out", default="CRA048855_metadata_inventory", help="Output prefix")
    args = ap.parse_args()
    tables = load_tables(args.files)
    report = []
    rows = []
    for name, df in tables:
        report += [f"\n## {name}", f"Rows: {len(df)}", f"Columns: {len(df.columns)}",
                   "Headers: " + " | ".join(map(str, df.columns))]
        for col in df.columns:
            low = str(col).lower()
            if any(term in low for term in KEY_TERMS):
                vals = df[col].astype(str).str.strip()
                nonempty = vals[vals.ne("")]
                report.append(f"- {col}: nonempty={len(nonempty)}, unique={nonempty.nunique()}, top={nonempty.value_counts().head(15).to_dict()}")
                rows.append({"table": name, "column": str(col), "nonempty": len(nonempty),
                             "unique": nonempty.nunique(),
                             "duplicate_nonempty": int(nonempty.duplicated().sum()),
                             "top_values": repr(nonempty.value_counts().head(30).to_dict())})
        for col in df.columns:
            if any(term in str(col).lower() for term in ("sample", "biosample", "experiment", "run", "accession")):
                vals = df[col].astype(str).str.strip()
                dup = vals[vals.ne("") & vals.duplicated(keep=False)]
                if len(dup):
                    report.append(f"WARNING duplicate identifiers in {col}: {sorted(dup.unique())[:30]}")
    report += [
        "\n## Mandatory manual checks",
        "1. Join Run -> Experiment -> Sample/BioSample using the explicit accession columns.",
        "2. Count unique biological samples/animals, not Run rows or FASTQ files.",
        "3. Confirm genotype, treatment, tissue, time point, sex, strain/littermate status and batch from source metadata/publication.",
        "4. Identify technical lanes/runs belonging to the same biological sample.",
        "5. Reconcile group counts with the paper and record unresolved or missing fields.",
        "6. Do not fit genotype x treatment models until the experimental unit and group labels are verified.",
        "7. This inventory is descriptive only; it does not calculate expression or statistical significance."
    ]
    Path(args.out + ".txt").write_text("\n".join(report) + "\n", encoding="utf-8")
    pd.DataFrame(rows).to_csv(args.out + "_rows.csv", index=False)
    print(f"Wrote {args.out}.txt and {args.out}_rows.csv")
    print("Reminder: run-level records are not biological replicates.")

if __name__ == "__main__":
    main()
