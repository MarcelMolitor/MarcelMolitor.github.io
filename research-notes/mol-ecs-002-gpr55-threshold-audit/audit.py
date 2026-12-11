"""Exploratory measurement-floor sensitivity; no pooling or inference."""
import csv,gzip,sys,statistics,hashlib,openpyxl
from pathlib import Path
root=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
def row_matrix(path,symbol_index,first_sample):
 with gzip.open(path,'rt') as f:
  r=csv.reader(f,delimiter='\t');hdr=next(r)[first_sample:]
  matches=[row for row in r if row[symbol_index]=='GPR55']
  assert len(matches)==1
  return dict(zip(hdr,map(float,matches[0][first_sample:])))
a=row_matrix(root/'gse133432/counts.gz',0,2)
b=row_matrix(root/'gse241858/counts.gz',1,2)
w=openpyxl.load_workbook(root/'gse255658/data.xlsx',read_only=True,data_only=True)
for s in w:s.reset_dimensions()
m=list(w['sample_annotations'].values);meta={x[0]:dict(zip(m[0][1:],x[1:])) for x in m[1:]}
r=iter(w['raw_counts'].values);ids=next(r)[4:];matches=[x for x in r if x[2]=='GPR55'];assert len(matches)==1
c=dict(zip(ids,map(float,matches[0][4:])))
assert set(c)==set(meta)
groups={
 'GSE133432_iMGL_24h':([v for k,v in a.items() if k.startswith('iMGL_SAL_')],[v for k,v in a.items() if k.startswith('iMGL_LPS_')]),
 'GSE133432_xMG':([v for k,v in a.items() if k.startswith('MBJ_xMG_GFP_') and 'LPS' not in k],[v for k,v in a.items() if k.startswith('MBJ_xMG_GFP_LPS_')]),
 'GSE255658_WT_24h':([v for k,v in c.items() if meta[k]['genotype']=='WT' and meta[k]['treatment']=='vehicle'],[v for k,v in c.items() if meta[k]['genotype']=='WT' and meta[k]['treatment']=='LPS']),
 'GSE241858_WT_2h':([v for k,v in b.items() if k.startswith('CTRL_') and k.endswith('_UNTR')],[v for k,v in b.items() if k.startswith('CTRL_') and k.endswith('_LPS')])}
assert [tuple(map(len,g)) for g in groups.values()]==[(3,3),(3,5),(5,5),(4,3)]
with (out/'threshold_sensitivity.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['cohort','threshold_rule','control_n','lps_n','control_positive','lps_positive','difference_percentage_points'])
 for name,(ctrl,lps) in groups.items():
  for t in [0,1,2,5,10]:
   check=(lambda x:x>0) if t==0 else (lambda x:x>=t)
   n=sum(map(check,ctrl));m=sum(map(check,lps))
   w.writerow([name,'>0' if t==0 else '>='+str(t),len(ctrl),len(lps),n,m,round(100*(m/len(lps)-n/len(ctrl)),3)])
print({k:(v[0],v[1]) for k,v in groups.items()})
