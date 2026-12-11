import sys,tarfile,gzip,io,json,hashlib
import numpy as np
from scipy.io import mmread
p=sys.argv[1]; pools={}
with tarfile.open(p) as tar:
 for label,prefix in [('WT','GSM8011198_WT_Microglia'),('KO','GSM8011199_CB2RKO_Microglia')]:
  def read(s):return gzip.decompress(tar.extractfile(prefix+'_'+s+'.gz').read())
  genes=[x.split('\t')[1] for x in read('features.tsv').decode().splitlines()]
  X=mmread(io.BytesIO(read('matrix.mtx'))).tocsc()
  d=np.array(X.sum(axis=0)).ravel(); n=np.diff(X.indptr); mt=np.array(X[[g.lower().startswith('mt-') for g in genes],:].sum(axis=0)).ravel()/np.maximum(d,1)
  mask=(n>=200)&(mt<=.2); X=X[:,mask];d=d[mask]
  def get(g):
   assert genes.count(g)==1
   return X[genes.index(g),:].toarray().ravel()
  pools[label]={'depth':d,'cnr2':get('Cnr2'),'P2ry12':get('P2ry12'),'Tmem119':get('Tmem119'),'Aif1':get('Aif1')}
def summary(c,d):
 return {'n':len(c),'positive':int((c>0).sum()),'positive_fraction':float((c>0).mean()),'sum':int(c.sum()),'cpm':float(c.sum()/d.sum()*1e6),'mean_positive':float(c[c>0].mean()) if (c>0).any() else None}
edges=np.quantile(np.concatenate([v['depth'] for v in pools.values()]),[.25,.5,.75]); out={}
for label,v in pools.items():
 c=v['cnr2']; d=v['depth']; rank=np.argsort(-c,kind='stable')
 o={'all':summary(c,d),'histogram':{str(i):int((c==i).sum()) for i in range(6)},'ge6':int((c>=6).sum()),'trim':{},'marker_double_positive':summary(c[(v['P2ry12']>0)&(v['Tmem119']>0)],d[(v['P2ry12']>0)&(v['Tmem119']>0)]),'depth_bins':[]}
 for pct in (.01,.05,.1):
  k=int(np.ceil(len(c)*pct));keep=rank[k:];o['trim'][str(pct)]={'removed_count_share':float(c[rank[:k]].sum()/c.sum()),**summary(c[keep],d[keep])}
 for b in range(4):
  m=np.digitize(d,edges)==b;o['depth_bins'].append(summary(c[m],d[m]))
 out[label]=o
print(json.dumps({'sha256':hashlib.sha256(open(p,'rb').read()).hexdigest(),'depth_edges':edges.tolist(),'pools':out},indent=2))
