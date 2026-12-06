#!/usr/bin/env python3
"""GSE173337 GPR18-NLRC5 type-II-IFN proxy sensitivity.
Source: MSigDB mouse GOBP_RESPONSE_TO_TYPE_II_INTERFERON (GO:0034341).
Input symbol list is from the MSigDB downloadable GRP file. The 148-symbol
set is mapped to the supplied matrix; exclude Gpr18/Nlrc5/Gpr65 from score.
"""
from pathlib import Path
import numpy as np,pandas as pd
from scipy.stats import pearsonr
from statsmodels.stats.multitest import multipletests
P=Path(__file__).resolve().parent
MHC=["B2m","H2-K1","H2-D1","Tap1","Tap2","Tapbp","Psmb8","Psmb9","Psmb10","Erap1"]
def main():
 n=pd.read_csv(P/"GSE173337_norm_count.txt.gz",sep="\t").set_index("GENEID")
 c=pd.read_csv(P/"GSE173337_batch_corrected.txt.gz",index_col=0)
 m=pd.read_csv(P/"GSE173337_sample_manifest.csv",dtype={"matrix_id":str}); cols=m.matrix_id.tolist()
 src=[s.strip() for s in (P/"MOLITOR_GO0034341_symbols.txt").read_text().splitlines() if s.strip()]
 if len(src)!=148 or len(set(src))!=148: raise ValueError("Expected 148 unique GO:0034341 symbols")
 sym2ids={}
 for gid,row in n[["SYMBOL","GENETYPE"]].iterrows():
  if row.GENETYPE=="protein_coding" and pd.notna(row.SYMBOL): sym2ids.setdefault(row.SYMBOL,[]).append(gid)
 unique={s:sym2ids[s][0] for s in src if len(sym2ids.get(s,[]))==1}
 allmap={s:ids[0] for s,ids in sym2ids.items() if len(ids)==1}
 excluded={"Nlrc5","Gpr18","Gpr65"}
 type2=[s for s in unique if s not in excluded]
 go1=pd.read_csv(P/"MOLITOR_GO0034340.csv")
 type1=[s for s in go1.SYMBOL if s not in excluded]
 if len(type1)!=77 or len(type2)!=136: raise ValueError(f"Unexpected proxy sizes: typeI={len(type1)}, typeII={len(type2)}")
 mapdf=pd.DataFrame({"SYMBOL":src,"available_in_matrix":[s in unique for s in src],"GENEID":[unique.get(s,"") for s in src]})
 mapdf.to_csv(P/"MOLITOR_GO0034341_mapping.csv",index=False)
 overlap=sorted(set(src)&set(go1.SYMBOL))
 genes=list(dict.fromkeys([allmap[s] for s in type2]+[allmap[s] for s in type1]+[allmap[s] for s in MHC+["Gpr18","Nlrc5","Gpr65"]]))
 cell=m.genotype.astype(str)+"_"+m.agent.astype(str); main=[]; loo=[]
 for matrix,Y in [("corrected",c[cols]),("lognorm",np.log2(n[cols]+1))]:
  z=Y.loc[genes].to_numpy(float).copy()
  for ix in m.groupby(["genotype","agent"]).indices.values(): z[:,ix]-=z[:,ix].mean(axis=1,keepdims=True)
  sd=z.std(axis=1,ddof=0)
  if np.any(sd==0): raise ValueError("Zero-variance gene")
  z/=sd[:,None]; L={g:z[i] for i,g in enumerate(genes)}
  def get(s): return L[allmap[s]]
  x,y,g65=[get(s) for s in ["Gpr18","Nlrc5","Gpr65"]]
  s1=np.vstack([get(s) for s in type1]).mean(axis=0)
  s2=np.vstack([get(s) for s in type2]).mean(axis=0)
  mhc=np.vstack([get(s) for s in MHC]).mean(axis=0)
  D=pd.get_dummies(cell,drop_first=True,dtype=float).to_numpy()
  def calc(keep,covs):
   xx=x[keep]; yy=y[keep]; DD=D[keep]; CC=[v[keep] for v in covs]
   X=np.column_stack([np.ones(len(xx)),DD]+CC); rank=np.linalg.matrix_rank(X)
   rx=xx-X@np.linalg.lstsq(X,xx,rcond=None)[0]; ry=yy-X@np.linalg.lstsq(X,yy,rcond=None)[0]
   r,p=pearsonr(rx,ry); return float(r),float(p),int(len(xx)-rank-1)
  models=[("cell_only",[]),("typeI_77",[s1]),("typeII_136",[s2]),("typeI_typeII",[s1,s2]),("typeII_GPR65",[s2,g65]),("typeI_typeII_GPR65",[s1,s2,g65]),("typeII_MHC10_GPR65",[s2,mhc,g65]),("typeI_typeII_MHC10",[s1,s2,mhc]),("typeI_typeII_MHC10_GPR65",[s1,s2,mhc,g65])]
  for name,covs in models:
   r,p,df=calc(np.ones(len(x),bool),covs); main.append([matrix,name,r,p,df])
   if name in ["typeII_GPR65","typeI_typeII_MHC10_GPR65"]:
    vals=[]
    for j in range(len(x)):
     keep=np.ones(len(x),bool);keep[j]=False;vals.append(calc(keep,covs)[0])
    loo.append([matrix,name,min(vals),max(vals),sum(v>0 for v in vals)])
 out=pd.DataFrame(main,columns=["matrix","model","partial_r","p","df"]);out["q_bh_18"]=multipletests(out.p,method="fdr_bh")[1]
 out.to_csv(P/"MOLITOR_GPR18_NLRC5_IFNG_proxy_sensitivity.csv",index=False)
 pd.DataFrame(loo,columns=["matrix","model","loo_min","loo_max","positive_count"]).to_csv(P/"MOLITOR_GPR18_NLRC5_IFNG_proxy_LOO.csv",index=False)
 print("GO:0034341 source genes:",len(src),"mapped:",len(unique),"proxy genes after exclusions:",len(type2))
 print("Overlap with GO:0034340:",len(overlap),"(includes NLRC5; excluded from both scores)")
 print("Type-I/type-II score correlations:")
 print(out.to_string(index=False))
if __name__=="__main__": main()
