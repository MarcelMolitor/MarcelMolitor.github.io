"""Synthetic-only calibration, seeds 100–109; no biological data."""
import json
import warnings
import numpy as np
from scipy.stats import binomtest
from sklearn.exceptions import ConvergenceWarning
from mol_age_001_paired_synthetic import evaluate

warnings.simplefilter("error", ConvergenceWarning)
ids=[f"synthetic_{i:04d}" for i in range(250)]
y=np.repeat([0,1],10)
sex=np.tile([0,1],10)
folds=[[i,i+10] for i in range(10)]
assert all(sex[a]==sex[b] and y[a]!=y[b] for a,b in folds)
results=[]
for seed in range(100,110):
    counts=np.random.default_rng(seed).poisson(30,size=(20,250))
    result=evaluate(counts,ids,ids[:9],y,sex,n_panels=1000,folds=folds)
    results.append({"seed":seed,**result})
    print(json.dumps(results[-1]),flush=True)
k=sum(r["pilot_threshold_met"] for r in results)
ci=binomtest(k,len(results)).proportion_ci(confidence_level=.95,method="exact")
print(json.dumps({"synthetic_only":True,"null_results":results,"threshold_passes":k,"n":len(results),"fraction":k/len(results),"exact_95_ci":[ci.low,ci.high],"limitation":"Ten synthetic realizations only; not a calibrated biological p-value or proof of exchangeability."},indent=2))
