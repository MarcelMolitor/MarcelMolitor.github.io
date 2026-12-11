import sys,openpyxl,collections,json,hashlib
import numpy as np
from scipy.stats import t
p=sys.argv[1];w=openpyxl.load_workbook(p,read_only=True,data_only=True)
groups=collections.defaultdict(list)
for sid,g,_,s,*_ in list(w['Sample ID'].values)[1:]:
 if g.startswith('WT') or g=='CNR2 k/o':groups[('KO' if g=='CNR2 k/o' else 'WT',s.split()[0])].append(sid.replace('-',''))
keys=[('KO','DD'),('WT','DD'),('KO','UnD'),('WT','UnD')];ids=sum([groups[k] for k in keys],[])
assert [len(groups[k]) for k in keys]==[6,3,5,5]
panel=['Psmb5','Psmb6','Psmb7','Psmb8','Psmb9','Psmb10','Psme1','Psme2','Psme3','Psme4']
it=w['Normalized data'].iter_rows(max_col=93,values_only=True);h=next(it);rows={}
for r in it:
 if r[2] in panel:assert r[2] not in rows;rows[r[2]]=r
assert len(rows)==10
out={}
for method in ('tpm','fpkm'):
 for pc in (.1,.5,1):
  X={g:np.log2(np.array([float(rows[g][h.index(method+'_'+sid)]) for sid in ids])+pc) for g in panel}
  X['immune_core']=np.mean([X[g] for g in ('Psmb8','Psmb9','Psmb10')],axis=0)
  X['constitutive_core']=np.mean([X[g] for g in ('Psmb5','Psmb6','Psmb7')],axis=0)
  X['relative_core']=X['immune_core']-X['constitutive_core'];result={}
  for g,y in X.items():
   a=np.split(y,[6,9,14]);mu=np.array([x.mean() for x in a]);n=np.array([len(x) for x in a]);v=np.array([x.var(ddof=1)/len(x) for x in a]);eff=float(mu@[1,-1,-1,1]);se=np.sqrt(v.sum());df=v.sum()**2/sum(v*v/(n-1));p0=float(2*t.sf(abs(eff)/se,df));half=t.ppf(.975,df)*se
   result[g]={'effect':eff,'p':p0,'ci':[eff-half,eff+half]}
  for fam in (panel,['immune_core','constitutive_core','relative_core']):
   q=1
   for i,g in reversed(list(enumerate(sorted(fam,key=lambda g:result[g]['p']),1))):
    q=min(q,result[g]['p']*len(fam)/i);result[g]['q']=q
  out[method+'_'+str(pc)]=result
print(json.dumps({'sha256':hashlib.sha256(open(p,'rb').read()).hexdigest(),'results':out},indent=2))
