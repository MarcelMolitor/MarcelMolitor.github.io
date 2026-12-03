#!/usr/bin/env python3
"""Frozen exploratory transfer contrast; aggregate outputs only."""
import csv, gzip, hashlib, json, shlex, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.stats import rankdata
import scipy
ROOT=Path(sys.argv[1]) if len(sys.argv)>1 else Path(".")
ids={"ENSG00000188822.8":"CNR2","ENSG00000073756.12":"PTGS2"}
def sha(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
    return h.hexdigest()
with gzip.open(ROOT/"counts.gz","rt") as f:
    names=shlex.split(next(f)); assert len(names)==len(set(names))
    lib=np.zeros(len(names)); v={}
    for line in f:
        p=line.split()
        if not p: continue
        x=np.asarray(p[1:],dtype=float)
        assert len(x)==len(names) and np.all(np.isfinite(x)) and np.all(x>=0)
        lib+=x
        if p[0].strip('"') in ids: v[ids[p[0].strip('"')]]=x
assert set(v)==set(ids.values()) and np.all(lib>0)
with gzip.open(ROOT/"series.gz","rt") as f:
    rows=[next(csv.reader([l],delimiter="\t")) for l in f if l.startswith(("!Sample_title","!Sample_characteristics_ch1"))]
titles=[s.replace("-IFNgamma","-IFNy") for s in next(r[1:] for r in rows if r[0]=="!Sample_title")]
treatment=next(r[1:] for r in rows if r[0]=="!Sample_characteristics_ch1" and all(s.startswith("treatment: ") for s in r[1:]))
assert set(titles)==set(names) and len(set(titles))==len(names)
tr=dict(zip(titles,[s.split(": ",1)[1].replace("IFNgamma","IFNy") for s in treatment]))
# Conservative sensitivity, not a corrected donor map. Author QC list is from
# https://rajlabmssm.github.io/MiGASti/docs/2nd_pass/QC_cor.html
author_excluded = {x.replace("_","-") for x in """18-064-GFM-IFNy 18-064-GFM-unstim 18-105-GTS-LPS MG-15-SN-RNA 16-117-SVZ-unstim 17-003-GTS-LPS 15-055-GFM-DEX 15-089-GTS-unstim 15-089-THA-LPS 15-089-THA-unstim 17-148-GTS-unstim 13-095-CC-unstim 14-005-GTS-LPS 14-046-GFM-unstim 14-069-GTS-LPS 14-074-GFM-LPS 14-078-GFM-DEX 14-078-GFM-LPS 15-018-GFM-ATP 15-021-THA-unstim 14-063-GTS-unstim 18-079-GFM-LPS MG-08-CER-RNA MG-13-CER-RNA MG-16-CER-RNA MG-24-HIP-RNA MG-24-MGF-RNA 14-046-GFM-IL4 14-046-GFM-LPS 14-046-GFM-TNFa 14-046-GTS-unstim 14-046-GFM-DEX MG-12-CER-RNA MG-15-SVZ-RNA 15-024-GFM_unstim 16-074-GFM-unstim 13-095-GTS-unstim 18-118-GFM-IL4 18-018-SVZ-TNFa 18-021-GFM-DEX 18-021-GFM-LPS 18-021-THA-LPS 18-021-GTS-unstim 18-064-GFM-ATP 17-029-GTS-unstim 17-029-GFM-LPS 18-105-GTS-unstim MG-01-RNA MG-02-RNA MG-03-RNA""".split()}
ambiguous = {"14-055","14-051"}
groups=defaultdict(dict)
for i,s in enumerate(names):
    d,r,t=s.rsplit("-",2)
    if t==tr[s] and r!="NA" and d not in ambiguous and s not in author_excluded: groups[d,r][t]=i
complete={k:ts for k,ts in groups.items() if {"LPS","R848","unstim"}<=ts.keys()}
donors=sorted({d for d,r in complete})
assert len(donors)>=20
cpm={g:x/lib*1e6 for g,x in v.items()}
def build(p):
    out=[]
    for d in donors:
        block=[]
        for (donor,r),ts in complete.items():
            if donor!=d: continue
            block.append([np.log2(cpm[g][ts[s]]+p)-np.log2(cpm[g][ts["unstim"]]+p)
                          for s in ("R848","LPS") for g in ("CNR2","PTGS2")])
        out.append(np.mean(block,axis=0))
    return np.asarray(out)
def rho(x,y):
    a,b=rankdata(x),rankdata(y)
    return float(np.corrcoef(a,b)[0,1]) if np.std(a)>0 and np.std(b)>0 else float("nan")
def stats(x):
    r,l=rho(x[:,0],x[:,1]),rho(x[:,2],x[:,3])
    return {"rho_R848":r,"rho_LPS":l,"contrast_R848_minus_LPS":r-l}
x=build(.5); main=stats(x)
rng=np.random.default_rng(20261203)
boot=np.array([stats(x[rng.integers(0,len(x),len(x))])["contrast_R848_minus_LPS"] for _ in range(5000)])
finite=boot[np.isfinite(boot)]
loo=[stats(np.delete(x,i,axis=0))["contrast_R848_minus_LPS"] for i in range(len(x))]
result={"accession":"GSE249315","scope":"Post-result conservative sensitivity excluding author QC list and ambiguous donor prefixes; not corrected donor mapping or independent replication.","qc_list_overlap":len(set(names)&author_excluded),"ambiguous_prefix_samples":sum(s.rsplit("-",2)[0] in ambiguous for s in names),"inputs_sha256":{n:sha(ROOT/n) for n in ("counts.gz","series.gz")},"versions":{"numpy":np.__version__,"scipy":scipy.__version__},"matched_region_sets":len(complete),"donor_title_keys":len(donors),"main_pseudocount_0.5":main,"bootstrap":{"seed":20261203,"replicates":5000,"finite":len(finite),"percentile_95_interval":np.quantile(finite,[.025,.975]).tolist()},"pseudocount_sensitivity":{"0.1":stats(build(.1)),"1.0":stats(build(1.0))},"leave_one_donor_out_contrast_range":[min(loo),max(loo)]}
print(json.dumps(result,indent=2))
