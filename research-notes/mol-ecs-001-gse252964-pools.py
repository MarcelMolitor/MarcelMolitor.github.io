import sys,tarfile,gzip,io,json,hashlib
import numpy as np
from scipy.io import mmread
p=sys.argv[1]; panel=['Cnr2','Gpr18','Npc2','Tnf','Ctsd','Ctsb','Ctsc','Lamp1','Cd63','Hexb','Nlrc5','Isg15','Ciita','Gbp2','Gbp3','Gbp5','Stat1','Irf1','Irf8','Tap1','B2m','H2-K1','P2ry12','Tmem119','Aif1']
out={}
with tarfile.open(p) as tar:
 for label,prefix in [('WT','GSM8011198_WT_Microglia'),('KO','GSM8011199_CB2RKO_Microglia')]:
  def read(s):return gzip.decompress(tar.extractfile(prefix+'_'+s+'.gz').read())
  genes=[x.split('\t')[1] for x in read('features.tsv').decode().splitlines()]
  barcodes=read('barcodes.tsv').decode().splitlines()
  X=mmread(io.BytesIO(read('matrix.mtx'))).tocsc()
  assert X.shape==(len(genes),len(barcodes))
  totals=np.array(X.sum(axis=0)).ravel()
  detected=np.diff(X.indptr)
  mt=np.array(X[[g.lower().startswith('mt-') for g in genes],:].sum(axis=0)).ravel()/np.maximum(totals,1)
  out[label]={}
  for k,mask in [('all',totals>0),('qc200', (detected>=200)&(mt<=.2)),('qc500',(detected>=500)&(mt<=.1))]:
   mat=X[:,mask]; sums=np.array(mat.sum(axis=1)).ravel(); total=sums.sum()
   d={}
   for g in panel:
    ix=[i for i,v in enumerate(genes) if v==g]
    if len(ix)!=1: d[g]=None;continue
    i=ix[0];d[g]={'count':int(sums[i]),'cpm':float(sums[i]/total*1e6),'detected_fraction':float(mat[i,:].getnnz()/mat.shape[1])}
   out[label][k]={'cells':int(mask.sum()),'total_umi':int(total),'genes':d}
contrasts={}
for k in out['WT']:
 contrasts[k]={g:float(np.log2((out['KO'][k]['genes'][g]['cpm']+.5)/(out['WT'][k]['genes'][g]['cpm']+.5))) for g in panel if out['WT'][k]['genes'][g] is not None and out['KO'][k]['genes'][g] is not None}
print(json.dumps({'sha256':hashlib.sha256(open(p,'rb').read()).hexdigest(),'libraries':out,'log2_ko_wt':contrasts},indent=2))
