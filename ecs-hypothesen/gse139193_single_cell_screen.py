#!/usr/bin/env python3
"""Descriptive per-sample detection in author-filtered single-cell matrices."""
import gzip,hashlib,json,re,sys,tarfile,gc
from pathlib import Path
import numpy as np
import scipy
from scipy.io import mmread
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
ids={'GPR55':'ENSG00000135898','CNR2':'ENSG00000188822'}
meta={};key=None
with gzip.open(root/'family.gz','rt') as f:
 for s in f:
  if s.startswith('^SAMPLE = '):key=s.strip().split(' = ',1)[1]
  elif s.startswith('!Sample_title = '):meta[key]=s.strip().split(' = ',1)[1]
assert len(meta)==6
res={'accession':'GSE139193','scope':'Same parent study as bulk GSE139192, one iPSC line. Author-filtered barcodes; no causal or cell-level inference, no independent validation. Human and mouse endogenous gene UMIs only, exclude eGFP.','versions':{'numpy':np.__version__,'scipy':scipy.__version__},'samples':{}}
with tarfile.open(root/'raw.tar') as t:
 members={m.name:m for m in t.getmembers() if m.isfile()}
 for gsm,title in meta.items():
  def member(suffix):
   found=[m for n,m in members.items() if n.startswith(gsm+'_') and n.endswith(suffix)]
   assert len(found)==1
   return gzip.GzipFile(fileobj=t.extractfile(found[0]))
  with member('features.tsv.gz') as f:features=[l.decode().rstrip().split('\t') for l in f]
  with member('barcodes.tsv.gz') as f:nbar=sum(1 for _ in f)
  hs=[];ms=[];target={}
  for i,(gid,symbol,typ) in enumerate(features):
   if typ!='Gene Expression':continue
   human=re.fullmatch(r'(?:hg38_egfp_)?(ENSG\d+)(?:\.\d+)?',gid)
   mouse=re.fullmatch(r'(?:mm10_+)?ENSMUSG\d+(?:\.\d+)?',gid)
   if human:
    hs.append(i)
    for g,k in ids.items():
     if human[1]==k:assert g not in target;target[g]=i
   elif mouse:ms.append(i)
  assert set(target)==set(ids) and len(hs)>50000
  if title.startswith('In Vivo'):assert len(ms)>50000
  else:assert len(ms)==0
  with member('matrix.mtx.gz') as f:x=mmread(f).tocsr()
  assert x.shape==(len(features),nbar)
  h=np.asarray(x[hs,:].sum(axis=0)).ravel()
  m=np.asarray(x[ms,:].sum(axis=0)).ravel() if ms else np.zeros(nbar)
  frac=np.divide(h,h+m,out=np.zeros(nbar,dtype=float),where=(h+m)>0)
  g=x[target['GPR55'],:].toarray().ravel();c=x[target['CNR2'],:].toarray().ravel()
  sample={'condition':'transplanted' if title.startswith('In Vivo') else 'in_vitro','barcodes':nbar,'human_features':len(hs),'mouse_features':len(ms),'thresholds':{}}
  for depth in (500,1000,2000):
   use=(frac>=.9)&(h>=depth);n=int(use.sum());den=int(h[use].sum())
   sample['thresholds'][str(depth)]={'eligible_barcodes':n,'GPR55_positive':int(((g>0)&use).sum()),'CNR2_positive':int(((c>0)&use).sum()),'both_positive':int(((g>0)&(c>0)&use).sum()),'human_umis':den,'GPR55_umis':int(g[use].sum()),'CNR2_umis':int(c[use].sum()),'GPR55_aggregate_cpm':float(g[use].sum()/den*1e6) if den else None,'CNR2_aggregate_cpm':float(c[use].sum()/den*1e6) if den else None}
  res['samples'][gsm]=sample
  print(gsm,sample['thresholds']['1000'],file=sys.stderr,flush=True)
  del x;gc.collect()
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
res['input_sha256']={n:sha(root/n) for n in ('raw.tar','family.gz')}
print(json.dumps(res,indent=2))
