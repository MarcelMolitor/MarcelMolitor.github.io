#!/usr/bin/env python3
"""Descriptive per-sample detection in author-filtered single-cell matrices."""
import gzip,hashlib,json,re,sys,tarfile,gc
from pathlib import Path
import numpy as np
import scipy
from scipy.io import mmread
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
ids={'GPR55':'ENSG00000135898','CNR2':'ENSG00000188822'}
markers={'P2RY12','TMEM119','AIF1','CX3CR1'}
meta={};key=None
with gzip.open(root/'family.gz','rt') as f:
 for s in f:
  if s.startswith('^SAMPLE = '):key=s.strip().split(' = ',1)[1]
  elif s.startswith('!Sample_title = '):meta[key]=s.strip().split(' = ',1)[1]
assert len(meta)==6
res={'accession':'GSE139193','scope':'Post-result marker sensitivity on same dataset; marker counts are not definitive cell identity. No independent validation, inferential testing or functional claims. Human and mouse endogenous gene UMIs only, exclude eGFP.','versions':{'numpy':np.__version__,'scipy':scipy.__version__},'samples':{}}
with tarfile.open(root/'raw.tar') as t:
 members={m.name:m for m in t.getmembers() if m.isfile()}
 for gsm,title in meta.items():
  def member(suffix):
   found=[m for n,m in members.items() if n.startswith(gsm+'_') and n.endswith(suffix)]
   assert len(found)==1
   return gzip.GzipFile(fileobj=t.extractfile(found[0]))
  with member('features.tsv.gz') as f:features=[l.decode().rstrip().split('\t') for l in f]
  with member('barcodes.tsv.gz') as f:nbar=sum(1 for _ in f)
  hs=[];ms=[];target={};marker_rows={}
  for i,(gid,symbol,typ) in enumerate(features):
   if typ!='Gene Expression':continue
   human=re.fullmatch(r'(?:hg38_egfp_)?(ENSG\d+)(?:\.\d+)?',gid)
   mouse=re.fullmatch(r'(?:mm10_+)?ENSMUSG\d+(?:\.\d+)?',gid)
   if human:
    hs.append(i)
    sym=symbol.removeprefix('hg38_egfp_')
    if sym in markers:assert sym not in marker_rows;marker_rows[sym]=i
    for g,k in ids.items():
     if human[1]==k:assert g not in target;target[g]=i
   elif mouse:ms.append(i)
  assert set(target)==set(ids) and set(marker_rows)==markers and len(hs)>50000
  if title.startswith('In Vivo'):assert len(ms)>50000
  else:assert len(ms)==0
  with member('matrix.mtx.gz') as f:x=mmread(f).tocsr()
  assert x.shape==(len(features),nbar)
  h=np.asarray(x[hs,:].sum(axis=0)).ravel()
  m=np.asarray(x[ms,:].sum(axis=0)).ravel() if ms else np.zeros(nbar)
  frac=np.divide(h,h+m,out=np.zeros(nbar,dtype=float),where=(h+m)>0)
  g=x[target['GPR55'],:].toarray().ravel();c=x[target['CNR2'],:].toarray().ravel()
  mark=np.stack([x[marker_rows[k],:].toarray().ravel()>0 for k in sorted(markers)]).sum(axis=0)
  sample={'condition':'transplanted' if title.startswith('In Vivo') else 'in_vitro','barcodes':nbar,'human_features':len(hs),'mouse_features':len(ms),'thresholds':{}}
  for depth in (1000,):
   base=(frac>=.9)&(h>=depth)
   for minmarkers in (0,1,2,3):
    use=base&(mark>=minmarkers);n=int(use.sum());gp=int(((g>0)&use).sum());cp=int(((c>0)&use).sum());both=int(((g>0)&(c>0)&use).sum())
    sample['thresholds'][str(minmarkers)]={'eligible_barcodes':n,'GPR55_positive':gp,'CNR2_positive':cp,'both_positive':both,'expected_both_if_independent':gp*cp/n if n else None,'GPR55_positive_with_multiple_umis':int(((g>1)&use).sum()),'both_positive_with_multiple_umis_each':int(((g>1)&(c>1)&use).sum()),'median_depth_all':float(np.median(h[use])) if n else None,'median_depth_GPR55_positive':float(np.median(h[(g>0)&use])) if gp else None}
  res['samples'][gsm]=sample
  print(gsm,sample['thresholds']['2'],file=sys.stderr,flush=True)
  del x;gc.collect()
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
res['input_sha256']={n:sha(root/n) for n in ('raw.tar','family.gz')}
print(json.dumps(res,indent=2))
