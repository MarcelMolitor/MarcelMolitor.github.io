import sys
import pandas as pd,numpy as np
c=pd.read_csv(sys.argv[1],sep=r'\s+',index_col=0)
m=pd.DataFrame([x.rsplit('-',2) for x in c.columns],columns=['donor','region','stimulus'],index=c.columns)
m=m[m.stimulus.isin(['LPS','IFNy'])].copy()
m['pair']=m.donor+'|'+m.region
valid=m.groupby('pair').stimulus.agg(lambda x:len(x)==2 and x.nunique()==2)
m=m[m.pair.isin(valid[valid].index)]
ids=[next(x for x in c.index if x.split('.')[0]==g) for g in ['ENSG00000125245','ENSG00000140853']]
lib=c.sum(); det=(c>0).sum()
m['x']=np.log2(c.loc[ids[0],m.index]/lib[m.index]*1e6+1)
m['y']=np.log2(c.loc[ids[1],m.index]/lib[m.index]*1e6+1)
m['depth']=np.log2(lib[m.index]);m['det']=det[m.index]
def fit(d,qc):
    X=np.column_stack([np.ones(len(d)),pd.get_dummies(d[['donor','region']],drop_first=True,dtype=float)])
    if qc:
        q=d[['depth','det']].to_numpy()
        X=np.column_stack([X,(q-q.mean(0))/np.where(q.std(0)>0,q.std(0),1)])
    Y=d[['x','y']].to_numpy()
    R=Y-X@np.linalg.lstsq(X,Y,rcond=None)[0]
    return np.corrcoef(R.T)[0,1],np.linalg.matrix_rank(X)
rows=[]
for qc in [False,True]:
    v={s:fit(m[m.stimulus==s],qc) for s in ['LPS','IFNy']}
    rows.append(dict(model='QC' if qc else 'baseline',n_pairs=m.pair.nunique(),n_prefixes=m.donor.nunique(),r_LPS=v['LPS'][0],r_IFNy=v['IFNy'][0],difference=v['LPS'][0]-v['IFNy'][0],rank_LPS=v['LPS'][1],rank_IFNy=v['IFNy'][1]))
pd.DataFrame(rows).to_csv('gpr18_matched_qc_results.csv',index=False)
