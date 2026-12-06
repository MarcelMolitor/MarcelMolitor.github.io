#!/usr/bin/env python3
"""GSE173337 GPR18-NLRC5 slope interaction audit.

Tests whether the within-genotype-by-treatment-cell association differs by CB2
genotype or treatment. Models include genotype-by-treatment cell intercepts.
The genotype interaction compares one common GPR18 slope with WT and CB2-/-
slopes. Sensitivity models additionally adjust for GO:0034340 or a compact
six-gene IFN proxy, optionally also GPR65. Exploratory, not causal inference.
"""
from pathlib import Path
import numpy as np,pandas as pd,statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
P=Path(__file__).resolve().parent
CORE=["Irf7","Isg15","Ifit1","Ifit3","Mx1","Oas1a"]
def main():
 n=pd.read_csv(P/"GSE173337_norm_count.txt.gz",sep="\t").set_index("GENEID")
 c=pd.read_csv(P/"GSE173337_batch_corrected.txt.gz",index_col=0)
 m=pd.read_csv(P/"GSE173337_sample_manifest.csv",dtype={"matrix_id":str})
 go=pd.read_csv(P/"MOLITOR_GO0034340.csv"); cols=m.matrix_id.tolist()
 ids={}
 for s in ["Gpr18","Nlrc5","Gpr65"]+CORE:
  ix=n.index[(n.SYMBOL==s)&(n.GENETYPE=="protein_coding")]
  if len(ix)!=1: raise ValueError(f"Expected unique mapping for {s}")
  ids[s]=ix[0]
 broad=go.loc[~go.SYMBOL.isin(["Nlrc5","Gpr18","Gpr65"]),"GENEID"].tolist()
 m=m.copy(); m["cell"]=m.genotype.astype(str)+"_"+m.agent.astype(str)
 base_rows=[]; adj_rows=[]
 for label,Y in [("corrected",c[cols]),("lognorm",np.log2(n[cols]+1))]:
  a=Y.loc[ids["Gpr18"]].to_numpy(float).copy(); b=Y.loc[ids["Nlrc5"]].to_numpy(float).copy()
  for ix in m.groupby("cell").indices.values(): a[ix]-=a[ix].mean(); b[ix]-=b[ix].mean()
  dummies=pd.get_dummies(m["cell"],drop_first=True,dtype=float).to_numpy()
  base=np.column_stack([np.ones(len(m)),dummies,a]); fit0=sm.OLS(b,base).fit()
  trt=pd.get_dummies(m["agent"],drop_first=True,dtype=float).to_numpy()
  for test,extra in [("slope_by_treatment",a[:,None]*trt),("slope_by_8_cells",a[:,None]*dummies)]:
   fit=sm.OLS(b,np.column_stack([base,extra])).fit(); F,p,_=fit.compare_f_test(fit0)
   base_rows.append([label,test,np.nan,np.nan,F,p,fit.df_resid,np.nan,np.nan])
  ko=(m.genotype!="WT").astype(float).to_numpy()
  fit=sm.OLS(b,np.column_stack([base,a*ko])).fit(); F,p,_=fit.compare_f_test(fit0)
  base_rows.append([label,"slope_by_genotype",fit.params[-2],fit.params[-1],F,p,fit.df_resid,fit.conf_int()[-1,0],fit.conf_int()[-1,1]])
  core_ids=[ids[s] for s in CORE]
  needed=list(dict.fromkeys(broad+[ids["Gpr18"],ids["Nlrc5"],ids["Gpr65"]]+core_ids))
  z=Y.loc[needed].to_numpy(float).copy()
  for ix in m.groupby("cell").indices.values(): z[:,ix]-=z[:,ix].mean(axis=1,keepdims=True)
  z/=z.std(axis=1,ddof=0)[:,None]; look={g:z[i] for i,g in enumerate(needed)}
  a,b,g65=[look[ids[s]] for s in ["Gpr18","Nlrc5","Gpr65"]]
  broadp=np.vstack([look[g] for g in broad]).mean(axis=0); corep=np.vstack([look[g] for g in core_ids]).mean(axis=0)
  cellbase=np.column_stack([np.ones(len(m)),dummies])
  for pname,proxy in [("GO77",broadp),("IFN6",corep)]:
   for use65 in [False,True]:
    covs=[a,proxy]+([g65] if use65 else [])
    x0=np.column_stack([cellbase]+covs); x1=np.column_stack([cellbase]+covs+[a*ko])
    f0=sm.OLS(b,x0).fit(); f1=sm.OLS(b,x1).fit(); F,p,_=f1.compare_f_test(f0)
    adj_rows.append([label,pname,use65,f1.params[8],f1.params[-1],F,p,f1.df_resid,f1.conf_int()[-1,0],f1.conf_int()[-1,1]])
 base_df=pd.DataFrame(base_rows,columns=["matrix","test","WT_slope","KO_minus_WT_slope","F","p","df_resid","interaction_ci_low","interaction_ci_high"])
 base_df["q_bh_6"]=multipletests(base_df.p,method="fdr_bh")[1]
 adj_df=pd.DataFrame(adj_rows,columns=["matrix","proxy","control_GPR65","WT_slope","KO_minus_WT_slope","F","p","df_resid","interaction_ci_low","interaction_ci_high"])
 adj_df["q_bh_8"]=multipletests(adj_df.p,method="fdr_bh")[1]
 base_df.to_csv(P/"MOLITOR_GSE173337_GPR18_NLRC5_interactions.csv",index=False)
 adj_df.to_csv(P/"MOLITOR_GSE173337_GPR18_NLRC5_IFN_adjusted_interactions.csv",index=False)
 print(base_df.to_string(index=False)); print(adj_df.to_string(index=False))
if __name__=="__main__": main()
