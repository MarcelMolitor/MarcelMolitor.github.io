import sys,tarfile,gzip,io,json,hashlib,math
import numpy as np
from scipy.io import mmread
from scipy.stats import hypergeom
p=sys.argv[1];out={}
with tarfile.open(p) as tar:
 for label,prefix in [('WT','GSM8011198_WT_Microglia'),('KO','GSM8011199_CB2RKO_Microglia')]:
  def read(s):return gzip.decompress(tar.extractfile(prefix+'_'+s+'.gz').read())
  genes=[x.split('\t')[1] for x in read('features.tsv').decode().splitlines()]
  X=mmread(io.BytesIO(read('matrix.mtx'))).tocsc();d=np.array(X.sum(axis=0)).ravel();n=np.diff(X.indptr);mt=np.array(X[[g.lower().startswith('mt-') for g in genes],:].sum(axis=0)).ravel()/np.maximum(d,1)
  def get(g):
   assert genes.count(g)==1,g
   return X[genes.index(g),:].toarray().ravel()
  c=get('Cnr2');g=get('Gpr55');core=sum((get(z)>0).astype(int) for z in ['P2ry12','Tmem119','Sall1','Hexb','Gpr34'])
  qc=(n>=200)&(mt<=.2)
  def calc(m,threshold):
   N=int(m.sum());a=int(((c>=threshold)&m).sum());b=int(((g>=threshold)&m).sum());both=int(((c>=threshold)&(g>=threshold)&m).sum())
   return {'n':N,'cnr2':a,'gpr55':b,'both':both,'expected':a*b/N if N else None,'p_zero_reference':float(hypergeom.pmf(0,N,a,b)) if N else None}
  masks={'all':d>0,'qc200':qc,'qc500':(n>=500)&(mt<=.1),'core5':qc&(core==5)}
  o={k:{str(t):calc(m,t) for t in (1,2)} for k,m in masks.items()}
  q=np.quantile(d[qc],[.25,.5,.75]); bins=[calc(qc&(np.digitize(d,q)==i),1) for i in range(4)]
  o['depth_stratified']={'bins':bins,'expected':sum(b['expected'] for b in bins),'p_zero_reference':math.prod(b['p_zero_reference'] for b in bins)}
  out[label]=o
print(json.dumps({'sha256':hashlib.sha256(open(p,'rb').read()).hexdigest(),'pools':out},indent=2))
