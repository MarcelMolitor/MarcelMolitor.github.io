#!/usr/bin/env python3
import urllib.request,gzip,csv,json,hashlib
from pathlib import Path
out=Path("data/GSE308813");out.mkdir(parents=True,exist_ok=True)
base="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE308nnn/GSE308813/"
files={"counts.csv.gz":"suppl/GSE308813_20240829_LB_rna_counts_only.csv.gz","family.soft.gz":"soft/GSE308813_family.soft.gz"}
audit={}
for name,rel in files.items():
    p=out/name
    with urllib.request.urlopen(base+rel,timeout=120) as r: p.write_bytes(r.read())
    audit[name]={"url":base+rel,"sha256":hashlib.sha256(p.read_bytes()).hexdigest()}
with gzip.open(out/"counts.csv.gz","rt",encoding="utf-8-sig") as f:
    reader=csv.reader(f);header=next(reader);first=next(reader);n=1+sum(1 for _ in reader)
audit["matrix"]={"header":header,"first_row":first,"rows":n}
samples={}
current=None
with gzip.open(out/"family.soft.gz","rt",errors="replace") as f:
    for line in f:
        line=line.rstrip()
        if line.startswith("^"): 
            current=line.split(" = ",1)[1] if line.startswith("^SAMPLE = ") else None
            if current: samples[current]={}
        elif current and line.startswith(("!Sample_title = ","!Sample_characteristics_ch1 = ","!Sample_description = ")):
            key,val=line.split(" = ",1);samples[current].setdefault(key,[]).append(val)
audit["samples"]=samples
(out/"intake.json").write_text(json.dumps(audit,indent=2))
print(json.dumps(audit,indent=2))
assert len(samples)==16, "Unexpected sample count"
