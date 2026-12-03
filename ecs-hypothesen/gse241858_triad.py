"""Prespecified WT short-time descriptive triad test."""
import csv,gzip,hashlib,json,sys,math
from pathlib import Path
from statistics import median
p=Path(sys.argv[1])
genes=['MGLL','ABHD6','ABHD12']
keys=['CTRL_A_2','CTRL_B_1','CTRL_B_2']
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
out={'accession':'GSE241858','scope':'Prespecified WT matched title-key screen, no donor inference.','sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'keys':keys,'raw':{g:x[0] for g,x in v.items()},'cpm':cpm,'results':{}}
for pc in (.1,.5,1.):
    d={g:[math.log2((x[i+1]+pc)/(x[i+2]+pc)) for i in range(0,9,3)] for g,x in cpm.items()}
    out['results'][str(pc)]={'genes':{g:{'contrasts':x,'median':median(x),'positive':sum(a>0 for a in x)} for g,x in d.items()},'joint_expected':sum(a>0 and b<0 and c<0 for a,b,c in zip(*(d[g] for g in genes)))}
print(json.dumps(out,indent=2))
