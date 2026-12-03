#!/usr/bin/env python3
"""Post-result descriptive sensitivity, not independent confirmation."""
import csv,gzip,hashlib,statistics,json,sys
from pathlib import Path
cases=[
 ('GSE139192',Path(sys.argv[1]),1,'in_vitro.60d.','in_vivo.60d.'),
 ('GSE133432',Path(sys.argv[2]),2,'iMGL_SAL_','MBJ_xMG_GFP_')]
genes={'GPR55':'ENSG00000135898','CNR2':'ENSG00000188822'}
out={'scope':'Post-result targeted sensitivity; different source lines, no pooling, causal or inferential claim.','studies':{}}
for acc,root,offset,vitro,vivo in cases:
 p=root/'counts.gz'
 with gzip.open(p,'rt') as f:
  r=csv.reader(f,delimiter='\t');names=next(r)[offset:];lib=[0.]*len(names);vals={}
  for row in r:
   x=list(map(float,row[offset:]));assert len(x)==len(names)
   lib=[a+b for a,b in zip(lib,x)]
   for g,gid in genes.items():
    if row[offset-1].split('.')[0]==gid:assert g not in vals;vals[g]=x
 assert set(vals)==set(genes) and min(lib)>0
 a=[i for i,n in enumerate(names) if n.startswith(vitro)]
 b=[i for i,n in enumerate(names) if n.startswith(vivo) and n[len(vivo):].isdigit()]
 assert len(a)==len(b)==(6 if acc=='GSE139192' else 3)
 result={'input_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'n_per_group':len(a),'genes':{}}
 for g,x in vals.items():
  cpm=[v/l*1e6 for v,l in zip(x,lib)]
  result['genes'][g]={label:{'median_cpm':statistics.median(cpm[i] for i in idx),'median_raw':statistics.median(x[i] for i in idx),'raw_ge':{str(t):sum(x[i]>=t for i in idx) for t in (1,5,10)},'cpm_ge':{str(t):sum(cpm[i]>=t for i in idx) for t in (.1,.5,1)}} for label,idx in [('in_vitro',a),('transplanted',b)]}
 out['studies'][acc]=result
print(json.dumps(out,indent=2))
