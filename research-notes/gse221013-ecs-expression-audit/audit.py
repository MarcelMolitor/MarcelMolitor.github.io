"""Human iMGL-only time-course feasibility screen, matched replicate labels."""
import csv,gzip,sys,collections,statistics,hashlib,tarfile,re,math
from pathlib import Path
archive,soft,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
meta={};sample=None
for line in gzip.open(soft,'rt'):
 if line.startswith('^SAMPLE = '):
  sample={};meta[line.split(' = ',1)[1].strip()]=sample
 elif sample is not None and line.startswith('!Sample_') and ' = ' in line:
  k,v=line.rstrip().split(' = ',1)
  if k in ['!Sample_title','!Sample_organism_ch1']:sample[k]=v
human={k:v for k,v in meta.items() if v.get('!Sample_organism_ch1')=='Homo sapiens'}
assert len(human)==12
genes={'CNR2':'ENSG00000188822','GPR55':'ENSG00000135898','GPR34':'ENSG00000171659','TREM2':'ENSG00000095970','FAAH':'ENSG00000117480','MGLL':'ENSG00000074416'}
data={};totals={}
with tarfile.open(archive) as tf:
 for m in tf:
  id=m.name.split('_')[0]
  if id not in human:continue
  assert id not in data
  with gzip.open(tf.extractfile(m),'rt') as f:
   d={};total=0;seen=set()
   for line in f:
    ens,symbol,val=line.rstrip().split('\t');v=int(val);assert v>=0 and ens not in seen;seen.add(ens);total+=v
    if ens in genes.values():d[ens]=v
   assert set(d)==set(genes.values()) and total>0
  data[id]=d;totals[id]=total
assert set(data)==set(human)
mapping={}
for id,m in human.items():
 title=m['!Sample_title'];rep=int(re.search(r'replicate (\d+)$',title).group(1));t='control' if title.startswith('Control') else title.split()[0]
 assert (rep,t) not in mapping;mapping[rep,t]=id
assert set(mapping)=={(r,t) for r in range(1,5) for t in ['control','4h','24h']}
with (out/'summary.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['gene','condition','n','positive','median_raw','median_CPM','min_CPM','max_CPM'])
 for g,e in genes.items():
  for t in ['control','4h','24h']:
   ids=[mapping[r,t] for r in range(1,5)];v=[data[id][e] for id in ids];c=[data[id][e]/totals[id]*1e6 for id in ids]
   w.writerow([g,t,len(v),sum(x>0 for x in v),statistics.median(v),statistics.median(c),min(c),max(c)])
with (out/'contrasts.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['gene','replicate_label','condition','control_raw','stimulated_raw','control_CPM','stimulated_CPM','log2_difference_pc_0.5'])
 for g,e in genes.items():
  for rep in range(1,5):
   a=mapping[rep,'control'];av=data[a][e]/totals[a]*1e6
   for t in ['4h','24h']:
    b=mapping[rep,t];bv=data[b][e]/totals[b]*1e6
    w.writerow([g,rep,t,data[a][e],data[b][e],av,bv,math.log2(bv+.5)-math.log2(av+.5)])
print('human libraries',len(human),'library sum range',min(totals.values()),max(totals.values()))
for p in [archive,soft]:print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
