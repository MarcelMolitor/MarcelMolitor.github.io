"""Donor-aware exploratory GSE249315 targeted transcript screen."""
import csv,gzip,sys,collections,statistics,hashlib,shlex,math,random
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
genes={'CNR2':'ENSG00000188822','GPR55':'ENSG00000135898','GPR34':'ENSG00000171659','TREM2':'ENSG00000095970','FAAH':'ENSG00000117480','MGLL':'ENSG00000074416'}
with gzip.open(counts,'rt') as f:
 header=shlex.split(next(f));print('matrix columns',len(header),'GEO titles',len(mapping))
 mapping={k.removesuffix('-IFNgamma')+'-IFNy' if k.endswith('-IFNgamma') else k:v for k,v in mapping.items()}
 assert len(header)==len(set(header)) and set(header)==set(mapping)
 totals=[0.0]*len(header);rows={}
 for line in f:
  r=line.split();id=r[0].strip('"').split('.')[0];vals=list(map(float,r[1:]));assert len(vals)==len(header) and min(vals)>=0
  totals=[x+y for x,y in zip(totals,vals)]
  if id in genes.values():
   assert id not in rows;rows[id]=dict(zip(header,vals))
assert set(rows)==set(genes.values()) and min(totals)>0
# GEO uses IFNgamma in titles; counts matrix uses IFNy alias. If title sets differ, fail above.
groups=collections.defaultdict(list)
for h in header:
 m=mapping[h]; assert m['cell type']=='Microglia'
 groups[m['treatment']].append(h)
print('groups', {k:len(v) for k,v in groups.items()})
cpm={g:{h:rows[e][h]/n*1e6 for h,n in zip(header,totals)} for g,e in genes.items()}
with (out/'summary.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['gene','treatment','n_samples','positive','median_raw','median_CPM'])
 for g,e in genes.items():
  for t,ids in sorted(groups.items()):
   v=[rows[e][i] for i in ids];c=[cpm[g][i] for i in ids]
   w.writerow([g,t,len(ids),sum(x>0 for x in v),statistics.median(v),statistics.median(c)])
# Donor ID is first two hyphen-separated tokens; region is third.
def key(h):
 parts=h.split('-');assert len(parts)==4;return '-'.join(parts[:2]),parts[2]
lookup={(key(h),mapping[h]['treatment']):h for h in header}
assert len(lookup)==len(header)
donors={key(h)[0] for h in header};print('donor IDs',len(donors))
with (out/'donor_summary.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['gene','stimulus','pseudocount_CPM','n_region_pairs','n_donors','donor_lower','donor_higher','donor_tied','median_donor_log2_difference','mean_donor_log2_difference','bootstrap_mean_CI_low','bootstrap_mean_CI_high'])
 for g in ['CNR2','GPR55']:
  for t in ['LPS','IFNgamma']:
   pairs=[(k,h,lookup[k,'unstim']) for (k,stim),h in lookup.items() if stim==t and (k,'unstim') in lookup]
   for pc in [0.1,0.5,1.0]:
    by=collections.defaultdict(list)
    for (donor,region),stim,ctrl in pairs:by[donor].append(math.log2(cpm[g][stim]+pc)-math.log2(cpm[g][ctrl]+pc))
    values=[statistics.mean(v) for v in by.values()]
    rng=random.Random(249315);means=sorted(statistics.mean(rng.choices(values,k=len(values))) for _ in range(5000))
    w.writerow([g,t,pc,len(pairs),len(values),sum(v<0 for v in values),sum(v>0 for v in values),sum(v==0 for v in values),statistics.median(values),statistics.mean(values),means[125],means[4874]])
print('completed')
