import gzip,csv,sys,json,hashlib
import numpy as np
from scipy.stats import t
norm,soft=sys.argv[1:];meta={};cur=None
with gzip.open(soft,'rt') as f:
 for l in f:
  if l.startswith('^SAMPLE = '):cur={}
  if cur is None:continue
  if l.startswith('!Sample_title = '):
   cur['id']=l.split(' = ',1)[1].strip().split('_')[0];meta[cur['id']]=cur
  if l.startswith('!Sample_characteristics_ch1 = '):
   k,v=l.split(' = ',1)[1].strip().split(': ',1);cur[k]=v
panel=['Psmb5','Psmb6','Psmb7','Psmb8','Psmb9','Psmb10','Psme1','Psme2','Psme3','Psme4']
with gzip.open(norm,'rt') as f: rows={r['SYMBOL']:r for r in csv.DictReader(f,delimiter='\t') if r['SYMBOL'] in panel}
assert len(rows)==10
out={}
pairs=[('LPS_IFNg','none'),('CpG','none'),('Poly_IC','none'),('LPS_IFNg','CpG'),('Poly_IC','CpG'),('Poly_IC','LPS_IFNg')]
for design in ('all','balanced'):
 for pc in (.5,1,5):
  X={sid:{g:np.log2(float(rows[g][sid])+pc) for g in panel} for sid in meta}
  for sid,v in X.items():
   v['immune_core']=np.mean([v[g] for g in ('Psmb8','Psmb9','Psmb10')])
   v['constitutive_core']=np.mean([v[g] for g in ('Psmb5','Psmb6','Psmb7')])
   v['relative_core']=v['immune_core']-v['constitutive_core']
  results={}
  for g in panel+['immune_core','constitutive_core','relative_core']:
   for stim,other in pairs:
    keys=[('CB2-/-',stim),('CB2-/-',other),('WT',stim),('WT',other)]
    a=[]
    for genotype,s in keys:
     ids=[sid for sid,m in meta.items() if m['genotype']==genotype and m['agent']==s and not (design=='balanced' and sid.startswith('218'))]
     a.append(np.array([X[sid][g] for sid in ids]))
    mu=np.array([x.mean() for x in a]);n=np.array([len(x) for x in a]);v=np.array([x.var(ddof=1)/len(x) for x in a]);eff=float(mu@[1,-1,-1,1]);se=np.sqrt(v.sum());df=v.sum()**2/sum(v*v/(n-1));p=float(2*t.sf(abs(eff)/se,df));h=t.ppf(.975,df)*se
    results[g+'_'+stim+'_vs_'+other]={'effect':eff,'p':p,'ci':[eff-h,eff+h]}
  # distinct prespecified exploratory families by endpoint type: all 60 gene and all 18 score contrasts
  for family in (panel,['immune_core','constitutive_core','relative_core']):
   keys=[k for k in results if any(k.startswith(g+'_') for g in family)];q=1
   for i,k in reversed(list(enumerate(sorted(keys,key=lambda k:results[k]['p']),1))):
    q=min(q,results[k]['p']*len(keys)/i);results[k]['q']=q
  out[design+'_'+str(pc)]=results
print(json.dumps({'sha256':{p:hashlib.sha256(open(p,'rb').read()).hexdigest() for p in (norm,soft)},'results':out},indent=2))
