import argparse, gzip, tarfile, hashlib, json, platform
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
import scipy
SOURCE="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE250nnn/GSE250616/suppl/GSE250616_RAW.tar"
GENES={"CNR2":"ENSG00000188822","GPR18":"ENSG00000125245","NPC2":"ENSG00000119655","TNF":"ENSG00000232810","NLRP3":"ENSG00000162711","ISG15":"ENSG00000187608","USP18":"ENSG00000184979","ABHD12":"ENSG00000100997","GPR55":"ENSG00000135898"}
PAIRS={"ND410":("MDM","GSM7982924","GSM7982923"),"ND607":("MDM","GSM7982927","GSM7982926"),"WT10":("iMg","GSM7982932","GSM7982931"),"WT14":("iMg","GSM7982935","GSM7982934")}
def bh(p):
    p=np.asarray(p); idx=np.argsort(p); q=np.empty(len(p)); q[idx]=np.minimum.accumulate((p[idx]*len(p)/np.arange(1,len(p)+1))[::-1])[::-1].clip(0,1);return q
def main(path):
    wanted=[s for a in PAIRS.values() for s in a[1:]]
    series={}; files={}
    with tarfile.open(path) as tf:
        for m in tf:
            sid=m.name.split("_")[0]
            if sid not in wanted:continue
            if sid in series:raise ValueError("duplicate sample "+sid)
            with gzip.GzipFile(fileobj=tf.extractfile(m)) as z:
                df=pd.read_csv(z,sep="\t",comment="#")
            assert df.columns[0]=="Geneid" and len(df.columns)==7
            counts=pd.to_numeric(df.iloc[:,-1],errors="raise")
            assert (counts>=0).all() and (counts%1==0).all() and not df.Geneid.duplicated().any()
            series[sid]=pd.Series(counts.values,index=df.Geneid);files[sid]=m.name
    assert set(series)==set(wanted)
    raw=pd.DataFrame({s:series[s] for s in wanted})
    assert not raw.isna().any().any()
    assert set(GENES.values())<=set(raw.index)
    # Median-ratio factors computed only on genes positive in every selected library.
    pos=raw[(raw>0).all(axis=1)]
    geom=np.exp(np.log(pos).mean(axis=1))
    sf=pos.div(geom,axis=0).median(axis=0)
    sf=sf/np.exp(np.log(sf).mean())
    norm=raw/sf
    cpm=raw.div(raw.sum(axis=0),axis=1)*1e6
    results=[]
    for symbol,gene in GENES.items():
        def changes(x,pseudo):
            l=np.log2(x.loc[gene]+pseudo)
            return {donor:float(l[t]-l[v]) for donor,(_,v,t) in PAIRS.items()}
        d=changes(norm,.5); d1=changes(norm,1); dc=changes(cpm,.5)
        mdm=[d[x] for x in ["ND410","ND607"]]; img=[d[x] for x in ["WT10","WT14"]]
        effect=float(np.mean(img)-np.mean(mdm))
        eligible=int((raw.loc[gene]>=10).sum())>=4
        sp=float(np.sqrt((np.var(mdm,ddof=1)+np.var(img,ddof=1))/2))
        se=sp # n=2 per group
        p=float(2*stats.t.sf(abs(effect/se),2)) if eligible and se>0 else None
        ci=[effect-stats.t.ppf(.975,2)*se,effect+stats.t.ppf(.975,2)*se] if p is not None else None
        def interaction(x):return float((x["WT10"]+x["WT14"]-x["ND410"]-x["ND607"])/2)
        results.append(dict(gene=symbol,ensembl=gene,raw_counts={s:int(raw.at[gene,s]) for s in wanted},paired_changes=d,mdm_mean=float(np.mean(mdm)),img_mean=float(np.mean(img)),interaction=effect,ci95=ci,p=p,eligible=eligible,interaction_pseudocount1=interaction(d1),interaction_cpm=interaction(dc)))
    q=bh([r["p"] if r["p"] is not None else 1 for r in results])
    for r,v in zip(results,q):r["q"]=float(v) if r["p"] is not None else None
    return dict(source=SOURCE,sha256=hashlib.sha256(Path(path).read_bytes()).hexdigest(),n_genes=len(raw),positive_all=len(pos),files=files,pairs=PAIRS,library_sizes={s:int(raw[s].sum()) for s in wanted},size_factors=sf.to_dict(),versions={"python":platform.python_version(),"numpy":np.__version__,"pandas":pd.__version__,"scipy":scipy.__version__},results=results)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("archive");args=p.parse_args()
    print(json.dumps(main(args.archive),indent=2,allow_nan=False))
