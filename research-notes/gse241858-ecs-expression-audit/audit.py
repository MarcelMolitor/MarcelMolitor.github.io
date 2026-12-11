"""GSE241858 acute inflammatory response: descriptive library-total CPM."""
import csv,gzip,sys,collections,statistics,hashlib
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
genes=['CNR2','GPR55','GPR34','TREM2','FAAH','MGLL'];rows={}
with gzip.open(counts,'rt') as f:
 r=csv.reader(f,delimiter='\t');header=next(r)[2:];assert len(header)==23 and set(header)<=set(mapping)
 totals=[0]*len(header)
 for row in r:
  vals=list(map(int,row[2:]));assert len(vals)==len(header) and min(vals)>=0
  totals=[x+y for x,y in zip(totals,vals)]
  if row[1] in genes:
   assert row[1] not in rows;rows[row[1]]=(row[0],dict(zip(header,vals)))
assert set(rows)==set(genes)
assert min(totals)>0
cpm={g:{id:rows[g][1][id]/n*1e6 for id,n in zip(header,totals)} for g in genes}
groups=collections.defaultdict(list)
for id in header:
 m=mapping[id];groups[(m['genotype'],m['treatment'])].append(id)
with (out/'summary.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['gene','entrez_id','genotype','treatment','n','positive','median_raw','median_CPM','min_CPM','max_CPM'])
 for g in genes:
  for group,ids in sorted(groups.items()):
   v=[rows[g][1][i] for i in ids];c=[cpm[g][i] for i in ids]
   w.writerow([g,rows[g][0],*group,len(ids),sum(x>0 for x in v),statistics.median(v),statistics.median(c),min(c),max(c)])
with (out/'matched_contrasts.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['gene','genotype','sample_label','stimulus','control_raw','stimulated_raw','control_CPM','stimulated_CPM','delta_CPM'])
 for g in ['CNR2','GPR55']:
  for id in header:
   if id.endswith('_UNTR'):continue
   prefix,stimulus=id.rsplit('_',1);control=prefix+'_UNTR';assert control in header
   assert mapping[id]['genotype']==mapping[control]['genotype']
   a,b=cpm[g][control],cpm[g][id]
   w.writerow([g,mapping[id]['genotype'],prefix,stimulus,rows[g][1][control],rows[g][1][id],a,b,b-a])
print('library total range',min(totals),max(totals))
for p in [counts,soft]:print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
