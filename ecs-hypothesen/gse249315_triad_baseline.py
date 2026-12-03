#!/usr/bin/env python3
"""Frozen exploratory transfer contrast; aggregate outputs only."""
import csv, gzip, hashlib, json, shlex, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.stats import rankdata
import scipy
ROOT=Path(sys.argv[1]) if len(sys.argv)>1 else Path(".")
ids={"ENSG00000169245":"CXCL10","ENSG00000100906":"NFKBIA","ENSG00000074416":"MGLL","ENSG00000164535":"DAGLB","ENSG00000163686":"ABHD6","ENSG00000100997":"ABHD12","ENSG00000134780":"DAGLA"}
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
        gid=p[0].strip('"').split('.')[0]
        if gid in ids:
            assert ids[gid] not in v
            v[ids[gid]]=x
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
    if t==tr[s] and r!="NA" and d not in ambiguous and s not in author_excluded:
        assert t not in groups[d,r]
        groups[d,r][t]=i
complete={k:t for k,t in groups.items() if {"LPS","IFNy","unstim"}<=t.keys()}
genes=["MGLL","ABHD6","ABHD12","CXCL10","NFKBIA"]
out={"scope":"Post hoc baseline context; no prediction validation or inference; title-derived donor keys.","input_sha256":{n:sha(ROOT/n) for n in ("counts.gz","series.gz")},"results":{}}
for p in (.1,.5,1.):
    donor=defaultdict(list)
    for (d,r),t in complete.items():
        z=[]; baseline=[]
        for g in genes:
            c=v[g]/lib*1e6
            z.append(float(np.log2(c[t["LPS"]]+p)-np.log2(c[t["IFNy"]]+p)))
            baseline.append(float(np.log2(c[t["unstim"]]+p)))
        donor[d].append(z+baseline)
    y=np.array([np.mean(z,axis=0) for z in donor.values()])
    hit=(y[:,0]>0)&(y[:,1]<0)&(y[:,2]<0)
    score=(y[:,0]-y[:,1]-y[:,2])/3
    stats={}
    for i,g in enumerate(genes,5):
        a,b=rankdata(score),rankdata(y[:,i])
        loo=[float(np.corrcoef(rankdata(np.delete(score,k)),rankdata(np.delete(y[:,i],k)))[0,1]) for k in range(len(y))]
        stats[g]={"median_baseline_log2_cpm_triad":float(np.median(y[hit,i])),"median_baseline_log2_cpm_other":float(np.median(y[~hit,i])),"spearman_score":float(np.corrcoef(a,b)[0,1]),"leave_one_key_out_rho_range":[min(loo),max(loo)]}
    out["results"][str(p)]={"n":len(y),"triad":int(hit.sum()),"baseline":stats}
print(json.dumps(out,indent=2))
