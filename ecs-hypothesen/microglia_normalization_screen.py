#!/usr/bin/env python3
"""Post-result sensitivity of descriptive receptor contrasts to library normalization."""
import csv,gzip,hashlib,json,sys
from pathlib import Path
import numpy as np
cases=[('GSE139192',Path(sys.argv[1]),1,'in_vitro.60d.','in_vivo.60d.'),('GSE133432',Path(sys.argv[2]),2,'iMGL_SAL_','MBJ_xMG_GFP_')]
ids={'GPR55':'ENSG00000135898','CNR2':'ENSG00000188822'}
out={'scope':'Post-result sensitivity; no causal or statistical inference, no pooling. Median-ratio factors are a descriptive DESeq-style calculation, not a fitted differential-expression model.','studies':{}}
for acc,root,offset,vitro,vivo in cases:
 p=root/'counts.gz'
 with gzip.open(p,'rt') as f:
  r=csv.reader(f,delimiter='\t');names=next(r)[offset:]
  a=[i for i,n in enumerate(names) if n.startswith(vitro)]
  b=[i for i,n in enumerate(names) if n.startswith(vivo) and n[len(vivo):].isdigit()]
  assert len(a)==len(b)==(6 if acc=='GSE139192' else 3)
  selected=a+b; matrix=[]; idx={}
  for row in r:
   vals=[float(row[offset+i]) for i in selected]
   for g,gid in ids.items():
    if row[offset-1].split('.')[0]==gid:assert g not in idx;idx[g]=len(matrix)
   matrix.append(vals)
 x=np.asarray(matrix);assert np.all(np.isfinite(x)) and np.all(x>=0) and set(idx)==set(ids)
 pos=x[np.all(x>0,axis=1)]
 assert len(pos)>100
 gm=np.exp(np.log(pos).mean(axis=1));mr=np.median(pos/gm[:,None],axis=0)
 uq=np.array([np.quantile(col[col>0],.75) for col in x.T])
 lib=x.sum(axis=0)
 def normalize(f):return f/np.exp(np.log(f).mean())
 methods={'raw':np.ones(x.shape[1]),'library_sum':normalize(lib),'median_ratio':normalize(mr),'upper_quartile_positive':normalize(uq)}
 n=len(a);res={'input_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'n_per_group':n,'all_positive_reference_genes':len(pos),'methods':{},'raw_log2_GPR55_CNR2_ratio':{}}
 for method,factors in methods.items():
  vals=x/factors;results={}
  for g,i in idx.items():
   y=vals[i];m0=float(np.median(y[:n]));m1=float(np.median(y[n:]));results[g]={'in_vitro_median':m0,'transplanted_median':m1,'direction':'higher' if m1>m0 else 'lower' if m1<m0 else 'tie'}
  res['methods'][method]=results
 for pcount in (.1,.5,1):
  z=np.log2((x[idx['GPR55']]+pcount)/(x[idx['CNR2']]+pcount));res['raw_log2_GPR55_CNR2_ratio'][str(pcount)]={'in_vitro_median':float(np.median(z[:n])),'transplanted_median':float(np.median(z[n:]))}
 out['studies'][acc]=res
print(json.dumps(out,indent=2))
