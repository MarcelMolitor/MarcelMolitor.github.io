import gzip,sys,re,json,collections
import numpy as np
from scipy.stats import rankdata
from pathlib import Path
p=sys.argv[1]; ids={'CNR2':'ENSG00000188822','PTGES':'ENSG00000148344','GPR55':'ENSG00000135898','NFKBIA':'ENSG00000100906'}
# Fixed comparison panel: other innate inflammatory stimuli; label meanings require metadata confirmation.
stims=['R848','sLPS','P3C','PIC']; times=['6','24']
with gzip.open(p,'rt') as f:
 names=f.readline().rstrip('\n').split('\t')[6:]; groups=collections.defaultdict(list)
 for j,n in enumerate(names):
  m=re.fullmatch(r'(.+)_([^_]+)_(6|24)_([^_]+)',n)
  if m: groups[(m[1],m[4],m[2],m[3])].append(j)
 keys=sorted({k[:2] for k in groups if all(len(groups.get(k[:2]+(s,t),[]))==1 for s in stims+['Ctrl'] for t in times)})
 selected=sorted({groups[k+(s,t)][0] for k in keys for s in stims+['Ctrl'] for t in times}); ix={j:i for i,j in enumerate(selected)}; rows=[]; targets={}; total=np.zeros(len(selected))
 for line in f:
  fields=line.rstrip('\n').split('\t',6); ident=fields[1].split('.')[0]; vals=np.fromstring(fields[6],sep='\t',dtype=np.int64); assert len(vals)==len(names); v=vals[selected]; total+=v
  if ident not in ids.values() and np.mean(v>0)>=.8: rows.append(v.astype(np.float32))
  for gene,id in ids.items():
   if ident==id:
    assert gene not in targets;targets[gene]=v
assert len(targets)==4
bg=np.array(rows); del rows
prefixes=sorted({k[0] for k in keys}); masks=[np.array([k[0]==q for k in keys]) for q in prefixes]; 
positive=bg[(bg>0).all(axis=1)]
gm=np.exp(np.log(positive).mean(axis=1)); sf=np.median(positive/gm[:,None],axis=0); sf=sf/np.exp(np.log(sf).mean())
print('loaded',len(prefixes),len(bg),len(positive),flush=True)


# Working NB variance standardized paired count contrasts, not NB regression.
conds=[(s,t) for s in ['R848','sLPS'] for t in times]
idx={c:np.array([ix[groups[k+c][0]] for k in keys]) for c in conds+[('Ctrl',t) for t in times]}
assert len(keys)==len(prefixes)
n=len(keys); rng=np.random.default_rng(20261215); samples=np.vstack([np.arange(n),rng.integers(0,n,(3000,n))])
def score(A,B,E,F,alpha):
 r=(A/E).sum(axis=1,keepdims=True)/(B/F).sum(axis=1,keepdims=True)
 k=r*E/F; mu=(A+B)/(1+k); ma=k*mu
 var=ma+k*k*mu+alpha*(ma*ma+k*k*mu*mu)
 return np.divide(A-k*B,np.sqrt(var),out=np.zeros_like(var),where=var>0)
def corr(a,b,z=None):
 a=rankdata(a,axis=1); b=rankdata(b,axis=1); a-=a.mean(1,keepdims=True); b-=b.mean(1,keepdims=True)
 if z is not None:
  z=rankdata(z,axis=1);z-=z.mean(1,keepdims=True); zz=(z*z).sum(1,keepdims=True)
  a-=z*np.divide((a*z).sum(1,keepdims=True),zz,out=np.zeros_like(zz),where=zz>0); b-=z*np.divide((b*z).sum(1,keepdims=True),zz,out=np.zeros_like(zz),where=zz>0)
 den=np.sqrt((a*a).sum(1)*(b*b).sum(1));return np.divide((a*b).sum(1),den,out=np.full(len(a),np.nan),where=den>0)
res=[]
for method,offset in [('CPM',total/1e6),('MR',sf*np.median(total)/1e6)]:
 data=[]
 for s,t in conds:
  a=idx[s,t];b=idx['Ctrl',t]; z=np.median(np.log2(bg[:,a]/offset[a]+.1)-np.log2(bg[:,b]/offset[b]+.1),axis=0)[samples]
  data.append(([(targets[g][a][samples],targets[g][b][samples]) for g in ['CNR2','PTGES']],offset[a][samples],offset[b][samples],z))
 for alpha in [0,.1,1]:
  for adjust in [False,True]:
   cs=[]
   for pairs,E,F,z in data:
    a,b=[score(A,B,E,F,alpha) for A,B in pairs];cs.append(corr(a,b,z if adjust else None))
   d=cs[1]-cs[0]-cs[3]+cs[2];valid=d[1:][np.isfinite(d[1:])]; interval=np.quantile(valid,[.025,.975]).tolist()
   res.append(dict(normalization=method,alpha=alpha,adjust=adjust,correlations=[float(c[0]) for c in cs],contrast=float(d[0]),ci95=interval,valid_bootstrap=len(valid)))
   print(res[-1],flush=True)
out=dict(n=n,background_genes=len(bg),bootstrap=3000,seed=20261215,conditions=conds,results=res,notes='Working variance-standardized count contrast, not NB regression or latent correlation. Fixed dispersions, shared paired bootstrap, pooled ratio re-estimated, fixed normalization/background selection, double-zero score 0. Exploratory, not independent replication; official metadata unverified.')
Path(__file__).with_name('macromap_data15_results.json').write_text(json.dumps(out,indent=2))
