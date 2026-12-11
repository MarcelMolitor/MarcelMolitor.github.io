import sys,tarfile,gzip,io,json,hashlib
import numpy as np
from scipy.io import mmread
p=sys.argv[1];panel=['Psmb5','Psmb6','Psmb7','Psmb8','Psmb9','Psmb10','Psme1','Psme2','Psme3','Psme4'];out={}
with tarfile.open(p) as tar:
 for label,prefix in [('WT','GSM8011198_WT_Microglia'),('KO','GSM8011199_CB2RKO_Microglia')]:
  def read(s):return gzip.decompress(tar.extractfile(prefix+'_'+s+'.gz').read())
  genes=[x.split('\t')[1] for x in read('features.tsv').decode().splitlines()]
  X=mmread(io.BytesIO(read('matrix.mtx'))).tocsc();d=np.array(X.sum(axis=0)).ravel();n=np.diff(X.indptr)
  mt=np.array(X[[g.lower().startswith('mt-') for g in genes],:].sum(axis=0)).ravel()/np.maximum(d,1);out[label]={}
  for k,m in [('all',d>0),('qc200',(n>=200)&(mt<=.2)),('qc500',(n>=500)&(mt<=.1))]:
   sums=np.array(X[:,m].sum(axis=1)).ravel();total=sums.sum()
   out[label][k]={g:float(sums[genes.index(g)]/total*1e6) for g in panel}
contrasts={}
for k in out['WT']:
 for pc in (.1,.5,1):
  r={g:float(np.log2((out['KO'][k][g]+pc)/(out['WT'][k][g]+pc))) for g in panel}
  r['immune_core']=float(np.mean([r[g] for g in ('Psmb8','Psmb9','Psmb10')]))
  r['constitutive_core']=float(np.mean([r[g] for g in ('Psmb5','Psmb6','Psmb7')]))
  r['relative_core']=r['immune_core']-r['constitutive_core'];contrasts[k+'_'+str(pc)]=r
print(json.dumps({'sha256':hashlib.sha256(open(p,'rb').read()).hexdigest(),'cpm':out,'contrasts':contrasts},indent=2))
