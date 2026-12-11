import sys,tarfile,gzip,io,json,hashlib
import numpy as np
from scipy.io import mmread
p=sys.argv[1]; pools={}
sets={'microglia':['P2ry12','Tmem119','Sall1','Hexb','Gpr34'],'monocyte':['Ccr2','Ly6c2','Ly6i'],'BAM':['Mrc1','Ms4a7','Lyve1','Cd163','Pf4'],'Tcell':['Cd3d','Cd3e','Trac']}
with tarfile.open(p) as tar:
 for label,prefix in [('WT','GSM8011198_WT_Microglia'),('KO','GSM8011199_CB2RKO_Microglia')]:
  def read(s):return gzip.decompress(tar.extractfile(prefix+'_'+s+'.gz').read())
  genes=[x.split('\t')[1] for x in read('features.tsv').decode().splitlines()]
  X=mmread(io.BytesIO(read('matrix.mtx'))).tocsc()
  d=np.array(X.sum(axis=0)).ravel(); n=np.diff(X.indptr); mt=np.array(X[[g.lower().startswith('mt-') for g in genes],:].sum(axis=0)).ravel()/np.maximum(d,1)
  mask=(n>=200)&(mt<=.2);X=X[:,mask];d=d[mask]
  def get(g):
   assert genes.count(g)==1,g
   return X[genes.index(g),:].toarray().ravel()
  v={'depth':d,'Cnr2':get('Cnr2'),'Sall1':get('Sall1')}
  for k,gs in sets.items():v[k]=sum((get(g)>0).astype(int) for g in gs)
  pools[label]=v
def summarize(v,m):
 c=v['Cnr2'][m];d=v['depth'][m]
 return {'n':int(m.sum()),'cnr2_umi':int(c.sum()),'cpm':float(c.sum()/d.sum()*1e6) if len(c) else None,'positive_fraction':float((c>0).mean()) if len(c) else None}
out={}
for label,v in pools.items():
 masks={'all':v['depth']>0,'core4plus':v['microglia']>=4,'core5':v['microglia']==5,'Sall1_positive':v['Sall1']>0,'monocyte2plus':v['monocyte']>=2,'BAM2plus':v['BAM']>=2,'Tcell2plus':v['Tcell']>=2,
 'core4_no_other2':(v['microglia']>=4)&(v['monocyte']<2)&(v['BAM']<2)&(v['Tcell']<2),'core5_no_other2':(v['microglia']==5)&(v['monocyte']<2)&(v['BAM']<2)&(v['Tcell']<2)}
 out[label]={k:summarize(v,m) for k,m in masks.items()}
print(json.dumps({'sha256':hashlib.sha256(open(p,'rb').read()).hexdigest(),'marker_sets':sets,'pools':out},indent=2))
