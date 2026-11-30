"""BIO-004: descriptive tissue RNA expression using an archived HPA consensus ZIP."""
import argparse
import csv
import hashlib
import io
import json
import math
import statistics
import zipfile
from pathlib import Path

TARGETS = ("CNR1","CNR2","GPR55","FAAH","MGLL","DAGLA","DAGLB","ABHD6","ABHD12")

def analyze(path):
    records = {g: {} for g in TARGETS}
    ids = {g: set() for g in TARGETS}
    with zipfile.ZipFile(path) as archive:
        files = [x for x in archive.namelist() if x.endswith("rna_tissue_consensus.tsv")]
        if len(files) != 1:
            raise ValueError("Expected one HPA consensus TSV")
        with archive.open(files[0]) as raw:
            reader = csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig"), delimiter="\t")
            if not {"Gene","Gene name","Tissue","nTPM"}.issubset(reader.fieldnames or []):
                raise ValueError("Unexpected HPA schema")
            for row in reader:
                gene = row["Gene name"]
                if gene not in records:
                    continue
                tissue = row["Tissue"]
                value = float(row["nTPM"])
                if not tissue or not math.isfinite(value) or value < 0 or tissue in records[gene]:
                    raise ValueError(f"Invalid or duplicate record: {gene}/{tissue}")
                records[gene][tissue] = value
                ids[gene].add(row["Gene"])
    if any(not records[g] or len(ids[g]) != 1 for g in TARGETS):
        raise ValueError("Missing or ambiguous target genes")
    common = set.intersection(*(set(v) for v in records.values()))
    if not common:
        raise ValueError("No common tissues")
    summaries = {}
    for gene, rows in records.items():
        values = [rows[t] for t in common]
        summaries[gene] = {"ensembl_id":next(iter(ids[gene])),"tissue_count":len(common),
                           "median_ntpm":statistics.median(values),
                           "top_tissues":sorted(((t,rows[t]) for t in common),key=lambda x:(-x[1],x[0]))[:5],
                           "missing_tissues":sorted(set.union(*(set(v) for v in records.values()))-set(rows))}
    return {"protocol":"BIO-004-v1","source_documentation":"https://www.proteinatlas.org/about/download",
            "input_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
            "common_tissues":sorted(common),"genes":summaries,
            "matrix_ntpm":{g:{t:records[g][t] for t in sorted(common)} for g in TARGETS},
            "limitations":"Descriptive bulk tissue RNA, not protein abundance, receptor activity, cell-specific expression or clinical inference. No missing values imputed."}

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("archive",type=Path)
    args=p.parse_args()
    print(json.dumps(analyze(args.archive),indent=2))
