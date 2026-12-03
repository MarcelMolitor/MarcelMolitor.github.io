"""Descriptive stimulation screen; no inference."""
import csv,gzip,hashlib,json,sys
from pathlib import Path
from statistics import median
p=Path(sys.argv[1])
prefixes=['iTF-iPSCs','iTF-iPSCs_LPS_IFNG','iTF-Microglia','iTF-Microglia_LPS_IFNG']
names=[f'{a}_rep{i}' for a in prefixes for i in range(1,4)]
genes=['GPR55','CNR2','CXCL10','NFKBIA']
targets={g:[] for g in genes}; totals=[0]*12
with gzip.open(p,'rt') as f:
    reader=csv.reader(f,delimiter='\t')
    assert next(reader)==names
    for row in reader:
        assert len(row)==13
        vals=list(map(int,row[1:])); assert min(vals)>=0
        totals=[a+b for a,b in zip(totals,vals)]
        if row[0] in targets: targets[row[0]].append(vals)
assert all(len(v)==1 for v in targets.values()) and min(totals)>0
out={'accession':'GSE299831','scope':'Descriptive, no independent donor or causal inference; CPM from supplied count rows.','sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'sample_names':names,'library_sums':totals,'genes':{}}
for gene,vals in targets.items():
    raw=vals[0]; cpm=[v/t*1e6 for v,t in zip(raw,totals)]
    groups={k:{'raw':raw[i:i+3],'cpm':cpm[i:i+3],'median_raw':median(raw[i:i+3]),'median_cpm':median(cpm[i:i+3])} for i,k in zip(range(0,12,3),prefixes)}
    diffs=[a-b for a in cpm[9:] for b in cpm[6:9]]
    out['genes'][gene]={'groups':groups,'microglia_cpm_pairs_positive':sum(x>0 for x in diffs),'pairs_tied':sum(x==0 for x in diffs),'pairs_total':len(diffs)}
print(json.dumps(out,indent=2))
