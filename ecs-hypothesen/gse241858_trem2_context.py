"""Prespecified WT short-time descriptive triad test."""
import csv,gzip,hashlib,json,sys,math
from pathlib import Path
from statistics import median
p=Path(sys.argv[1])
genes=['MGLL','ABHD6','ABHD12']
keys=[g+'_'+k for g in ('CTRL','R47H') for k in ('A_2','B_1','B_2')]
with gzip.open(p,'rt') as f:
    r=csv.reader(f,delimiter='\t');h=next(r);assert h[:2]==['ENTREZID','SYMBOL'] and len(h)==len(set(h))
    cols=[h.index(k+'_'+t) for k in keys for t in ('UNTR','LPS','IFN')]
    totals=[0]*len(cols);v={g:[] for g in genes}
    for row in r:
        assert len(row)==len(h)
        x=[int(row[i]) for i in cols];assert min(x)>=0
        totals=[a+b for a,b in zip(totals,x)]
        if row[1] in v:v[row[1]].append(x)
assert all(len(x)==1 for x in v.values()) and min(totals)>0
cpm={g:[a/b*1e6 for a,b in zip(x[0],totals)] for g,x in v.items()}
out={"scope":"Post hoc genotype-context screen, matched title labels not proven donor pairs.","sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"results":{}}
for pc in (.1,.5,1.):
    z={g:[math.log2((x[i+1]+pc)/(x[i+2]+pc)) for i in range(0,18,3)] for g,x in cpm.items()}
    out["results"][str(pc)]={g:{"WT":x[:3],"R47H":x[3:],"WT_median":median(x[:3]),"R47H_median":median(x[3:]),"difference_of_medians":median(x[3:])-median(x[:3])} for g,x in z.items()}
print(json.dumps(out,indent=2))
