"""GSE133432 descriptive transcript feasibility audit; no causal inference."""
import csv,gzip,sys,collections,statistics,hashlib,re
from pathlib import Path
counts,soft,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
meta={};sample=None
for line in gzip.open(soft,'rt'):
 if line.startswith('^SAMPLE = '):
  sample={};meta[line.split(' = ',1)[1].strip()]=sample
 elif sample is not None and line.startswith('!Sample_') and ' = ' in line:
  k,v=line.rstrip().split(' = ',1)
  if k=='!Sample_title':sample['title']=v
  if k=='!Sample_characteristics_ch1' and ': ' in v:
   key,val=v.split(': ',1);sample[key]=val
mapping={m['title']:m for m in meta.values()}
assert len(mapping)==32
genes={'CNR2':'ENSG00000188822','GPR55':'ENSG00000135898','GPR34':'ENSG00000171659','TREM2':'ENSG00000095970','FAAH':'ENSG00000117480','MGLL':'ENSG00000074416'}
with gzip.open(counts,'rt') as f:
 r=csv.reader(f,delimiter='\t');header=next(r)[2:]
 assert len(header)==32
 resolved={h:h if h in mapping else 'MBJ_'+h for h in header}
 assert set(resolved.values())==set(mapping)
 rows={}
 for row in r:
  if row[0] in genes:
   assert row[0] not in rows and row[1]==genes[row[0]] and len(row)==34
   rows[row[0]]=dict(zip(header,map(float,row[2:])))
assert set(rows)==set(genes)
groups=collections.defaultdict(list)
for h,t in resolved.items():
 m=mapping[t];group=(m['cell type'],m['cell line'],m['treatment']);groups[group].append(h)
with (out/'summary.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['gene','cell_type','cell_line','treatment','n_libraries','positive','median_provided_value','min','max'])
 for g in genes:
  for group,ids in sorted(groups.items()):
   v=[rows[g][i] for i in ids]
   w.writerow([g,*group,len(ids),sum(x>0 for x in v),statistics.median(v),min(v),max(v)])
with (out/'joint_detection.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['cell_type','cell_line','treatment','n_libraries','both_positive','CNR2_only','GPR55_only','neither_positive'])
 for group,ids in sorted(groups.items()):
  c=collections.Counter((rows['CNR2'][i]>0,rows['GPR55'][i]>0) for i in ids)
  w.writerow([*group,len(ids),c[True,True],c[True,False],c[False,True],c[False,False]])
print('groups',len(groups))
for g in genes:
 v=list(rows[g].values());print(g,sum(x>0 for x in v),len(v),min(v),max(v))
for p in [counts,soft]:print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
