"""Descriptive feature extraction from published group-mean ratio traces."""
import csv,sys,openpyxl,hashlib
from pathlib import Path
from calcium_metrics import features
p=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
w=openpyxl.load_workbook(p,read_only=True,data_only=True)
panels={'Fig.1B':('ADP','Fluo-4/Fura-Red',120),'Fig.1D':('ADP','Salsa6f',100),'Fig.1E':('ATP','Fluo-4/Fura-Red',60),'Fig.1F':('UTP','Fluo-4/Fura-Red',120)}
with (out/'trace_features.csv').open('w',newline='') as f:
 cw=csv.writer(f);cw.writerow(['panel','stimulus','sensor','group','onset_s','end_s','threshold','peak_relative_ratio','positive_AUC_s','duration_above_threshold_s','mean_trace_crossings'])
 for sh,(stim,sensor,onset) in panels.items():
  d=[(r[2],r[4],r[7]) for r in w[sh].values if all(isinstance(r[i],(int,float)) for i in [2,4,7])]
  d=[r for r in d if r[0]<=onset+300]
  t=[r[0] for r in d];assert t[0]==0 and t[-1]==onset+300 and onset in t
  for group,i in [('WT',1),('TREM2 KO',2)]:
   for th in [.25,.5]:
    res=features(t,[r[i] for r in d],onset,th)
    cw.writerow([sh,stim,sensor,group,onset,t[-1],th,*res.values()])
print(hashlib.sha256(p.read_bytes()).hexdigest())
