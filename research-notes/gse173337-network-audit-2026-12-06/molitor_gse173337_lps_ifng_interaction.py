#!/usr/bin/env python3
"""GSE173337 LPS/IFN-gamma genotype x treatment interaction audit.
Caution: strain background is confounded with genotype in the manifest.
The subset is unbalanced (WT untreated n=6; other groups n=3).
"""
from pathlib import Path
import numpy as np,pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.multitest import multipletests
P=Path(__file__).resolve().parent
GENES=["Gpr18","Nlrc5","Stat1","Irf1","Ciita","Gbp2","Gbp4","Gbp5","Ifngr1","Ifngr2","Jak1","Jak2","Irf8","Tyk2","Gpr65"]
def main():
 n=pd.read_csv(P/"GSE173337_norm_count.txt.gz",sep="\t").set_index("GENEID")
 c=pd.read_csv(P/"GSE173337_batch_corrected.txt.gz",index_col=0)
 m=pd.read_csv(P/"GSE173337_sample_manifest.csv",dtype={"matrix_id":str})
 ids={}
 for gid,row in n[["SYMBOL","GENETYPE"]].iterrows():
  if row.GENETYPE=="protein_coding" and pd.notna(row.SYMBOL): ids.setdefault(row.SYMBOL,[]).append(gid)
 ids={s:v[0] for s,v in ids.items() if len(v)==1}
 sub=m[m.agent.isin(["none","LPS_IFNg"])].copy()
 sub["stim"]=(sub.agent=="LPS_IFNg").astype(int)
 sub["ko"]=(sub.genotype!="WT").astype(int)
 print("Group sizes:\n",sub.groupby(["genotype","agent"]).size())
 out=[]
 for matrix,Y in [("lognorm",np.log2(n[m.matrix_id.tolist()]+1)),("corrected",c[m.matrix_id.tolist()])]:
  for s in GENES:
   d=sub.copy(); d["expression"]=Y.loc[ids[s],d.matrix_id.tolist()].to_numpy(float)
   fit=smf.ols("expression ~ stim * ko",data=d).fit()
   wt0=d[(d.genotype=="WT")&(d.agent=="none")].expression
   wt1=d[(d.genotype=="WT")&(d.agent=="LPS_IFNg")].expression
   ko0=d[(d.genotype!="WT")&(d.agent=="none")].expression
   ko1=d[(d.genotype!="WT")&(d.agent=="LPS_IFNg")].expression
   out.append([matrix,s,len(wt0),len(wt1),len(ko0),len(ko1),wt1.mean()-wt0.mean(),ko1.mean()-ko0.mean(),fit.params["stim:ko"],fit.pvalues["stim:ko"],fit.conf_int().loc["stim:ko",0],fit.conf_int().loc["stim:ko",1]])
 r=pd.DataFrame(out,columns=["matrix","gene","WT_unstim_n","WT_LPS_IFNg_n","KO_unstim_n","KO_LPS_IFNg_n","WT_response","KO_response","interaction_KO_minus_WT","p","ci_low","ci_high"])
 r["q_bh_30"]=multipletests(r.p,method="fdr_bh")[1]
 r.to_csv(P/"MOLITOR_GSE173337_LPS_IFNG_interactions.csv",index=False)
 print(r.to_string(index=False))
if __name__=="__main__": main()
