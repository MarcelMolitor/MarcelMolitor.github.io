import argparse,gzip,tarfile,hashlib,json,platform
from pathlib import Path
import numpy as np,pandas as pd
from scipy import stats
import scipy
PAIRS={"ND410":("MDM","GSM7982924","GSM7982923"),"ND607":("MDM","GSM7982927","GSM7982926"),"WT10":("iMg","GSM7982932","GSM7982931"),"WT14":("iMg","GSM7982935","GSM7982934")}
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def run(archive,signature,annotation,allow_alias=False):
    genes=Path(signature).read_text().splitlines()[2:]
    genes=list(dict.fromkeys(x.strip() for x in genes if x.strip()))
    h=pd.read_csv(annotation,sep="\t",dtype=str,keep_default_na=False)
    h=h[h.status=="Approved"]
    mapping={};unmapped=[]
    for g in genes:
        direct=h[h.symbol==g]
        if direct.empty:
            direct=h[h.prev_symbol.str.split("|").apply(lambda a:g in a)]
        if direct.empty and allow_alias:
            direct=h[h.alias_symbol.str.split("|").apply(lambda a:g in a)]
        ids=set(direct.ensembl_gene_id)-{""}
        if len(ids)==1:mapping[g]=next(iter(ids))
        else:unmapped.append(g)
    assert len(set(mapping.values()))==len(mapping)
    wanted=[s for _,v,t in PAIRS.values() for s in (v,t)]
    data={}
    with tarfile.open(archive) as tf:
        for m in tf:
            sid=m.name.split("_")[0]
            if sid not in wanted:continue
            assert sid not in data
            with gzip.GzipFile(fileobj=tf.extractfile(m)) as z: df=pd.read_csv(z,sep="\t",comment="#")
            assert df.columns[0]=="Geneid" and len(df.columns)==7 and not df.Geneid.duplicated().any()
            count=pd.to_numeric(df.iloc[:,-1]);assert (count>=0).all() and (count%1==0).all()
            data[sid]=pd.Series(count.values,index=df.Geneid)
    assert set(data)==set(wanted)
    raw=pd.DataFrame({s:data[s] for s in wanted});assert not raw.isna().any().any()
    positive=raw[(raw>0).all(axis=1)]
    sf=positive.div(np.exp(np.log(positive).mean(axis=1)),axis=0).median();sf/=np.exp(np.log(sf).mean())
    norm=raw/sf;cpm=raw.div(raw.sum(axis=0),axis=1)*1e6
    present={g:i for g,i in mapping.items() if i in raw.index}
    eligible={g:i for g,i in present.items() if (raw.loc[i,wanted[:4]]>=10).sum()>=2 and (raw.loc[i,wanted[4:]]>=10).sum()>=2}
    def calculate(matrix,ids,pseudo=.5,reducer="mean"):
        x=np.log2(matrix.loc[list(ids.values())]+pseudo)
        delta=pd.DataFrame({d:x[t]-x[v] for d,(_,v,t) in PAIRS.items()})
        s=delta.mean() if reducer=="mean" else delta.median()
        a=s.iloc[:2];b=s.iloc[2:];contrast=float(b.mean()-a.mean())
        se=float(np.sqrt((a.var(ddof=1)+b.var(ddof=1))/2))
        ci=[contrast-stats.t.ppf(.975,2)*se,contrast+stats.t.ppf(.975,2)*se]
        return {"source_scores":s.to_dict(),"contrast":contrast,"ci95":ci,"p":float(2*stats.t.sf(abs(contrast/se),2)) if se>0 else None,"one_source_per_type_sensitivity":[float(y-x) for x in a for y in b],"gene_direction_counts":{"negative":int((delta.iloc[:,2:].mean(axis=1)-delta.iloc[:,:2].mean(axis=1)<0).sum()),"positive":int((delta.iloc[:,2:].mean(axis=1)-delta.iloc[:,:2].mean(axis=1)>0).sum())}}
    assert len(eligible)>0
    return {"source_sha256":{"archive":sha(archive),"signature":sha(signature),"hgnc":sha(annotation)},"versions":{"python":platform.python_version(),"numpy":np.__version__,"pandas":pd.__version__,"scipy":scipy.__version__},"signature_size":len(genes),"mapped":len(mapping),"present":len(present),"eligible":len(eligible),"unmapped":unmapped,"not_present":sorted(set(mapping)-set(present)),"low_count":sorted(set(present)-set(eligible)),"primary":calculate(norm,eligible),"median":calculate(norm,eligible,reducer="median"),"cpm":calculate(cpm,eligible),"without_ISG15_USP18":calculate(norm,{g:i for g,i in eligible.items() if g not in {"ISG15","USP18"}})}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("archive");p.add_argument("signature");p.add_argument("annotation");p.add_argument("--allow-alias",action="store_true");a=p.parse_args();print(json.dumps(run(a.archive,a.signature,a.annotation,a.allow_alias),indent=2,allow_nan=False))
