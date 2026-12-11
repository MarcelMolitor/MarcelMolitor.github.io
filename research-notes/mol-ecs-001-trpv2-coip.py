import sys,zipfile,csv,io,json,hashlib
import numpy as np
from scipy.stats import t
p=sys.argv[1]
out={"sha256":hashlib.sha256(open(p,"rb").read()).hexdigest(),"panels":{}}
with zipfile.ZipFile(p) as z:
 for panel in ("6A","6B"):
    rows=np.array(list(csv.reader(io.StringIO(z.read("Fig "+panel+".csv").decode("latin1"))))[1:],float)
    assert rows.shape==(3,8) and np.all(rows>0)
    results={}
    for label,y in [("log2_coip_input",np.log2(rows[:,1::2]/rows[:,::2])),("log2_coip_only",np.log2(rows[:,1::2]))]:
      d=y[:,3]-y[:,2]-y[:,1]+y[:,0]
      m=d.mean(); h=t.ppf(.975,2)*d.std(ddof=1)/np.sqrt(3)
      results[label]={"row_contrasts":d.tolist(),"mean":float(m),"ci95_conditional":[float(m-h),float(m+h)],"fold_interaction":float(2**m),"positive_rows":int(sum(d>0))}
    out["panels"][panel]=results
print(json.dumps(out,indent=2))
