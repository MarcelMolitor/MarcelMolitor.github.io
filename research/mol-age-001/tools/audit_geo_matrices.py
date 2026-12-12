#!/usr/bin/env python3
"""Download and perform a conservative metadata/feature audit of GSE278449 matrices.

Uses only the Python standard library. It does NOT run differential expression.
Run: py audit_geo_matrices.py --outdir data/geo-audit
"""
from __future__ import annotations
import argparse, csv, gzip, json, math, re, sys, urllib.request
from pathlib import Path

BASE = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE278nnn/GSE278449/suppl/"
FILES = {
    "bulk_raw": "GSE278449_WT_SgshKO_rnaseq_raw.txt.gz",
    "bulk_tpm": "GSE278449_WT_SgshKO_rnaseq_tpm.txt.gz",
}
PANEL = {
    "ECS_core": ["Cnr1","Cnr2","Gpr55","Gpr18","Gpr119","Faah","Mgll","Napepld","Dagla","Daglb","Abhd6","Abhd12","Pparg","Trpv1","Trpv2","Trpm7"],
    "microglia_immune": ["Aif1","P2ry12","Tmem119","Cx3cr1","Csf1r","Tyrobp","Trem2","Apoe","Lpl","Itgam","C1qa","C1qb","C1qc","Lyz2"],
    "lysosome_autophagy": ["Lamp1","Lamp2","Ctsb","Ctsd","Ctsl","Ctsz","Hexa","Hexb","Gba","Gpnmb","Lpl","Npc1","Npc2","Sgsh","Mitf","Tfeb","Tfe3","Atp6v1a","Atp6v1b2","Atp6v0d1","Sqstm1","Map1lc3b"],
}
def fetch(url: str, dest: Path):
    if dest.exists() and dest.stat().st_size:
        print(f"Using cached {dest.name} ({dest.stat().st_size:,} bytes)")
        return
    print(f"Downloading {url}")
    req = urllib.request.Request(url, headers={"User-Agent":"MOLITOR-Research-GEO-audit/1.0"})
    with urllib.request.urlopen(req, timeout=90) as r, dest.open("wb") as out:
        while True:
            chunk = r.read(1024 * 1024)
            if not chunk: break
            out.write(chunk)
    if dest.stat().st_size < 1000:
        raise RuntimeError(f"Unexpectedly small download: {dest}")
def norm(s):
    return re.sub(r"\.[0-9]+$", "", s.strip())
def audit(path: Path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8-sig", errors="replace", newline="") as fh:
        sample = fh.read(65536)
        fh.seek(0)
        try: dialect = csv.Sniffer().sniff(sample, delimiters="\t,;")
        except csv.Error: dialect = csv.excel_tab
        reader = csv.reader(fh, dialect)
        header = next(reader, [])
        if not header: raise RuntimeError(f"Empty matrix: {path}")
        width = len(header)
        rows = 0; malformed = 0; numeric = 0; integer_like = 0
        first_col = set(); panel_hits = {k:set() for k in PANEL}
        any_field_hits = {k:set() for k in PANEL}
        panel_lookup = {}
        for group, genes in PANEL.items():
            for gene in genes:
                panel_lookup.setdefault(gene.casefold(), set()).add(group)
        duplicates = set(); seen = set(); value_min = None; value_max = None
        for row in reader:
            if not row: continue
            rows += 1
            if len(row) != width: malformed += 1
            gene = norm(row[0]) if row else ""
            if gene:
                if gene in seen: duplicates.add(gene)
                seen.add(gene); first_col.add(gene)
                for group, genes in PANEL.items():
                    if gene.casefold() in {g.casefold() for g in genes}: panel_hits[group].add(gene)
            # Inspect every field for exact gene-symbol tokens; no substring matches.
            for field in row:
                token = norm(field).casefold()
                groups = panel_lookup.get(token, set())
                for group in groups:
                    any_field_hits[group].add(norm(field))
            for cell in row[1:]:
                try:
                    v = float(cell)
                    if not math.isfinite(v): continue
                    numeric += 1
                    if abs(v-round(v)) < 1e-8: integer_like += 1
                    value_min = v if value_min is None else min(value_min,v)
                    value_max = v if value_max is None else max(value_max,v)
                except (ValueError, TypeError): pass
    return {
        "file": path.name, "delimiter": "tab" if dialect.delimiter=="\t" else dialect.delimiter,
        "header_first_12": header[:12], "sample_like_header_ids": [h for h in header if re.search(r"\bGSM\d+\b", h, re.I)],
        "columns": width, "data_rows": rows,
        "malformed_row_widths": malformed, "first_column_unique_ids": len(seen),
        "duplicate_first_column_ids": sorted(duplicates)[:50],
        "numeric_cells": numeric, "integer_like_fraction": (integer_like/numeric if numeric else None),
        "numeric_min": value_min, "numeric_max": value_max,
        "panel_matches_first_column": {k: sorted(v) for k,v in panel_hits.items()},
        "panel_match_counts_first_column": {k: len(v) for k,v in panel_hits.items()},
        "panel_matches_any_exact_field": {k: sorted(v) for k,v in any_field_hits.items()},
        "panel_match_counts_any_exact_field": {k: len(v) for k,v in any_field_hits.items()},
        "interpretation_limit": "Exact gene-symbol matches are checked in the first column and all row fields. If the matrix uses Ensembl IDs without a symbol annotation column, absence is inconclusive; map IDs using the matching genome annotation before interpreting."
    }
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--outdir", default="geo278449_audit")
    args=ap.parse_args()
    out=Path(args.outdir); out.mkdir(parents=True,exist_ok=True)
    results={"accession":"GSE278449","source":"NCBI GEO supplementary files","files":{}}
    for key,name in FILES.items():
        dest=out/name
        fetch(BASE+name,dest)
        results["files"][key]=audit(dest)
    results["panel_definition"]=PANEL
    results["analysis_status"]="Descriptive file/feature audit only; no differential-expression model or biological inference."
    target=out/"GSE278449_matrix_audit.json"
    target.write_text(json.dumps(results,indent=2),encoding="utf-8")
    print(json.dumps(results,indent=2))
    print(f"\nWrote {target}")
if __name__=="__main__":
    try: main()
    except Exception as e:
        print(f"ERROR: {e}",file=sys.stderr); sys.exit(1)
