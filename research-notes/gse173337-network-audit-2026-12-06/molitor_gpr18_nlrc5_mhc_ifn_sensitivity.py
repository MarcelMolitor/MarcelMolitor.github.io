#!/usr/bin/env python3
"""GSE173337 GPR18-NLRC5 joint type-I-IFN and MHC-I module sensitivity.
Exploratory secondary analysis; 27 samples, eight genotype-by-agent cells.
The 77-gene GO:0034340 proxy excludes NLRC5/GPR18/GPR65. The separate
10-gene MHC-I module excludes NLRC5 and has no overlap with that GO proxy.
Writes 12-model results, module correlations, and leave-one-MHC-gene-out tests.
"""
from pathlib import Path
import numpy as np,pandas as pd
from scipy.stats import pearsonr
from statsmodels.stats.multitest import multipletests
P=Path(__file__).resolve().parent
MHC=["B2m","H2-K1","H2-D1","Tap1","Tap2","Tapbp","Psmb8","Psmb9","Psmb10","Erap1"]
CORE=["Irf7","Isg15","Ifit1","Ifit3","Mx1","Oas1a"]
def main():
 n=pd.read_csv(P/"GSE173337_norm_count.txt.gz",sep="\t").set_index("GENEID")
 c=pd.read_csv(P/"GSE173337_batch_corrected.txt.gz",index_col=0)
 m=pd.read_csv(P/"GSE173337_sample_manifest.csv",dtype={"matrix_id":str})
 go=pd.read_csv(P/"MOLITOR_GO0034340.csv"); cols=m.matrix_id.tolist()
 if len(m)!=27: raise ValueError("Expected 27 samples")
 sym2id={}
 for gid,row in n[["SYMBOL","GENETYPE"]].iterrows():
  if row.GENETYPE=="protein_coding" and pd.notna(row.SYMBOL): sym2id.setdefault(row.SYMBOL,[]).append(gid)
 def gid(s):
  if len(sym2id.get(s,[]))!=1: raise ValueError(f"Expected unique protein-coding mapping for {s}")
  return sym2id[s][0]
 broad=[g for g,s in zip(go.GENEID,go.SYMBOL) if s not in ["Nlrc5","Gpr18","Gpr65"]]
 if len(go)!=78 or len(broad)!=77: raise ValueError("Unexpected GO:0034340 gene-set size")
 if set(MHC)&set(go.SYMBOL): raise ValueError("MHC module overlaps GO proxy unexpectedly")
 targets=["Gpr18","Nlrc5","Gpr65"]+MHC+CORE
 genes=list(dict.fromkeys(broad+[gid(s) for s in targets]))
 cell=m.genotype.astype(str)+"_"+m.agent.astype(str)
 main=[]; drivers=[]; loo=[]
 for matrix,Y in [("corrected",c[cols]),("lognorm",np.log2(n[cols]+1))]:
  z=Y.loc[genes].to_numpy(float).copy()
  for ix in m.groupby(["genotype","agent"]).indices.values(): z[:,ix]-=z[:,ix].mean(axis=1,keepdims=True)
  sd=z.std(axis=1,ddof=0)
  if np.any(sd==0): raise ValueError("Zero-variance gene after within-cell centering")
  z/=sd[:,None]; L={g:z[i] for i,g in enumerate(genes)}
  x,y,g65=[L[gid(s)] for s in ["Gpr18","Nlrc5","Gpr65"]]
  ifn=np.vstack([L[g] for g in broad]).mean(axis=0)
  mhc=np.vstack([L[gid(s)] for s in MHC]).mean(axis=0)
  core=np.vstack([L[gid(s)] for s in CORE]).mean(axis=0)
  D=pd.get_dummies(cell,drop_first=True,dtype=float).to_numpy()
  def partial(xx,yy,covs):
   X=np.column_stack([np.ones(len(xx)),D]+[v for v in covs])
   rank=np.linalg.matrix_rank(X)
   rx=xx-X@np.linalg.lstsq(X,xx,rcond=None)[0]
   ry=yy-X@np.linalg.lstsq(X,yy,rcond=None)[0]
   r,p=pearsonr(rx,ry); df=len(xx)-rank-1
   return float(r),float(p),int(df)
  models=[("cell_only",[]),("IFN77",[ifn]),("MHC10",[mhc]),("IFN77_MHC10",[ifn,mhc]),("IFN77_MHC10_GPR65",[ifn,mhc,g65]),("coreIFN6_MHC10_GPR65",[core,mhc,g65])]
  for name,covs in models:
   r,p,df=partial(x,y,covs); main.append([matrix,name,r,p,df])
  for name,v in [("MHC10",mhc),("IFN77",ifn),("coreIFN6",core)]:
   for target,xx in [("GPR18",x),("NLRC5",y)]:
    r,p=pearsonr(xx,v); drivers.append([matrix,target,name,float(r),float(p)])
  for s in MHC:
   r,p=pearsonr(x,L[gid(s)]); drivers.append([matrix,"GPR18",s,float(r),float(p)])
  for omit in ["none"]+MHC:
   members=[s for s in MHC if s!=omit] if omit!="none" else MHC
   score=np.vstack([L[gid(s)] for s in members]).mean(axis=0)
   for name,covs in [("MHC_only",[score]),("IFN77_MHC",[ifn,score]),("IFN77_MHC_GPR65",[ifn,score,g65])]:
    r,p,df=partial(x,y,covs); loo.append([matrix,omit,name,r,p,df])
 a=pd.DataFrame(main,columns=["matrix","model","partial_r","p","df"])
 a["q_bh_12"]=multipletests(a.p,method="fdr_bh")[1]
 a.to_csv(P/"MOLITOR_GPR18_NLRC5_MHC_IFN_module_sensitivity.csv",index=False)
 pd.DataFrame(drivers,columns=["matrix","target","module_or_gene","r","p"]).to_csv(P/"MOLITOR_GPR18_MHC_IFN_module_drivers.csv",index=False)
 pd.DataFrame(loo,columns=["matrix","omitted_MHC_gene","model","partial_r","p","df"]).to_csv(P/"MOLITOR_GPR18_MHC_module_LOO.csv",index=False)
 print(a.to_string(index=False))
if __name__=="__main__": main()
