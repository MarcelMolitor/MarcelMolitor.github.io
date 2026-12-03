"""Exploratory ECS metabolic panel; no inference."""
import csv,gzip,hashlib,json,sys
from pathlib import Path
from statistics import median
import numpy as np
p=Path(sys.argv[1])
prefixes=['iTF-iPSCs','iTF-iPSCs_LPS_IFNG','iTF-Microglia','iTF-Microglia_LPS_IFNG']
names=[f'{a}_rep{i}' for a in prefixes for i in range(1,4)]
genes=['CNR1','CNR2','GPR55','DAGLA','DAGLB','MGLL','ABHD6','ABHD12','FAAH','FAAH2','NAPEPLD','PTGS2','CXCL10','NFKBIA']
targets={g:[] for g in genes}; totals=[0]*12; matrix=[]
with gzip.open(p,'rt') as f:
    reader=csv.reader(f,delimiter='\t')
    assert next(reader)==names
    for row in reader:
        assert len(row)==13
        vals=list(map(int,row[1:])); assert min(vals)>=0
        totals=[a+b for a,b in zip(totals,vals)]; matrix.append(vals[6:])
        if row[0] in targets: targets[row[0]].append(vals)
assert all(len(v)==1 for v in targets.values()) and min(totals)>0
out={'accession':'GSE299831','scope':'Descriptive, no independent donor or causal inference; CPM from supplied count rows.','sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'sample_names':names,'library_sums':totals,'genes':{}}
for gene,vals in targets.items():
    raw=vals[0]; cpm=[v/t*1e6 for v,t in zip(raw,totals)]
    groups={k:{'raw':raw[i:i+3],'cpm':cpm[i:i+3],'median_raw':median(raw[i:i+3]),'median_cpm':median(cpm[i:i+3])} for i,k in zip(range(0,12,3),prefixes)}
    diffs=[a-b for a in cpm[9:] for b in cpm[6:9]]
    out['genes'][gene]={'groups':groups,'microglia_cpm_pairs_positive':sum(x>0 for x in diffs),'pairs_tied':sum(x==0 for x in diffs),'pairs_total':len(diffs)}
x=np.array(matrix); positive=x[np.all(x>0,axis=1)]
f=np.median(positive/np.exp(np.log(positive).mean(axis=1))[:,None],axis=0)
f=f/np.exp(np.log(f).mean())
out['median_ratio']={'all_positive_rows':len(positive),'factors':f.tolist(),'genes':{}}
for g,v in targets.items():
    y=np.array(v[0][6:])/f
    out['median_ratio']['genes'][g]={'untreated_median':float(np.median(y[:3])),'stimulated_median':float(np.median(y[3:])),'positive_pairs':int((y[3:,None]>y[None,:3]).sum())}
print(json.dumps(out,indent=2))
