#!/usr/bin/env python3
"""GSE249315 feasibility audit; descriptive only, no inferential claims."""
import csv, gzip, hashlib, json, math, re, shlex, statistics, sys
from collections import Counter, defaultdict
from pathlib import Path
ROOT = Path(sys.argv[1]) if len(sys.argv)>1 else Path(".")
targets=("GPR55","CNR2","PTGS2","PTGES","HPGD","P2RY12","TMEM119")
def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
    return h.hexdigest()
def norm(s): return s.replace("-IFNgamma","-IFNy")
ids={}
with gzip.open(ROOT/"gencode30.gtf.gz","rt") as f:
    for line in f:
        if line.startswith("#"): continue
        cols=line.rstrip().split("\t")
        if cols[2]!="gene": continue
        a=dict(re.findall(r'(\w+) "([^"]+)"',cols[8]))
        if a.get("gene_name") in targets:
            g=a["gene_name"]
            if g in ids: raise ValueError("Duplicate gene symbol: "+g)
            ids[g]=a["gene_id"]
assert set(ids)==set(targets),ids
by_id={v:k for k,v in ids.items()}
with gzip.open(ROOT/"counts.gz","rt") as f:
    names=shlex.split(next(f)); assert len(names)==len(set(names))
    lib=[0.0]*len(names); values={}; rows=0
    for line in f:
        cols=line.split()
        if not cols: continue
        gene=cols[0].strip('"'); x=list(map(float,cols[1:]))
        assert len(x)==len(names) and all(math.isfinite(v) and v>=0 for v in x)
        lib=[a+b for a,b in zip(lib,x)]; rows+=1
        if gene in by_id:
            g=by_id[gene]
            assert g not in values
            values[g]=x
assert all(v>0 for v in lib)
with gzip.open(ROOT/"series.gz","rt") as f:
    meta=[next(csv.reader([line],delimiter="\t")) for line in f if line.startswith(("!Sample_title","!Sample_characteristics_ch1"))]
titles=[norm(s) for s in next(r[1:] for r in meta if r[0]=="!Sample_title")]
treatment=next(r[1:] for r in meta if r[0]=="!Sample_characteristics_ch1" and all(s.startswith("treatment: ") for s in r[1:]))
assert len(titles)==len(treatment)==len(set(titles)) and set(titles)==set(names)
tr=dict(zip(titles,[v.split(": ",1)[1].replace("IFNgamma","IFNy") for v in treatment]))
discordant={s for s in names if s.rsplit("-",1)[-1]!=tr[s]}
idx={s:i for i,s in enumerate(names)}
group=defaultdict(dict)
for s in names:
    if s in discordant: continue
    key,stim=s.rsplit("-",1); donor,region=key.rsplit("-",1)
    if region=="NA": continue
    group[(donor,region)][stim]=idx[s]
pairs={key:(val["unstim"],val["LPS"]) for key,val in group.items() if {"unstim","LPS"}<=val.keys()}
donors={d for d,r in pairs}
def med(xs): return statistics.median(xs) if xs else None
out={}
for g in targets:
    if g not in values:
        out[g]={"ensembl":ids[g],"status":"absent"}
        continue
    x=values[g]; cpm=[v/l*1e6 for v,l in zip(x,lib)]
    donor_diffs=defaultdict(list)
    for (d,r),(a,b) in pairs.items():
        donor_diffs[d].append(math.log2(cpm[b]+0.5)-math.log2(cpm[a]+0.5))
    diffs=[statistics.mean(v) for v in donor_diffs.values()]
    out[g]={"ensembl":ids[g],"status":"present","positive_counts_samples":sum(v>0 for v in x),"cpm_ge_1_samples":sum(v>=1 for v in cpm),"median_cpm_all":med(cpm),"paired_unstim_positive":sum(x[a]>0 for a,b in pairs.values()),"paired_lps_positive":sum(x[b]>0 for a,b in pairs.values()),"median_donor_mean_log2cpm_difference":med(diffs),"donors_positive_difference":sum(v>0 for v in diffs),"donors_negative_difference":sum(v<0 for v in diffs),"donors_zero_difference":sum(v==0 for v in diffs)}
result={"accession":"GSE249315","scope":"Descriptive feasibility; sample-title-derived donor/region keys, no independent metadata/QC reconciliation; no inferential testing or causal claims.","files":{n:sha(ROOT/n) for n in ("counts.gz","series.gz","gencode30.gtf.gz")},"matrix":{"rows":rows,"samples":len(names),"matched_metadata_titles":len(titles),"discordant_treatment_excluded":len(discordant),"matched_lps_unstim_pairs_excluding_na":len(pairs),"donor_title_keys":len(donors),"pairs_by_region":dict(Counter(r for d,r in pairs))},"genes":out}
print(json.dumps(result,indent=2))
