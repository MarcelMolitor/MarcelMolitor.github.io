"""Post hoc descriptive transfer of ABHD6 baseline association."""
import json,sys,hashlib,math
from pathlib import Path
import numpy as np
from scipy.stats import rankdata
import openpyxl
p=Path(sys.argv[1]);a=json.loads(Path(sys.argv[2]).read_text())
assert a['sha256']==hashlib.sha256(p.read_bytes()).hexdigest()
w=openpyxl.load_workbook(p,read_only=True,data_only=True)
it=w['sample_annotations'].values;h=next(it);meta={r[0]:dict(zip(h,r)) for r in it}
batches={}
for g in ('MGLL','ABHD6','ABHD12'):
    for t,ids in a['genes'][g]['group_sample_ids'].items():
        for n,v in zip(ids,a['genes'][g]['groups'][t]['cpm'],strict=True):
            m=meta[n];assert m['genotype']=='WT' and m['title'].split(',')[1]==t
            b=batches.setdefault(m['batch'],{}).setdefault(g,{})
            assert t not in b;b[t]=v
assert len(batches)==5 and all(set(t)=={'LPS','IFN','Untreated'} for b in batches.values() for t in b.values())
def rho(a,b):
    return float(np.corrcoef(rankdata(a),rankdata(b))[0,1])
out={'scope':'Post hoc batch-level descriptive transfer; no donor inference or prediction validation.','input_sha256':a['sha256'],'n_batches':len(batches),'results':{}}
for p in (.1,.5,1.):
    y=np.array([[math.log2(b[g]['LPS']+p)-math.log2(b[g]['IFN']+p) for g in ('MGLL','ABHD6','ABHD12')]+[math.log2(b['ABHD6']['Untreated']+p)] for b in batches.values()])
    scores={'full':(y[:,0]-y[:,1]-y[:,2])/3,'without_ABHD6':(y[:,0]-y[:,2])/2,'negative_ABHD6':-y[:,1]}
    out['results'][str(p)]={k:{'rho':rho(y[:,3],z),'leave_one_batch_out_range':[min(rho(np.delete(y[:,3],i),np.delete(z,i)) for i in range(5)),max(rho(np.delete(y[:,3],i),np.delete(z,i)) for i in range(5))]} for k,z in scores.items()}
print(json.dumps(out,indent=2,allow_nan=False))
