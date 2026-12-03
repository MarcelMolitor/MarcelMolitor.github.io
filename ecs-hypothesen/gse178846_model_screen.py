#!/usr/bin/env python3
"""Targeted descriptive comparison using authors' combined reprocessed raw count matrix."""
import csv,gzip,hashlib,json,math,statistics,sys
from pathlib import Path
import openpyxl
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
genes={'GPR55':'ENSG00000135898','CNR2':'ENSG00000188822','PTGS2':'ENSG00000073756','PTGES':'ENSG00000148344','HPGD':'ENSG00000164120','P2RY12':'ENSG00000169313','TMEM119':'ENSG00000183160'}
by_id={v:k for k,v in genes.items()}
new={}; name=None
with gzip.open(root/'family.gz','rt') as f:
 for s in f:
  if s.startswith('!Sample_title = '):name=s.strip().split(' = ',1)[1];new[name]={}
  elif name and s.startswith('!Sample_characteristics_ch1 = '):
   k,v=s.strip().split(' = ',1)[1].split(': ',1);new[name][k]=v
w=openpyxl.load_workbook(root/'map.xlsx',read_only=True,data_only=True)
mapping={a:b for a,b in w.active.values if isinstance(a,str) and isinstance(b,str) and b.startswith('GSM')}
assert len(mapping)==64 and len(set(mapping.values()))==64
with gzip.open(root/'counts.gz','rt') as f:
 reader=csv.reader(f); names=next(reader)[1:]
 assert len(names)==len(set(names))==82 and set(names)==set(new)|set(mapping)
 groups={'iPSdMiG_new':[i for i,n in enumerate(names) if new.get(n,{}).get('cell type')=='Microglia'],
         'iMGL_Abud':[i for i,n in enumerate(names) if n.startswith('iMGL_Abud_') and n in mapping],
         'primary_Galatro':[i for i,n in enumerate(names) if n.startswith('Microglia_Galatro_') and n in mapping]}
 assert list(map(len,groups.values()))==[9,9,39]
 lib=[0.]*len(names); vals={}; nrows=0
 for row in reader:
  x=list(map(float,row[1:]));assert len(x)==len(names) and all(v>=0 and math.isfinite(v) for v in x)
  lib=[a+b for a,b in zip(lib,x)];nrows+=1
  g=by_id.get(row[0].split('.')[0])
  if g: assert g not in vals;vals[g]=x
assert set(vals)==set(genes) and all(v>0 for v in lib)
def summary(x,idx):return {'n':len(idx),'positive_count_samples':sum(x[i]>0 for i in idx),'median_cpm':statistics.median(x[i]/lib[i]*1e6 for i in idx)}
result={'accession':'GSE178846','scope':'Descriptive reprocessed matrix; different original cohorts and cell preparations, no donor-level inference or universal model comparison.','files_sha256':{n:hashlib.sha256((root/n).read_bytes()).hexdigest() for n in ('counts.gz','family.gz','map.xlsx')},'matrix_rows':nrows,'matrix_samples':len(names),'groups':{g:len(i) for g,i in groups.items()},'genes':{}}
for g,x in vals.items():
 lines={}
 for i in groups['iPSdMiG_new']:lines.setdefault(new[names[i]]['cell line'],[]).append(i)
 result['genes'][g]={'ensembl':genes[g],'groups':{k:summary(x,i) for k,i in groups.items()},'new_protocol_line_summaries':{k:summary(x,i) for k,i in lines.items()}}
print(json.dumps(result,indent=2))
