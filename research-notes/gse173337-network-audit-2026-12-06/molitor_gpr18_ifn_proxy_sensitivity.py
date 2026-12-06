#!/usr/bin/env python3
"""GSE173337 GPR18-NLRC5 interferon-proxy sensitivity audit.
Inputs: GSE173337_norm_count.txt.gz, GSE173337_batch_corrected.txt.gz,
GSE173337_sample_manifest.csv, MOLITOR_GO0034340.csv.
The broad proxy is the GO:0034340 78-gene source list excluding NLRC5
(77 genes). The compact panel is IRF7, ISG15, IFIT1, IFIT3, MX1, OAS1A.
The compact panel is nested within the broad list, not independent.
Within-cell centering, gene-wise standardization, partial correlations,
BH across eight tests, leave-one-sample-out and leave-one-gene-out checks.
Exploratory secondary analysis; not causal inference.
"""
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import t
from statsmodels.stats.multitest import multipletests
P=Path(__file__).resolve().parent
CORE=["Irf7","Isg15","Ifit1","Ifit3","Mx1","Oas1a"]
TARGETS=["Gpr18","Nlrc5","Gpr65"]
def main():
 n=pd.read_csv(P/"GSE173337_norm_count.txt.gz",sep="\t").set_index("GENEID")
 c=pd.read_csv(P/"GSE173337_batch_corrected.txt.gz",index_col=0)
 m=pd.read_csv(P/"GSE173337_sample_manifest.csv",dtype={"matrix_id":str})
 go=pd.read_csv(P/"MOLITOR_GO0034340.csv"); cols=m.matrix_id.tolist()
 ids={}
 for s in TARGETS+CORE:
  ix=n.index[(n.SYMBOL==s)&(n.GENETYPE=="protein_coding")]
  if len(ix)!=1: raise ValueError(f"Expected unique mapping for {s}")
  ids[s]=ix[0]
 broad=go.loc[~go.SYMBOL.isin(["Nlrc5","Gpr18","Gpr65"]),"GENEID"].tolist()
 if len(go)!=78 or len(broad)!=77 or len(set(broad))!=77: raise ValueError("Unexpected GO gene set")
 out=[]; loo=[]; ab=[]; driver=go[["GENEID","SYMBOL"]].copy()
 for label,Y in [("corrected",c[cols]),("lognorm",np.log2(n[cols]+1))]:
  needed=list(dict.fromkeys(broad+[ids[s] for s in TARGETS+CORE]))
  z=Y.loc[needed].to_numpy(float).copy()
  for ix in m.groupby(["genotype","agent"]).indices.values(): z[:,ix]-=z[:,ix].mean(axis=1,keepdims=True)
  z/=z.std(axis=1,ddof=0)[:,None]; lookup={g:z[i] for i,g in enumerate(needed)}
  a,b,g65=[lookup[ids[s]] for s in TARGETS]
  bp=np.vstack([lookup[g] for g in broad]).mean(axis=0)
  cp=np.vstack([lookup[ids[s]] for s in CORE]).mean(axis=0)
  for sym in go.SYMBOL:
   gid=go.loc[go.SYMBOL.eq(sym),"GENEID"].iloc[0]
   driver.loc[driver.SYMBOL.eq(sym),label+"_r"]=np.corrcoef(lookup[gid],a)[0,1]
  def calc(av,bv,covs):
   D=np.column_stack(covs); rank=np.linalg.matrix_rank(D)
   ar=av-D@np.linalg.lstsq(D,av,rcond=None)[0]; br=bv-D@np.linalg.lstsq(D,bv,rcond=None)[0]
   r=float(np.corrcoef(ar,br)[0,1]); df=len(av)-8-rank-1
   p=float(2*t.sf(abs(r)*np.sqrt(df/(1-r*r)),df))
   return r,p,df
  for pname,proxy in [("GO0034340_77",bp),("core_IFN_6",cp)]:
   for adj,covs in [("proxy_only",[proxy]),("+GPR65",[proxy,g65])]:
    r,p,df=calc(a,b,covs); out.append([label,pname,adj,r,p,df,np.corrcoef(proxy,a)[0,1],np.corrcoef(proxy,b)[0,1]])
    vals=[]
    for omit in range(len(cols)):
     keep=np.arange(len(cols))!=omit; sub=[proxy[keep],g65[keep]] if adj=="+GPR65" else [proxy[keep]]
     vals.append(calc(a[keep],b[keep],sub)[0])
    loo.append([label,pname,adj,min(vals),max(vals),float(np.mean(vals)),sum(v>0 for v in vals)])
  for omitted in ["none"]+CORE:
   members=[s for s in CORE if s!=omitted] if omitted!="none" else CORE
   proxy=np.vstack([lookup[ids[s]] for s in members]).mean(axis=0)
   for adj,covs in [("proxy_only",[proxy]),("+GPR65",[proxy,g65])]:
    r,p,df=calc(a,b,covs); ab.append([label,omitted,adj,r,p,df])
 res=pd.DataFrame(out,columns=["matrix","proxy","adjustment","partial_r","p","df","proxy_GPR18_r","proxy_NLRC5_r"])
 res["q_bh_8"]=multipletests(res.p,method="fdr_bh")[1]
 res.to_csv(P/"MOLITOR_GPR18_IFN_proxy_sensitivity.csv",index=False)
 pd.DataFrame(loo,columns=["matrix","proxy","adjustment","loo_min","loo_max","loo_mean","positive_count"]).to_csv(P/"MOLITOR_GPR18_IFN_proxy_LOO.csv",index=False)
 pd.DataFrame(ab,columns=["matrix","gene_omitted","adjustment","partial_r","p","df"]).to_csv(P/"MOLITOR_GPR18_IFN6_gene_ablation.csv",index=False)
 driver["mean_r"]=(driver.corrected_r+driver.lognorm_r)/2
 driver.sort_values("mean_r",ascending=False).to_csv(P/"MOLITOR_GPR18_IFN_gene_drivers.csv",index=False)
 print(res.to_string(index=False))
if __name__=="__main__": main()
