"""GSE99074 descriptive detectability audit, using source-labelled sample titles."""
import csv,gzip,sys,collections,statistics,hashlib
from pathlib import Path
counts,soft,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
meta={};sample=None
for line in gzip.open(soft,'rt'):
 if line.startswith('^SAMPLE = '):
  sample={};meta[line.split(' = ',1)[1].strip()]=sample
 elif sample is not None and line.startswith('!Sample_') and ' = ' in line:
  k,v=line.rstrip().split(' = ',1)
  if k in ('!Sample_title','!Sample_source_name_ch1','!Sample_organism_ch1'):sample[k]=v
human=[m for m in meta.values() if m.get('!Sample_organism_ch1')=='Homo sapiens']
mapping={m['!Sample_title']:m['!Sample_source_name_ch1'] for m in human}
assert len(mapping)==65
genes={'CNR2':'ENSG00000188822','GPR55':'ENSG00000135898','GPR34':'ENSG00000171659','TREM2':'ENSG00000095970','FAAH':'ENSG00000117480','MGLL':'ENSG00000074416'}
with gzip.open(counts,'rt') as f:
 r=csv.reader(f,delimiter='\t');header=next(r)[1:]
 assert len(header)==65
 assert set(header)-set(mapping)=={'S12110100'} and set(mapping)-set(header)=={'S1210100'}
 # Exclude mismatched title without guessing a correction.
 print('unmatched:', 'S12110100', 'S1210100', mapping['S1210100'])
 rows={}
 for row in r:
  if row[0] in genes.values():
   assert len(row)==66 and row[0] not in rows
   rows[row[0]]=dict(zip(header,map(float,row[1:])))
print('missing gene rows',set(genes.values())-set(rows)); genes={g:e for g,e in genes.items() if e in rows};assert 'GPR55' in genes
mapping={k:v for k,v in mapping.items() if k in header}
header=[k for k in header if k in mapping]
groups=collections.Counter(mapping.values())
assert groups=={'microglia':38,'whole brain':16,'brain biopsy':10}
with (out/'summary.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['gene','ensembl_id','source','n_samples','positive','median_provided_value','min','max'])
 for g,e in genes.items():
  for source,n in sorted(groups.items()):
   v=[rows[e][i] for i in header if mapping[i]==source]
   w.writerow([g,e,source,n,sum(x>0 for x in v),statistics.median(v),min(v),max(v)])
# Joint positivity cannot be calculated: CNR2 is absent from released matrix.
for p in [counts,soft]: print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
print(groups)
