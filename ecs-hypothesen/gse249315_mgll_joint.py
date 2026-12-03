#!/usr/bin/env python3
"""Frozen exploratory transfer contrast; aggregate outputs only."""
import csv, gzip, hashlib, json, shlex, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.stats import rankdata
import scipy
ROOT=Path(sys.argv[1]) if len(sys.argv)>1 else Path(".")
ids={"ENSG00000074416":"MGLL"}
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
cpm=v["MGLL"]/lib*1e6
complete={k:t for k,t in groups.items() if {"LPS","IFNy","unstim"}<=t.keys()}
out={"scope":"Post hoc direct matched contrasts; title-derived donor keys, descriptive only.","input_sha256":{n:sha(ROOT/n) for n in ("counts.gz","series.gz")},"results":{}}
for p in (.1,.5,1.):
    donor=defaultdict(list)
    for (d,r),t in complete.items():
        a,b,c=[np.log2(cpm[t[k]]+p) for k in ("LPS","IFNy","unstim")]
        donor[d].append([a-c,b-c,a-b])
    y=np.array([np.mean(v,axis=0) for v in donor.values()])
    z=y[:,2]; loo=[float(np.median(np.delete(z,i))) for i in range(len(z))]
    out["results"][str(p)]={"matched_regions":len(complete),"donor_title_keys":len(y),"LPS_higher_IFN_lower":int(((y[:,0]>0)&(y[:,1]<0)).sum()),"LPS_lower_IFN_higher":int(((y[:,0]<0)&(y[:,1]>0)).sum()),"both_higher":int(((y[:,0]>0)&(y[:,1]>0)).sum()),"both_lower":int(((y[:,0]<0)&(y[:,1]<0)).sum()),"any_zero":int(((y[:,0]==0)|(y[:,1]==0)).sum()),"LPS_vs_IFN_median_log2":float(np.median(z)),"positive":int((z>0).sum()),"negative":int((z<0).sum()),"ties":int((z==0).sum()),"leave_one_key_out_median_range":[min(loo),max(loo)]}
print(json.dumps(out,indent=2))
