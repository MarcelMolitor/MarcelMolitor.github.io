import sys,gzip,tarfile,json,hashlib
import numpy as np,pandas as pd
from scipy import stats
archive,annotation=sys.argv[1:]
pairs={"ND410":("MDM","GSM7982924","GSM7982923"),"ND607":("MDM","GSM7982927","GSM7982926"),"WT10":("iMg","GSM7982932","GSM7982931"),"WT14":("iMg","GSM7982935","GSM7982934")}
genes=['PSMB5','PSMB6','PSMB7','PSMB8','PSMB9','PSMB10','PSME1','PSME2','PSME3','PSME4']
h=pd.read_csv(annotation,sep="\t",dtype=str,keep_default_na=False)
mapping={}
for g in genes:
 ids=set(h[(h.status=='Approved')&(h.symbol==g)].ensembl_gene_id)-{''};assert len(ids)==1;mapping[g]=next(iter(ids))
wanted=[s for _,v,t in pairs.values() for s in (v,t)];data={}
with tarfile.open(archive) as tf:
 for m in tf:
  sid=m.name.split('_')[0]
  if sid not in wanted:continue
  with gzip.GzipFile(fileobj=tf.extractfile(m)) as z:df=pd.read_csv(z,sep='\t',comment='#')
  assert not df.Geneid.duplicated().any()
  data[sid]=pd.Series(pd.to_numeric(df.iloc[:,-1]).values,index=df.Geneid)
assert set(data)==set(wanted)
raw=pd.DataFrame({s:data[s] for s in wanted});assert not raw.isna().any().any()
positive=raw[(raw>0).all(axis=1)];sf=positive.div(np.exp(np.log(positive).mean(axis=1)),axis=0).median();sf/=np.exp(np.log(sf).mean())
out={}
for method,matrix in [('median_ratio',raw/sf),('cpm',raw.div(raw.sum(axis=0),axis=1)*1e6)]:
 for pc in (.1,.5,1):
  x=np.log2(matrix.loc[list(mapping.values())]+pc);x.index=genes
  delta=pd.DataFrame({d:x[t]-x[v] for d,(_,v,t) in pairs.items()})
  scores={'immune_core':delta.loc[['PSMB8','PSMB9','PSMB10']].mean(),'constitutive_core':delta.loc[['PSMB5','PSMB6','PSMB7']].mean()}
  scores['relative_core']=scores['immune_core']-scores['constitutive_core']
  results={}
  for g,s in scores.items():
   a=s.iloc[:2];b=s.iloc[2:];eff=float(b.mean()-a.mean());v=np.array([a.var(ddof=1)/2,b.var(ddof=1)/2]);se=np.sqrt(v.sum());df=v.sum()**2/sum(v*v);p=float(2*stats.t.sf(abs(eff/se),df));half=stats.t.ppf(.975,df)*se
   results[g]={'score_by_source':s.to_dict(),'effect':eff,'p':p,'ci':[eff-half,eff+half],'pairwise': [float(y-x) for x in a for y in b]}
  q=1
  for i,g in reversed(list(enumerate(sorted(results,key=lambda g:results[g]['p']),1))):
   q=min(q,results[g]['p']*len(results)/i);results[g]['q']=q
  out[method+'_'+str(pc)]=results
print(json.dumps({'sha256':{p:hashlib.sha256(open(p,'rb').read()).hexdigest() for p in (archive,annotation)},'raw_counts':raw.loc[list(mapping.values())].rename(index={v:k for k,v in mapping.items()}).to_dict(orient='index'),'results':out},indent=2))
