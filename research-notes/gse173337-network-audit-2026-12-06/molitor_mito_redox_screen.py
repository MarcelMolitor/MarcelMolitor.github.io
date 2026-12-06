import pandas as pd,numpy as np
from pathlib import Path
p=Path(__file__).parent
r=pd.read_csv(p/'MOLITOR_GSE173337_genomewide.csv')
x=pd.read_csv(p/'GSE173337_batch_corrected.txt.gz',index_col=0)
n=pd.read_csv(p/'GSE173337_norm_count.txt.gz',sep='\t').set_index('GENEID')
genes=['Sod2','Sod1','Cat','Gpx4','Gpx1','Prdx3','Prdx5','Txn2','Txnrd2','Nfe2l2','Keap1','Hmox1','Ndufs1','Sdha','Uqcrc2','Cox4i1','Atp5f1a']
cols=['2054','2055','2056','3018','3019','3020','2057','2058','2059','3021','3022','3023']; w=np.array([1,-1,-1,1])
z=r[r.GENETYPE.eq('protein_coding') & r.SYMBOL.isin(genes)].copy();assert z.SYMBOL.is_unique
for name,m in [('corrected',x),('lognorm',np.log2(n[cols]+1))]:
 a=m.loc[z.GENEID,cols].to_numpy(); z[name+'_recomputed']=a.reshape(-1,4,3).mean(2)@w
 assert np.allclose(z[name+'_recomputed'],z[name+'_effect'])
print('missing',set(genes)-set(z.SYMBOL));print(z[['SYMBOL','corrected_effect','lognorm_effect','corrected_q','lognorm_q']].round(5).to_string(index=False));print('both',z[(z.corrected_q<.05)&(z.lognorm_q<.05)].SYMBOL.tolist());z.to_csv(p/'MOLITOR_mito_redox_screen.csv',index=False)
