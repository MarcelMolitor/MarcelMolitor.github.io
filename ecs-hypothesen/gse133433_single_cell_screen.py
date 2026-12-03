#!/usr/bin/env python3
"""Independent xenograft single-cell detection screen, not a causal comparison."""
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
  if s.startswith('^SAMPLE = '):key=s.strip().split(' = ',1)[1];meta[key]={}
  elif s.startswith('!Sample_title = '):meta[key]['title']=s.strip().split(' = ',1)[1]
  elif s.startswith('!Sample_characteristics_ch1 = '):
   k,v=s.strip().split(' = ',1)[1].split(': ',1);meta[key][k]=v
assert len(meta)==4
res={'accession':'GSE133433','scope':'Independent study with xenografts only; human feature matrix and author mouse barcode exclusion. No human fraction computable without mouse feature counts. No inference or host-genotype effect claim.','versions':{'numpy':np.__version__,'scipy':scipy.__version__},'samples':{}}
with tarfile.open(root/'raw.tar') as t:
 members={m.name:m for m in t.getmembers() if m.isfile()}
 for gsm,md in meta.items():
  def member(suffix):
   found=[m for n,m in members.items() if n.startswith(gsm+'_') and n.endswith(suffix)]
   assert len(found)==1,(gsm,suffix,len(found))
   return gzip.GzipFile(fileobj=t.extractfile(found[0]))
  with member('_genes.tsv.gz') as f:features=[l.decode().rstrip().split('\t') for l in f]
  with member('_barcodes.tsv.gz') as f:bar=[l.decode().strip() for l in f]
  with member('_Mousebarcodes.tsv.gz') as f:mb={l.decode().strip() for l in f}
  assert len(bar)==len(set(bar))
  hs=[];target={};marker_rows={}
  for i,(gid,sym) in enumerate(features):
   human=re.fullmatch(r'(?:GRCh38_)?(ENSG\d+)(?:\.\d+)?',gid)
   if not human:continue
   hs.append(i);sym=sym.removeprefix('GRCh38_')
   for g,k in ids.items():
    if human[1]==k:assert g not in target;target[g]=i
   if sym in markers:assert sym not in marker_rows;marker_rows[sym]=i
  assert len(hs)==len(features) and set(target)==set(ids) and set(marker_rows)==markers
  with member('_matrix.mtx.gz') as f:x=mmread(f).tocsr()
  assert x.shape==(len(features),len(bar))
  h=np.asarray(x.sum(axis=0)).ravel()
  g=x[target['GPR55'],:].toarray().ravel();c=x[target['CNR2'],:].toarray().ravel()
  marks=np.stack([x[marker_rows[k],:].toarray().ravel()>0 for k in sorted(markers)]).sum(axis=0)
  nonmouse=np.array([b not in mb for b in bar])
  sample={'host_genotype':md['host genotype'],'host_sex':md['host sex'],'barcodes':len(bar),'listed_mouse_barcodes':len(mb),'mouse_barcode_overlap':int((~nonmouse).sum()),'thresholds':{}}
  for depth in (500,1000,2000):
   for m in (0,2):
    use=nonmouse&(h>=depth)&(marks>=m);n=int(use.sum());den=int(h[use].sum())
    sample['thresholds'][f'{depth}_markers_{m}']={'eligible_barcodes':n,'GPR55_positive':int(((g>0)&use).sum()),'CNR2_positive':int(((c>0)&use).sum()),'both_positive':int(((g>0)&(c>0)&use).sum()),'GPR55_multi_umi':int(((g>1)&use).sum()),'both_multi_umi':int(((g>1)&(c>1)&use).sum()),'human_umis':den,'GPR55_aggregate_cpm':float(g[use].sum()/den*1e6) if den else None,'CNR2_aggregate_cpm':float(c[use].sum()/den*1e6) if den else None}
  res['samples'][gsm]=sample
  print(gsm,sample['mouse_barcode_overlap'],sample['thresholds']['1000_markers_2'],file=sys.stderr,flush=True)
  del x;gc.collect()
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
res['input_sha256']={n:sha(root/n) for n in ('raw.tar','family.gz')}
print(json.dumps(res,indent=2))
