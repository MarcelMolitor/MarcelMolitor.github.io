import pandas as pd,numpy as np
from pathlib import Path
from scipy.stats import t
from statsmodels.stats.multitest import multipletests
p=Path(__file__).parent
n=pd.read_csv(p/'GSE173337_norm_count.txt.gz',sep='\t').set_index('GENEID'); x=pd.read_csv(p/'GSE173337_batch_corrected.txt.gz',index_col=0)
assert n.index.is_unique and x.index.is_unique and set(n.index)==set(x.index)
groups=[['2054','2055','2056'],['3018','3019','3020'],['2057','2058','2059'],['3021','3022','3023']]; w=np.array([1,-1,-1,1]); cols=sum(groups,[])
r=n[['SYMBOL','GENETYPE']].copy()
for name,y in [('corrected',x.loc[n.index,cols]),('lognorm',np.log2(n[cols]+1))]:
 a=y.to_numpy().reshape(-1,4,3); effect=a.mean(2)@w; v=a.var(2,ddof=1)/3; se=np.sqrt(v.sum(1)); df=v.sum(1)**2/np.sum(v*v/2,axis=1); pv=2*t.sf(abs(effect/se),df); valid=np.isfinite(pv); q=np.full(len(pv),np.nan); q[valid]=multipletests(pv[valid],method='fdr_bh')[1]; r[name+'_effect']=effect;r[name+'_p']=pv;r[name+'_q']=q;r[name+'_abs_rank']=pd.Series(abs(effect),index=r.index).rank(ascending=False,method='min').astype(int)
r.to_csv(p/'MOLITOR_GSE173337_genomewide.csv'); print('rows',len(r)); print(r[['corrected_q','lognorm_q']].lt(.05).sum()); print(r[r.SYMBOL.isin(['Npc2','Lipa','Gpr55','Lamp2','Ctsb','Lamp1','Naaa','Faah','Abhd4','Ctsd'])].to_string(index=False)); print('both',((r.corrected_q<.05)&(r.lognorm_q<.05)).sum())
