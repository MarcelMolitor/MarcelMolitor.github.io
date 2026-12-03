"""Pre-specified descriptive screen; no statistical or causal inference."""
import csv, gzip, hashlib, json, sys
from pathlib import Path
from statistics import median
root=Path(sys.argv[1])
groups={"iMG":[f"human_iMG{i}" for i in range(1,7)],"oMG":[f"human_oMG{i}" for i in range(1,7)]}
for suffix,n in [("P7",3),("P12",4),("3week",3),("8week",3)]:
    groups["xMG_"+suffix]=[f"human_xMG{i}_{suffix}" for i in range(1,n+1)]
expected=[x for names in groups.values() for x in names]
out={"accession":"GSE226705","primary":"GPR55 median TPM xMG_8week minus iMG","files":{}}
for filename in ("tpm.gz","raw.gz"):
    p=root/filename
    with gzip.open(p,"rt") as f:
        reader=csv.reader(f,delimiter="\t")
        header=next(reader)
        assert header[8:]==expected
        targets={g:[] for g in ("GPR55","CNR2")}
        for row in reader:
            if len(row)>7 and row[7] in targets:
                targets[row[7]].append(row)
    result={"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"genes":{}}
    for gene,rows in targets.items():
        assert len(rows)==1
        row=rows[0]
        assert row[0]=={"GPR55":"NM_005683","CNR2":"NM_001841"}[gene]
        vals=dict(zip(expected,map(float,row[8:]),strict=True))
        summary={k:{"values":{n:vals[n] for n in names},"median":median(vals[n] for n in names),"positive":sum(vals[n]>0 for n in names)} for k,names in groups.items()}
        a=list(summary["xMG_8week"]["values"].values()); b=list(summary["iMG"]["values"].values())
        diffs=[x-y for x in a for y in b]
        result["genes"][gene]={"refseq":row[0],"groups":summary,"primary_median_difference":median(a)-median(b),"pairs_positive":sum(x>0 for x in diffs),"pairs_tied":sum(x==0 for x in diffs),"pairs_total":len(diffs)}
    out["files"][filename]=result
print(json.dumps(out,indent=2))
