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
# Separate region strata; not independent replications. Raw count threshold merely descriptive.
with (out/'region_summary.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['gene','stimulus','region_code','n_matched_labels','pseudocount_CPM','n_lower','n_higher','n_tied','median_log2_difference','mean_log2_difference','control_positive','stimulus_positive','control_at_least_5','stimulus_at_least_5'])
 for g in ['CNR2','GPR55']:
  for t in ['LPS','IFNgamma']:
   by=collections.defaultdict(list)
   for (k,stim),h in lookup.items():
    if stim==t and (k,'unstim') in lookup:by[k[1]].append((h,lookup[k,'unstim']))
   for region,pairs in sorted(by.items()):
    for pc in [0.1,0.5,1.0]:
     ds=[math.log2(cpm[g][s]+pc)-math.log2(cpm[g][c]+pc) for s,c in pairs]
     rr=rows[genes[g]]
     w.writerow([g,t,region,len(pairs),pc,sum(v<0 for v in ds),sum(v>0 for v in ds),sum(v==0 for v in ds),statistics.median(ds),statistics.mean(ds),sum(rr[c]>0 for s,c in pairs),sum(rr[s]>0 for s,c in pairs),sum(rr[c]>=5 for s,c in pairs),sum(rr[s]>=5 for s,c in pairs)])
# Record coverage of region strata; donors reused across strata, so no separate pooled inference.
for t in ['LPS','IFNgamma']:
 labels=collections.Counter(k[0] for (k,stim),h in lookup.items() if stim==t and (k,'unstim') in lookup)
 print(t, 'matched labels with multiple regions',sum(v>1 for v in labels.values()))
# Within-label comparison helps limit composition confounding without claiming biological identity.
with (out/'within_label_regions.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['gene','region_A','region_B','pseudocount','matched_labels','B_minus_A_median_log2_response','B_greater','B_lower','ties'])
 for g in ['CNR2','GPR55']:
  for pc in [0.1,0.5,1.0]:
   resp={(d,r):math.log2(cpm[g][s]+pc)-math.log2(cpm[g][lookup[(d,r),'unstim']]+pc) for ((d,r),t),s in lookup.items() if t=='LPS' and ((d,r),'unstim') in lookup}
   for a,b in [('GFM','SVZ'),('GFM','GTS'),('CC','SVZ')]:
    ds=[resp[d,b]-resp[d,a] for d in sorted(donors) if (d,a) in resp and (d,b) in resp]
    if ds:w.writerow([g,a,b,pc,len(ds),statistics.median(ds),sum(x>0 for x in ds),sum(x<0 for x in ds),sum(x==0 for x in ds)])
exclude=set((Path(__file__).parent/'qc_exclusions.txt').read_text().splitlines())
print('QC exclusion title overlap:',len(exclude&set(header)))
# Donor correction documented by authors; remove both ambiguous prefixes rather than conflate identifiers.
with (out/'qc_sensitivity.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['gene','scenario','pseudocount','n_common_labels','SVZ_minus_GFM_median','higher','lower','ties'])
 for g in ['CNR2','GPR55']:
  for pc in [0.1,0.5,1.0]:
   resp={(d,r):math.log2(cpm[g][s]+pc)-math.log2(cpm[g][lookup[(d,r),'unstim']]+pc) for ((d,r),t),s in lookup.items() if t=='LPS' and ((d,r),'unstim') in lookup}
   for scenario,excluded in [('all',set()),('omit_documented_ambiguous_prefixes',{'14-051','14-055'})]:
    ds=[resp[d,'SVZ']-resp[d,'GFM'] for d in sorted(donors-excluded) if (d,'SVZ') in resp and (d,'GFM') in resp]
    w.writerow([g,scenario,pc,len(ds),statistics.median(ds),sum(x>0 for x in ds),sum(x<0 for x in ds),sum(x==0 for x in ds)])
