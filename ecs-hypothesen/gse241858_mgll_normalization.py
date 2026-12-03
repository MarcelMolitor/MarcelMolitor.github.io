"""Prespecified WT short-time descriptive triad test."""
import csv,gzip,hashlib,json,sys,math
from pathlib import Path
from statistics import median
import numpy as np
p=Path(sys.argv[1])
genes=['MGLL','ABHD6','ABHD12']
keys=['CTRL_A_2','CTRL_B_1','CTRL_B_2']
with gzip.open(p,'rt') as f:
    r=csv.reader(f,delimiter='\t');h=next(r);assert h[:2]==['ENTREZID','SYMBOL'] and len(h)==len(set(h))
    cols=[h.index(k+'_'+t) for k in keys for t in ('UNTR','LPS','IFN')]
    totals=[0]*len(cols);v={g:[] for g in genes}; matrix=[]
    for row in r:
        assert len(row)==len(h)
        x=[int(row[i]) for i in cols];assert min(x)>=0
        totals=[a+b for a,b in zip(totals,x)];matrix.append(x)
        if row[1] in v:v[row[1]].append(x)
assert all(len(x)==1 for x in v.values()) and min(totals)>0
x=np.array(matrix);positive=x[np.all(x>0,axis=1)]
def center(f):return f/np.exp(np.log(f).mean())
factors={"raw":np.ones(9),"library_sum":center(np.array(totals)),"median_ratio":center(np.median(positive/np.exp(np.log(positive).mean(axis=1))[:,None],axis=0)),"upper_quartile":center(np.array([np.quantile(c[c>0],.75) for c in x.T]))}
out={"scope":"Post hoc WT short-time descriptive sensitivity; no fitted DE model.","sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"all_positive_rows":len(positive),"methods":{}}
for method,f in factors.items():
    y=np.array(v["MGLL"][0])/f
    res={}
    for a,b,label in [(1,0,"LPS_vs_control"),(2,0,"IFN_vs_control"),(1,2,"LPS_vs_IFN")]:
        z=np.log2(y[a::3]/y[b::3])
        res[label]={"median_log2":float(np.median(z)),"positive":int((z>0).sum()),"negative":int((z<0).sum()),"values":z.tolist()}
    out["methods"][method]=res
print(json.dumps(out,indent=2))
