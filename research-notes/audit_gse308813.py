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


# Independent count matrix with explicit GSM identifiers from NCBI's RNA-seq pipeline.
# Do not assume the author's generic Sample 1..16 columns follow GEO order.
url="https://www.ncbi.nlm.nih.gov/geo/download/?type=rnaseq_counts&acc=GSE308813&format=file&file=GSE308813_raw_counts_GRCh38.p13_NCBI.tsv.gz"
try:
    p=out/"ncbi_counts.tsv.gz"
    with urllib.request.urlopen(url,timeout=120) as r: p.write_bytes(r.read())
    with gzip.open(p,"rt") as f:
        reader=csv.reader(f,delimiter="\t")
        hdr=next(reader)
        if set(hdr[1:])!=set(samples) or len(hdr)!=17:
            raise ValueError("NCBI count columns do not match all 16 GSM accessions: "+str(hdr))
        n=0
        for row in reader:
            if len(row)!=17 or any(not v.isdecimal() for v in row[1:]):
                raise ValueError("Invalid raw count row")
            n+=1
    print("NCBI_ACCESSION_MATRIX_VERIFIED", n, hdr)
    (out/"ncbi_matrix_status.json").write_text(json.dumps({"status":"verified_header","rows":n,"header":hdr,"url":url,"sha256":hashlib.sha256(p.read_bytes()).hexdigest()},indent=2))
except Exception as e:
    if (out/"ncbi_counts.tsv.gz").exists(): (out/"ncbi_counts.tsv.gz").unlink()
    (out/"ncbi_matrix_status.json").write_text(json.dumps({"status":"unavailable_or_invalid","error":str(e),"url":url},indent=2))
    print("NCBI_ACCESSION_MATRIX_UNAVAILABLE",repr(e))
