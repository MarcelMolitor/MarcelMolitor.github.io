"""Post hoc PILRA genotype context, descriptive only."""
import json,sys,hashlib,math
from pathlib import Path
from statistics import median
import openpyxl
p=Path(sys.argv[1]); w=openpyxl.load_workbook(p,read_only=True,data_only=True)
it=w['sample_annotations'].values;h=next(it);meta={r[0]:dict(zip(h,r)) for r in it}
genes=['MGLL','ABHD6','ABHD12']
it=w['normalized_cpm'].values;h=next(it);assert set(h[4:])==set(meta)
rows={}
for row in it:
    if row[2] in genes:
        assert row[2] not in rows
        rows[row[2]]=row
assert set(rows)==set(genes)
out={'scope':'Post hoc genotype-context screen; no donor or causal inference.','sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'genes':{}}
for g,row in rows.items():
    groups={}
    for n,m in meta.items():
        genotype=m['genotype'];t=m['title'].split(',')[1];b=m['batch']
        v=float(row[h.index(n)]);assert math.isfinite(v) and v>=0
        x=groups.setdefault(genotype,{}).setdefault(b,{});assert t not in x;x[t]=v
    assert len(groups)==2 and all(len(b)==5 and all(set(x)=={'LPS','IFN','Untreated'} for x in b.values()) for b in groups.values())
    out['genes'][g]={k:{'values':[math.log2((x['LPS']+.5)/(x['IFN']+.5)) for x in b.values()],'median':median(math.log2((x['LPS']+.5)/(x['IFN']+.5)) for x in b.values())} for k,b in groups.items()}
print(json.dumps(out,indent=2))
