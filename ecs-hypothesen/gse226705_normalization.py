"""Post hoc normalization sensitivity of GSE226705; no fitted DE model."""
import csv, gzip, hashlib, json, sys
from pathlib import Path
import numpy as np
p=Path(sys.argv[1])
with gzip.open(p,'rt') as f:
    reader=csv.reader(f,delimiter='\t')
    header=next(reader)
    names=[f'human_iMG{i}' for i in range(1,7)]+[f'human_xMG{i}_8week' for i in range(1,4)]
    cols=[header.index(n) for n in names]
    rows=list(reader)
x=np.array([[float(r[i]) for i in cols] for r in rows])
assert np.all(np.isfinite(x)) and np.all(x>=0)
idx={}
for g in ('GPR55','CNR2'):
    hits=[i for i,r in enumerate(rows) if r[7]==g]
    assert len(hits)==1
    idx[g]=hits[0]
positive=x[np.all(x>0,axis=1)]
assert len(positive)>100
gm=np.exp(np.log(positive).mean(axis=1))
def center(f):
    assert np.all(f>0)
    return f/np.exp(np.log(f).mean())
methods={'raw':np.ones(9),'library_sum':center(x.sum(axis=0)),'median_ratio':center(np.median(positive/gm[:,None],axis=0)),'upper_quartile_positive':center(np.array([np.quantile(c[c>0],.75) for c in x.T]))}
out={'accession':'GSE226705','scope':'Post hoc descriptive sensitivity, same nine samples, not independent tests or DE model. Library sum is over supplied annotation rows, not total aligned reads.','input_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'numpy':np.__version__,'samples':names,'all_positive_reference_rows':len(positive),'methods':{}}
for method,factor in methods.items():
    result={}
    for g,i in idx.items():
        y=x[i]/factor
        a,b=y[:6],y[6:]
        result[g]={'in_vitro_median':float(np.median(a)),'transplanted_median':float(np.median(b)),'pairs_positive':int((b[:,None]>a).sum()),'pairs_tied':int((b[:,None]==a).sum()),'values':y.tolist()}
    out['methods'][method]={'factors':factor.tolist(),'genes':result}
print(json.dumps(out,indent=2))
