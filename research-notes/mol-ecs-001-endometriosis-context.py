import sys,hashlib,json,collections
import numpy as np
from scipy.stats import t
import openpyxl
p=sys.argv[1]
w=openpyxl.load_workbook(p,read_only=True,data_only=True)
groups=collections.defaultdict(list)
for sid,g,_,s,*_ in list(w['Sample ID'].values)[1:]:
 if g.startswith('WT') or g=='CNR2 k/o':
  groups[('KO' if g=='CNR2 k/o' else 'WT',s.split()[0])].append(sid.replace('-',''))
keys=[('KO','DD'),('WT','DD'),('KO','UnD'),('WT','UnD')]
assert [len(groups[k]) for k in keys]==[6,3,5,5]
panel=['Gpr18','Npc2','Tnf','Ctsd','Ctsb','Ctsc','Lamp1','Cd63','Hexb','Nlrc5','Isg15','Ciita','Gbp2','Gbp3','Gbp5','Stat1','Irf1','Irf8','Tap1','B2m','H2-K1']
it=w['Normalized data'].iter_rows(max_col=117,values_only=True); h=next(it)
results={}
for r in it:
 g=r[2]
 if g not in panel: continue
 assert g not in results
 results[g]={}
 for pc in (.1,.5,1):
  a=[np.log2(np.array([r[h.index('tpm_'+sid)] for sid in groups[k]],float)+pc) for k in keys]
  means=np.array([x.mean() for x in a]); v=np.array([x.var(ddof=1)/len(x) for x in a]); n=np.array([len(x) for x in a])
  effect=float(means@[1,-1,-1,1]); se=np.sqrt(v.sum()); df=v.sum()**2/sum(v*v/(n-1)); p0=float(2*t.sf(abs(effect)/se,df)); half=t.ppf(.975,df)*se
  results[g][str(pc)]={'effect':effect,'p':p0,'ci':[effect-half,effect+half]}
assert set(results)==set(panel)
for pc in ('0.1','0.5','1'):
 ordered=sorted(results,key=lambda g:results[g][pc]['p']); q=1
 for i,g in reversed(list(enumerate(ordered,1))):
  q=min(q,results[g][pc]['p']*len(ordered)/i);results[g][pc]['q']=q
print(json.dumps({'sha256':hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest(),'groups':{'_'.join(k):groups[k] for k in keys},'results':results},indent=2))
