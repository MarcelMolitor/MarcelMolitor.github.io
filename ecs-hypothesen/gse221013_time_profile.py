#!/usr/bin/env python3
"""Descriptive ECS time profiles from GSE221013; no donor or causal inference."""
import gzip,tarfile,re,sys,hashlib,json,math,statistics
from collections import defaultdict
from pathlib import Path
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
targets=['GPR55','CNR2','PTGS2','PTGES','HPGD','P2RY12','TMEM119']
meta={}; current=None
with gzip.open(root/'family.soft.gz','rt') as f:
    for line in f:
        if line.startswith('^SAMPLE = '):
            current=line.strip().split(' = ',1)[1];meta[current]={}
        elif current and line.startswith('!Sample_characteristics_ch1 = '):
            k,v=line.strip().split(' = ',1)[1].split(': ',1);meta[current][k]=v
        elif current and line.startswith('!Sample_title = '):meta[current]['title']=line.strip().split(' = ',1)[1]
data=defaultdict(lambda:defaultdict(list)); ids=defaultdict(set); seen=set()
with tarfile.open(root/'raw.tar') as tar:
    for member in tar.getmembers():
        if not member.isfile():continue
        gsm=re.match(r'(GSM\d+)_',member.name).group(1);assert gsm not in seen and gsm in meta
        seen.add(gsm);m=meta[gsm];model=m['cell type'];time=m['time']
        assert m['genotype']=='WT' and (m['treatment'],time) in [('Untreated','0h'),('LPS','4h'),('LPS','24h')]
        lib=0; vals={}
        with gzip.GzipFile(fileobj=tar.extractfile(member)) as f:
            for row in f:
                if not row.strip():continue
                gene,sym,count=row.decode().strip().split('\t');count=int(count)
                assert count>=0;lib+=count
                if sym.upper() in targets:
                    g=sym.upper();assert g not in vals,(model,g)
                    vals[g]=count;ids[(model,g)].add(gene)
        assert lib>0 and set(vals)==set(targets),(model,vals.keys())
        data[model][time].append({g:(v,v/lib*1e6) for g,v in vals.items()})
assert seen==set(meta)
result={'accession':'GSE221013','scope':'Descriptive independent dataset, not direct replication; human one iPSC line, mouse primary cells; 0h untreated versus 4h and 24h LPS; no assumed replicate pairing or inference.','files_sha256':{n:hashlib.sha256((root/n).read_bytes()).hexdigest() for n in ['raw.tar','family.soft.gz']},'models':{}}
for model,times in data.items():
    assert set(times)=={'0h','4h','24h'}
    z={'group_sizes':{t:len(x) for t,x in times.items()},'genes':{}}
    for g in targets:
        assert len(ids[model,g])==1
        base=statistics.median(math.log2(x[g][1]+.5) for x in times['0h'])
        z['genes'][g]={'gene_id':next(iter(ids[model,g])),'groups':{t:{'positive_samples':sum(x[g][0]>0 for x in xs),'median_cpm':statistics.median(x[g][1] for x in xs),'median_log2cpm_difference_vs_0h':statistics.median(math.log2(x[g][1]+.5) for x in xs)-base} for t,xs in sorted(times.items(),key=lambda a:int(a[0][:-1]))}}
    result['models'][model]=z
print(json.dumps(result,indent=2))
