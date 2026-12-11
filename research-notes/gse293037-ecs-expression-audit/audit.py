"""Descriptive two-receptor expression audit; not an activity interaction test."""
import openpyxl,sys,collections,statistics,hashlib,csv
from pathlib import Path
p=Path(sys.argv[1]); out=Path(sys.argv[2]); out.mkdir(exist_ok=True)
w=openpyxl.load_workbook(p,read_only=True,data_only=True)
for s in w:s.reset_dimensions()
a=list(w['sample_annotations'].values); meta={r[0]:dict(zip(a[0][1:],r[1:])) for r in a[1:]}
groups=collections.Counter((x['genotype'],x['treatment']) for x in meta.values())
assert len(meta)==32 and len(groups)==8 and set(groups.values())=={4}
genes=['CNR2','GPR55','GPR34','TREM2','FAAH','MGLL']
def extract(sheet):
 it=iter(w[sheet].values); hdr=next(it); ids=list(hdr[5:]); assert len(ids)==32 and set(ids)==set(meta)
 d={}
 for r in it:
  if r[2] in genes:
   assert r[2] not in d
   d[r[2]]=(r[1],dict(zip(ids,r[5:])))
 assert set(d)==set(genes)
 return d
raw=extract('raw_counts');cpm=extract('normalized_cpm')
with (out/'summary.csv').open('w',newline='') as f:
 cw=csv.writer(f);cw.writerow(['gene','ensembl_id','genotype','treatment','n_libraries','nonzero_raw','median_raw','median_cpm','min_cpm','max_cpm'])
 for g in genes:
  for genotype,treatment in sorted(groups):
   ids=[i for i,m in meta.items() if (m['genotype'],m['treatment'])==(genotype,treatment)]
   rr=[raw[g][1][i] for i in ids]; cc=[cpm[g][1][i] for i in ids]
   cw.writerow([g,raw[g][0],genotype,treatment,len(ids),sum(x>0 for x in rr),statistics.median(rr),statistics.median(cc),min(cc),max(cc)])
print('sha256',hashlib.sha256(p.read_bytes()).hexdigest(),'libraries',len(meta),'groups',len(groups))
for g in genes:
 d=raw[g][1]; print(g,raw[g][0],sum(x>0 for x in d.values()),'of',len(d),'raw range',min(d.values()),max(d.values()))
