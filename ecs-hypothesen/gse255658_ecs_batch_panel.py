"""Post hoc within-batch descriptive sensitivity; no inference."""
import json,sys,hashlib,statistics,math
from pathlib import Path
import openpyxl
p=Path(sys.argv[1]); a=json.loads(Path(sys.argv[2]).read_text())
assert a['sha256']==hashlib.sha256(p.read_bytes()).hexdigest()
w=openpyxl.load_workbook(p,read_only=True,data_only=True)
it=w['sample_annotations'].values;h=next(it);meta={r[0]:dict(zip(h,r)) for r in it}
genes=['MGLL','DAGLA','DAGLB','ABHD6','ABHD12']
out={'scope':'Post hoc cross-study comparison; batch-matched descriptive ratios, no inferential claims.','input_sha256':a['sha256'],'genes':{}}
for gene in genes:
    g=a['genes'][gene]; batches={}
    for t,ids in g['group_sample_ids'].items():
        for n,v in zip(ids,g['groups'][t]['cpm'],strict=True):
            m=meta[n];assert m['genotype']=='WT' and m['title'].split(',')[1]==t
            b=batches.setdefault(m['batch'],{});assert t not in b;b[t]=v
    assert len(batches)==5 and all(set(b)=={'LPS','IFN','Untreated'} for b in batches.values())
    result={}
    for t,u in [('LPS','IFN'),('LPS','Untreated'),('IFN','Untreated')]:
        z=[math.log2((b[t]+.5)/(b[u]+.5)) for b in batches.values()]
        result[t+'_vs_'+u]={'median_log2_ratio':statistics.median(z),'positive':sum(x>0 for x in z),'negative':sum(x<0 for x in z),'range':[min(z),max(z)]}
    out['genes'][gene]=result
print(json.dumps(out,indent=2))
