#!/usr/bin/env python3
"""Descriptive environment screen, one iPSC source line."""
import csv,gzip,hashlib,json,math,re,statistics,sys
from pathlib import Path
from collections import defaultdict
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
genes={'GPR55':'ENSG00000135898','CNR2':'ENSG00000188822','PTGS2':'ENSG00000073756','PTGES':'ENSG00000148344','HPGD':'ENSG00000164120','P2RY12':'ENSG00000169313','TMEM119':'ENSG00000183160'}
by_id={v:k for k,v in genes.items()}
meta={}; key=None
with gzip.open(root/'family.gz','rt') as f:
 for s in f:
  if s.startswith('!Sample_title = '):
   title=s.strip().split(' = ',1)[1]
   m=re.fullmatch(r'iMP(\d+)',title)
   if m:key='iMPs.'+m[1]
   else:
    m=re.fullmatch(r'In (vivo|vitro) iMG (10|60)dpi rep (\d+)',title)
    assert m,title
    key=f'in_{m[1]}.{m[2]}d.{m[3]}'
   assert key not in meta;meta[key]={}
  elif key and s.startswith('!Sample_characteristics_ch1 = '):
   k,v=s.strip().split(' = ',1)[1].split(': ',1);meta[key][k]=v
with gzip.open(root/'counts.gz','rt') as f:
 r=csv.reader(f,delimiter='\t');names=next(r)[1:];assert len(names)==len(set(names))==30 and set(names)==set(meta)
 assert len({m['cell line source'] for m in meta.values()})==1
 groups=defaultdict(list)
 for i,n in enumerate(names):groups[n.rsplit('.',1)[0]].append(i)
 assert len(groups)==5 and all(len(i)==6 for i in groups.values())
 lib=[0.]*len(names);vals={};rows=0
 for row in r:
  x=list(map(float,row[1:]));assert len(x)==len(names) and all(v>=0 and math.isfinite(v) for v in x)
  lib=[a+b for a,b in zip(lib,x)];rows+=1
  g=by_id.get(row[0].split('.')[0])
  if g:assert g not in vals;vals[g]=x
assert set(vals)==set(genes) and all(v>0 for v in lib)
result={'accession':'GSE139192','scope':'Descriptive bulk RNA counts, one iPSC line, transplantation and culture confounded with selection and host context. No replicate pairing or biological generalization.','files_sha256':{n:hashlib.sha256((root/n).read_bytes()).hexdigest() for n in ('counts.gz','family.gz')},'matrix_rows':rows,'group_sizes':{g:len(ns) for g,ns in groups.items()},'genes':{},'bulk_codetection':{}}
for g,x in vals.items():
 result['genes'][g]={'ensembl':genes[g],'groups':{k:{'positive_count_samples':sum(x[i]>0 for i in ns),'median_cpm':statistics.median(x[i]/lib[i]*1e6 for i in ns)} for k,ns in groups.items()}}
for k,ns in groups.items():
 result['bulk_codetection'][k]={'both_positive':sum(vals['GPR55'][i]>0 and vals['CNR2'][i]>0 for i in ns),'n':len(ns)}
print(json.dumps(result,indent=2))
