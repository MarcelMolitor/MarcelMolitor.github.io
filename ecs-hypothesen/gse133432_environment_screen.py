#!/usr/bin/env python3
"""Descriptive ECS model screen; primary comparison DPBS controls."""
import csv,gzip,hashlib,json,math,statistics,sys
from pathlib import Path
from collections import defaultdict
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
genes={'GPR55':'ENSG00000135898','CNR2':'ENSG00000188822','PTGS2':'ENSG00000073756','PTGES':'ENSG00000148344','HPGD':'ENSG00000164120','P2RY12':'ENSG00000169313','TMEM119':'ENSG00000183160'}
by_id={v:k for k,v in genes.items()}
meta={};key=None
with gzip.open(root/'family.gz','rt') as f:
 for s in f:
  if s.startswith('!Sample_title = '):key=s.strip().split(' = ',1)[1];assert key not in meta;meta[key]={}
  elif key and s.startswith('!Sample_characteristics_ch1 = '):
   k,v=s.strip().split(' = ',1)[1].split(': ',1);meta[key][k]=v
with gzip.open(root/'counts.gz','rt') as f:
 r=csv.reader(f,delimiter='\t');hdr=next(r);assert hdr[:2]==['Gene','ID']
 names=[n if n.startswith('MBJ_') else 'MBJ_'+n for n in hdr[2:]]
 assert len(names)==len(set(names))==32 and set(names)==set(meta)
 groups=defaultdict(list)
 for i,n in enumerate(names):groups[n.rsplit('_',1)[0]].append(i)
 assert len(groups['MBJ_iMGL_SAL'])==len(groups['MBJ_xMG_GFP'])==3
 assert {meta[names[i]]['cell line'] for g in ('MBJ_iMGL_SAL','MBJ_xMG_GFP') for i in groups[g]}=={'AICS-0036 (Coriell)'}
 lib=[0.]*len(names); vals={};rows=0
 for row in r:
  x=list(map(float,row[2:]));assert len(x)==len(names) and all(v>=0 and math.isfinite(v) for v in x)
  lib=[a+b for a,b in zip(lib,x)];rows+=1
  g=by_id.get(row[1].split('.')[0])
  if g:assert g not in vals and row[0]==g;vals[g]=x
assert set(vals)==set(genes) and all(v>0 for v in lib)
result={'accession':'GSE133432','scope':'Descriptive bulk RNA screen. One named line in primary control comparison. Different cell preparation and host selection; no causal inference or donor assumption.','files_sha256':{n:hashlib.sha256((root/n).read_bytes()).hexdigest() for n in ('counts.gz','family.gz')},'matrix_rows':rows,'group_sizes':{g:len(ns) for g,ns in groups.items()},'group_metadata':{g:{k:sorted({meta[names[i]][k] for i in ns}) for k in ('cell type','cell line','treatment')} for g,ns in groups.items()},'genes':{},'bulk_codetection':{}}
for g,x in vals.items():
 result['genes'][g]={'ensembl':genes[g],'groups':{k:{'positive_count_samples':sum(x[i]>0 for i in ns),'median_cpm':statistics.median(x[i]/lib[i]*1e6 for i in ns)} for k,ns in groups.items()}}
for k,ns in groups.items():result['bulk_codetection'][k]={'both_positive':sum(vals['GPR55'][i]>0 and vals['CNR2'][i]>0 for i in ns),'n':len(ns)}
print(json.dumps(result,indent=2))
