#!/usr/bin/env python3
"""GSE173337 single-gene IFN sensitivity of GPR18-NLRC5 partial correlation.

For each candidate, remove it from the IFN proxy score(s) before adding it as
an individual covariate. This avoids direct double-counting. All expression
is centered within the eight genotype-by-agent cells and gene-standardized.
"""
from pathlib import Path
import numpy as np,pandas as pd
from scipy.stats import pearsonr
from statsmodels.stats.multitest import multipletests
P=Path(__file__).resolve().parent
CAND=["Stat1","Irf1","Ciita","Gbp2","Gbp4","Gbp5","Ifngr1","Ifngr2","Jak1","Jak2","Irf8","Tyk2"]
MHC=["B2m","H2-K1","H2-D1","Tap1","Tap2","Tapbp","Psmb8","Psmb9","Psmb10","Erap1"]
def main():
 n=pd.read_csv(P/"GSE173337_norm_count.txt.gz",sep="\t").set_index("GENEID")
 corr=pd.read_csv(P/"GSE173337_batch_corrected.txt.gz",index_col=0)
 m=pd.read_csv(P/"GSE173337_sample_manifest.csv",dtype={"matrix_id":str})
 go1=pd.read_csv(P/"MOLITOR_GO0034340.csv")
 go2=pd.read_csv(P/"MOLITOR_GO0034341_mapping.csv")
 symids={}
 for gid,row in n[["SYMBOL","GENETYPE"]].iterrows():
  if row.GENETYPE=="protein_coding" and pd.notna(row.SYMBOL): symids.setdefault(row.SYMBOL,[]).append(gid)
 unique={s:v[0] for s,v in symids.items() if len(v)==1}
 if any(s not in unique for s in ["Gpr18","Nlrc5","Gpr65"]+MHC+CAND): raise ValueError("Required symbol not uniquely mapped")
 type1=[s for s in go1.SYMBOL if s not in ["Nlrc5","Gpr18","Gpr65"]]
 type2=[s for s in go2.loc[go2.available_in_matrix,"SYMBOL"] if s not in ["Nlrc5","Gpr18","Gpr65"]]
 genes=list(dict.fromkeys(type1+type2+MHC+CAND+["Gpr18","Nlrc5","Gpr65"]))
 cell=m.genotype.astype(str)+"_"+m.agent.astype(str)
 D=pd.get_dummies(cell,drop_first=True,dtype=float).to_numpy()
 results=[]; loo=[]
 for matrix,Y in [("corrected",corr[m.matrix_id.tolist()]),("lognorm",np.log2(n[m.matrix_id.tolist()]+1))]:
  Z=Y.loc[[unique[s] for s in genes]].to_numpy(float).copy()
  for ix in m.groupby(["genotype","agent"]).indices.values(): Z[:,ix]-=Z[:,ix].mean(axis=1,keepdims=True)
  sd=Z.std(axis=1,ddof=0)
  if np.any(sd==0): raise ValueError("Zero-variance gene")
  Z/=sd[:,None]; L={s:Z[i] for i,s in enumerate(genes)}
  def score(ss): return np.vstack([L[s] for s in ss]).mean(axis=0)
  x,y,g65=[L[s] for s in ["Gpr18","Nlrc5","Gpr65"]]
  s1,s2,sm=score(type1),score(type2),score(MHC)
  def part(covs):
   X=np.column_stack([np.ones(len(x)),D]+covs)
   rx=x-X@np.linalg.lstsq(X,x,rcond=None)[0]; ry=y-X@np.linalg.lstsq(X,y,rcond=None)[0]
   r,p=pearsonr(rx,ry); return float(r),float(p),int(len(x)-np.linalg.matrix_rank(X)-1)
  base=part([s1,s2,sm,g65]); print(matrix,"baseline",base)
  for s in CAND:
   a=[g for g in type1 if g!=s]; b=[g for g in type2 if g!=s]
   rr=part([score(a),score(b),sm,g65,L[s]])
   results.append([matrix,s,s in type1,s in type2,*rr])
  for name,mod in [("IFNI",type1),("IFNII",type2)]:
   for s in mod:
    left=[g for g in mod if g!=s]
    cov=[score(left),s2,sm,g65] if name=="IFNI" else [s1,score(left),sm,g65]
    loo.append([matrix,name,s,*part(cov)])
 out=pd.DataFrame(results,columns=["matrix","candidate","in_typeI","in_typeII","partial_r","p","df"])
 out["q_bh_24"]=multipletests(out.p,method="fdr_bh")[1]
 out.to_csv(P/"MOLITOR_GPR18_IFNG_single_gene_sensitivity.csv",index=False)
 pd.DataFrame(loo,columns=["matrix","module","omitted_gene","partial_r","p","df"]).to_csv(P/"MOLITOR_GPR18_IFNG_proxy_gene_LOO.csv",index=False)
 print(out.to_string(index=False))
if __name__=="__main__": main()
