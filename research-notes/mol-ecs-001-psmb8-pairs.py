import gzip,csv,sys,json,hashlib,collections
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
panel=['Psmb8','Tnf','Cxcl10','H2-D1']
with gzip.open(norm,'rt') as f: rows=[r for r in csv.DictReader(f,delimiter='\t') if r['SYMBOL'] in panel]
assert len(rows)==4
out={}
for design in ('all','balanced'):
 for pc in (.5,1,5):
  results={}
  for r in rows:
   for stim,other in [('LPS_IFNg','CpG'),('Poly_IC','CpG'),('Poly_IC','LPS_IFNg')]:
    keys=[('CB2-/-',stim),('CB2-/-',other),('WT',stim),('WT',other)]
    a=[]
    for g,s in keys:
     ids=[sid for sid,m in meta.items() if m['genotype']==g and m['agent']==s and not (design=='balanced' and sid.startswith('218'))]
     a.append(np.log2(np.array([float(r[sid]) for sid in ids])+pc))
    mu=np.array([x.mean() for x in a]); n=np.array([len(x) for x in a]); v=np.array([x.var(ddof=1)/len(x) for x in a]); effect=float(mu@[1,-1,-1,1]); se=np.sqrt(v.sum());df=v.sum()**2/sum(v*v/(n-1));p=float(2*t.sf(abs(effect)/se,df));h=t.ppf(.975,df)*se
    results[r['SYMBOL']+'_'+stim+'_vs_'+other]={'effect':effect,'p':p,'ci':[effect-h,effect+h],'n':n.tolist()}
  q=1
  for i,k in reversed(list(enumerate(sorted(results,key=lambda k:results[k]['p']),1))):
   q=min(q,results[k]['p']*len(results)/i);results[k]['q']=q
  out[design+'_'+str(pc)]=results
print(json.dumps({'sha256':{p:hashlib.sha256(open(p,'rb').read()).hexdigest() for p in (norm,soft)},'results':out},indent=2))
