#!/usr/bin/env python3
"""Schema and metadata audit for public human-microglia GEO series GSE219284."""
from pathlib import Path
import gzip, urllib.request, csv, json, re

OUT=Path("data/GSE219284"); OUT.mkdir(parents=True,exist_ok=True)
URL="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE219nnn/GSE219284/suppl/GSE219284_counts.txt.gz"
p=OUT/"GSE219284_counts.txt.gz"
req=urllib.request.Request(URL,headers={"User-Agent":"MOLITOR-Research-reproducible-analysis/1.0"})
with urllib.request.urlopen(req,timeout=120) as r, p.open("wb") as w: w.write(r.read())
with gzip.open(p,"rt",encoding="utf-8-sig",newline="") as f:
    first=[next(f) for _ in range(8)]
print("FILE_BYTES",p.stat().st_size)
for i,line in enumerate(first,1): print("HEADER_LINE",i,repr(line[:1500]))
# Parse the first non-comment line as the candidate header; report schema only.
with gzip.open(p,"rt",encoding="utf-8-sig",newline="") as f:
    lines=[]
    for line in f:
        if line.strip() and not line.startswith("#"):
            lines.append(line)
            break
    if not lines: raise RuntimeError("No tabular header found")
    fields=next(csv.reader(lines,delimiter="\t"))
print("COLUMN_COUNT",len(fields))
print("FIRST_COLUMNS",json.dumps(fields[:40]))
print("SAMPLE_LIKE_COLUMNS",json.dumps([x for x in fields if re.search(r"vehicle|APOE|TREM2|1w|4w|hMG",x,re.I)]))
print("GENE_ID_LIKE_COLUMNS",json.dumps([x for x in fields[:5] if re.search(r"gene|symbol|ensembl|id",x,re.I)]))
