#!/usr/bin/env python3
"""GSE255658 WT descriptive MGLL transfer screen, no inference."""
import json,sys,hashlib,statistics,math
from collections import defaultdict
from pathlib import Path
import openpyxl
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path('processed.xlsx')
targets=['MGLL','DAGLA','DAGLB','ABHD6','ABHD12','NAPEPLD','FAAH','CNR1','CXCL10','NFKBIA']
w=openpyxl.load_workbook(p,read_only=True,data_only=True)
it=w['sample_annotations'].values;header=next(it);meta={r[0]:dict(zip(header,r)) for r in it}
groups=defaultdict(list)
for k,m in meta.items():
    if m['genotype']=='WT':groups[m['title'].split(',')[1]].append(k)
assert set(groups)=={'IFN','LPS','Untreated'} and all(len(x)==5 for x in groups.values())
def extract(sheet):
    rows=w[sheet].values;names=next(rows);assert set(names[4:])==set(meta)
    loc={n:i for i,n in enumerate(names)}; out={}
    for r in rows:
        if r[2] not in targets:continue
        g=r[2];assert g not in out
        v={n:float(r[loc[n]]) for n in meta}
        assert all(math.isfinite(x) and x>=0 for x in v.values())
        out[g]={'id':r[0],'vals':v}
    assert set(out)==set(targets)
    return out
raw=extract('raw_counts');cpm=extract('normalized_cpm')
out={'accession':'GSE255658','scope':'Prespecified MGLL transfer and exploratory panel, 5 sample labels per treatment, no donor inference, no statistical or causal claim. Independent iPSC differentiation protocol; cross-dataset detection not directly comparable.','sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'openpyxl_version':openpyxl.__version__,'group_sizes':{k:len(v) for k,v in groups.items()},'genes':{}}
for g in targets:
    assert raw[g]['id']==cpm[g]['id']
    out['genes'][g]={'gene_id':raw[g]['id'],'groups':{t:{'positive_raw_count_samples':sum(raw[g]['vals'][n]>0 for n in ns),'median_author_normalized_cpm':statistics.median(cpm[g]['vals'][n] for n in ns)} for t,ns in groups.items()}}
for g in targets:
    for t,ns in groups.items():
        x=out['genes'][g]['groups'][t];x['raw']=[raw[g]['vals'][n] for n in ns];x['cpm']=[cpm[g]['vals'][n] for n in ns]
        if t!='Untreated':
            a=x['cpm'];b=[cpm[g]['vals'][n] for n in groups['Untreated']]
            x['positive_pairs']=sum(i>j for i in a for j in b)
            x['negative_pairs']=sum(i<j for i in a for j in b)
    out['genes'][g]['group_sample_ids']={k:v for k,v in groups.items()}
print(json.dumps(out,indent=2))

