"""Descriptive paired-batch LPS contrast for GSE255658; not receptor interaction."""
import openpyxl,sys,collections,statistics,hashlib,csv
from pathlib import Path
p=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
w=openpyxl.load_workbook(p,read_only=True,data_only=True)
for s in w:s.reset_dimensions()
a=list(w['sample_annotations'].values);meta={r[0]:dict(zip(a[0][1:],r[1:])) for r in a[1:]}
groups=collections.Counter((m['genotype'],m['treatment']) for m in meta.values());print(groups)
genes={'CNR2':'ENSG00000188822','GPR55':'ENSG00000135898','GPR34':'ENSG00000171659','TREM2':'ENSG00000095970','FAAH':'ENSG00000117480','MGLL':'ENSG00000074416'}
def extract(sheet):
 it=iter(w[sheet].values);hdr=next(it);ids=list(hdr[4:]);assert len(ids)==len(meta) and set(ids)==set(meta)
 d={}
 for r in it:
  if r[2] in genes:
   assert r[2] not in d and r[1]==genes[r[2]]
   d[r[2]]=dict(zip(ids,r[4:]))
 assert set(d)==set(genes)
 return d
raw=extract('raw_counts');cpm=extract('normalized_cpm')
with (out/'summary.csv').open('w',newline='') as f:
 cw=csv.writer(f);cw.writerow(['gene','genotype','treatment','n_libraries','nonzero_raw','median_raw','median_CPM','min_CPM','max_CPM'])
 for g in genes:
  for group in sorted(groups):
   ids=[i for i,m in meta.items() if (m['genotype'],m['treatment'])==group]
   rr=[raw[g][i] for i in ids];cc=[cpm[g][i] for i in ids]
   cw.writerow([g,*group,len(ids),sum(x>0 for x in rr),statistics.median(rr),statistics.median(cc),min(cc),max(cc)])
print('sha256',hashlib.sha256(p.read_bytes()).hexdigest())
print('labels',sorted({m['treatment'] for m in meta.values()}), sorted({m['genotype'] for m in meta.values()}))
for g in ['CNR2','GPR55']:
 for group in sorted(groups):
  ids=[i for i,m in meta.items() if (m['genotype'],m['treatment'])==group]
  print(g,group,[(meta[i]['batch'],raw[g][i],cpm[g][i]) for i in ids])
with (out/'paired_batch_contrasts.csv').open('w',newline='') as f:
 cw=csv.writer(f);cw.writerow(['gene','genotype','batch','vehicle_raw','LPS_raw','vehicle_CPM','LPS_CPM','delta_CPM'])
 for g in ['CNR2','GPR55']:
  for genotype in sorted({m['genotype'] for m in meta.values()}):
   batches=sorted({m['batch'] for m in meta.values() if m['genotype']==genotype})
   for batch in batches:
    ids={t:[i for i,m in meta.items() if m['genotype']==genotype and m['batch']==batch and m['treatment']==t] for t in ['vehicle','LPS']}
    assert all(len(v)==1 for v in ids.values())
    a,b=ids['vehicle'][0],ids['LPS'][0]
    cw.writerow([g,genotype,batch,raw[g][a],raw[g][b],cpm[g][a],cpm[g][b],round(cpm[g][b]-cpm[g][a],6)])
