"""Area-level descriptive audit of eLife 56502 Fig 5E source data."""
import openpyxl,sys,csv,statistics,hashlib
from pathlib import Path
p=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
w=openpyxl.load_workbook(p,read_only=True,data_only=True)
days=['Baseline','Day 1','Day 2','Day 3','Day 7','Day 10','Day 14']
data={}
for sheet,metric in [('Figure 5E-% Active','percent_active'),('Figure 5E-Signal Area','signal_area')]:
 a=list(w[sheet].values);assert [r[0] for r in a[2:]]==days
 for compartment,cols in [('somata',range(1,10)),('processes',range(11,20))]:
  assert [a[1][i] for i in cols]==[f'Area {j}' for j in range(1,10)]
  data[metric,compartment]={r[0]:[float(r[i]) for i in cols] for r in a[2:]}
with (out/'day_summary.csv').open('w',newline='') as f:
 cw=csv.writer(f);cw.writerow(['metric','compartment','day','n_area_labels','median','median_change_vs_baseline','higher','lower','tied'])
 for (metric,comp),d in data.items():
  for day,v in d.items():
   dif=[x-y for x,y in zip(v,d['Baseline'])]
   cw.writerow([metric,comp,day,len(v),statistics.median(v),statistics.median(dif),sum(x>0 for x in dif),sum(x<0 for x in dif),sum(x==0 for x in dif)])
print('input sha256',hashlib.sha256(p.read_bytes()).hexdigest())
print('4 metric-compartment series, 7 days, 9 area labels each')
