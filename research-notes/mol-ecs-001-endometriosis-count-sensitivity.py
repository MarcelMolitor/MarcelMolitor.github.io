import sys,json,hashlib,collections
import numpy as np
import openpyxl
from scipy.stats import t
p=sys.argv[1]
w=openpyxl.load_workbook(p,read_only=True,data_only=True)
groups=collections.defaultdict(list)
for sid,g,_,s,*_ in list(w['Sample ID'].values)[1:]:
 if g.startswith('WT') or g=='CNR2 k/o':
  groups[('KO' if g=='CNR2 k/o' else 'WT',s.split()[0])].append(sid.replace('-',''))
keys=[('KO','DD'),('WT','DD'),('KO','UnD'),('WT','UnD')]
ids=sum([groups[k] for k in keys],[])
assert [len(groups[k]) for k in keys]==[6,3,5,5]
panel=['Gpr18','Npc2','Tnf','Ctsd','Ctsb','Ctsc','Lamp1','Cd63','Hexb','Nlrc5','Isg15','Ciita','Gbp2','Gbp3','Gbp5','Stat1','Irf1','Irf8','Tap1','B2m','H2-K1']
it=w['Normalized data'].iter_rows(max_col=93,values_only=True); h=next(it); ix=[h.index('read_count_'+s) for s in ids]
genes=[]; counts=[]
for r in it:
 genes.append(r[2]);counts.append([r[i] for i in ix])
X=np.array(counts,dtype=float)
valid=(np.isfinite(X)&(X>=0)).all(axis=1)
excluded=int((~valid).sum()); fractional=int(((X!=np.floor(X))&np.isfinite(X)).sum())
X=X[valid]; genes=[g for g,k in zip(genes,valid) if k]
assert np.all(np.isfinite(X)) and np.all(X>=0)
keep=(X>0).all(axis=1)
gm=np.exp(np.log(X[keep]).mean(axis=1))
sf=np.median(X[keep]/gm[:,None],axis=0)
sf/=np.exp(np.log(sf).mean())
result={}
for method,factors in [('median_ratio',sf),('library_size',X.sum(axis=0)/np.exp(np.log(X.sum(axis=0)).mean()))]:
 out={}
 for g in panel:
  assert genes.count(g)==1
  y=np.log2(X[genes.index(g)]/factors+.5)
  a=np.split(y,[6,9,14]); means=np.array([x.mean() for x in a]); v=np.array([x.var(ddof=1)/len(x) for x in a]); n=np.array([len(x) for x in a])
  effect=float(means@[1,-1,-1,1]); se=np.sqrt(v.sum()); df=v.sum()**2/sum(v*v/(n-1)); p0=float(2*t.sf(abs(effect)/se,df)); half=t.ppf(.975,df)*se
  out[g]={'effect':effect,'p':p0,'ci':[effect-half,effect+half]}
 q=1
 for i,g in reversed(list(enumerate(sorted(out,key=lambda g:out[g]['p']),1))):
  q=min(q,out[g]['p']*len(out)/i);out[g]['q']=q
 result[method]=out
print(json.dumps({'sha256':hashlib.sha256(open(p,'rb').read()).hexdigest(),'groups':{'_'.join(k):groups[k] for k in keys},'rows':len(genes),'excluded_rows':excluded,'fractional_cells_before_filter':fractional,'positive_all':int(keep.sum()),'size_factors':dict(zip(ids,sf.tolist())),'results':result},indent=2))
