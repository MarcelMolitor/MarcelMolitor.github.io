"""BIO-004: descriptive tissue RNA expression using an archived HPA consensus ZIP."""
import argparse
import csv
import hashlib
import io
import json
import math
import re
import statistics
import zipfile
from pathlib import Path

TARGETS = ("CNR1","CNR2","GPR55","FAAH","MGLL","DAGLA","DAGLB","ABHD6","ABHD12")

def validate_mapping(mapping):
    if not isinstance(mapping, dict) or set(mapping) != set(TARGETS):
        raise ValueError("Mapping must contain exactly the nine target genes")
    if any(not isinstance(v,str) or not re.fullmatch(r"ENSG[0-9]{11}",v) for v in mapping.values()):
        raise ValueError("Invalid Ensembl gene identifier")
    if len(set(mapping.values())) != len(TARGETS):
        raise ValueError("Ensembl identifiers must be unique")
    return {v:k for k,v in mapping.items()}

def analyze(path, mapping=None, expected_tissue_count=None):
    reverse = validate_mapping(mapping) if mapping is not None else None
    records = {g: {} for g in TARGETS}
    ids = {g: set() for g in TARGETS}
    with zipfile.ZipFile(path) as archive:
        files = [x for x in archive.namelist() if x.endswith("rna_tissue_consensus.tsv")]
        if len(files) != 1:
            raise ValueError("Expected one HPA consensus TSV")
        with archive.open(files[0]) as raw:
            reader = csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig"), delimiter="\t")
            required = {"Gene","Tissue","nTPM"} | ({"Gene name"} if reverse is None else set())
            if not required.issubset(reader.fieldnames or []):
                raise ValueError("Unexpected HPA schema")
            for row in reader:
                gene = reverse.get(row["Gene"]) if reverse is not None else row["Gene name"]
                if reverse is not None and gene is not None and row.get("Gene name") not in (None, "", gene):
                    raise ValueError("Gene symbol conflicts with explicit mapping")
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
    if expected_tissue_count is not None and (expected_tissue_count < 1 or any(len(rows) != expected_tissue_count for rows in records.values()) or len(common) != expected_tissue_count):
        raise ValueError(f"Expected {expected_tissue_count} shared tissues for every target; found {len(common)}")
    summaries = {}
    for gene, rows in records.items():
        values = [rows[t] for t in common]
        summaries[gene] = {"ensembl_id":next(iter(ids[gene])),"tissue_count":len(common),
                           "median_ntpm":statistics.median(values),
                           "top_tissues":sorted(((t,rows[t]) for t in common),key=lambda x:(-x[1],x[0]))[:5],
                           "missing_tissues":sorted(set.union(*(set(v) for v in records.values()))-set(rows))}
    return {"protocol":"BIO-004-v1","source_documentation":"https://www.proteinatlas.org/about/download",
            "input_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
            "gene_mapping":mapping,
            "gene_mapping_sha256":hashlib.sha256(json.dumps(mapping,sort_keys=True).encode()).hexdigest() if mapping is not None else None,
            "expected_tissue_count":expected_tissue_count,
            "common_tissues":sorted(common),"genes":summaries,
            "matrix_ntpm":{g:{t:records[g][t] for t in sorted(common)} for g in TARGETS},
            "limitations":"Descriptive bulk tissue RNA, not protein abundance, receptor activity, cell-specific expression or clinical inference. No missing values imputed."}

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("archive",type=Path)
    p.add_argument("--gene-map",type=Path,help="JSON gene-symbol to Ensembl-ID mapping; verify provenance independently")
    p.add_argument("--expected-tissue-count",type=int,help="Independently established tissue count for the selected release")
    args=p.parse_args()
    mapping=json.loads(args.gene_map.read_text(encoding="utf-8")) if args.gene_map else None
    print(json.dumps(analyze(args.archive,mapping,args.expected_tissue_count),indent=2))
