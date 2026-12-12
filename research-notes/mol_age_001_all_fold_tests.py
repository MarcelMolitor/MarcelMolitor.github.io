"""Synthetic-only all-fold regression audit; not independent review."""
import json
import numpy as np
from unittest.mock import patch
import mol_age_001_paired_synthetic as m
from sklearn.exceptions import ConvergenceWarning
import warnings
warnings.simplefilter("error",ConvergenceWarning)
x=np.random.default_rng(108).poisson(30,(20,250))
ids=[f"synthetic_{i:04d}" for i in range(250)]
y=np.repeat([0,1],10)
sex=np.tile([0,1],10)
folds=[[i,i+10] for i in range(10)]
original=m.predict
def trace(counts):
    calls=[]
    def record(features,labels,tr,te):
        p=original(features,labels,tr,te)
        calls.append((tuple(te),features[tr].copy(),labels[tr].copy(),p.copy()))
        return p
    with patch.object(m,"predict",side_effect=record):
        m.evaluate(counts,ids,ids[:9],y,sex,n_panels=8,folds=folds)
    return calls
# Invalid configurations must fail before any fitting.
invalid_folds = [
    ("empty fold", [[]] + folds, "Empty validation fold"),
    ("duplicate sample", folds + [[0]], "partition"),
    ("missing sample", folds[:-1], "partition"),
    ("noninteger index", [[0.0, 10]] + folds[1:], "integers"),
    ("single-class training", [list(range(10)), list(range(10,20))], "both age groups"),
]
for name, bad, expected in invalid_folds:
    with patch.object(m, "predict", side_effect=AssertionError("unexpected fit")):
        try:
            m.evaluate(x,ids,ids[:9],y,sex,n_panels=1,folds=bad)
        except ValueError as exc:
            assert expected in str(exc), (name, str(exc))
        else:
            raise AssertionError(name)
base=trace(x)
assert len(base)==100
results=[]
for i,te in enumerate(folds):
    changed=x.copy()
    changed[te,:9]+=1000
    modified=trace(changed)
    a=base[i*10:(i+1)*10]; b=modified[i*10:(i+1)*10]
    assert all(u[0]==v[0]==tuple(te) and np.array_equal(u[1],v[1]) and np.array_equal(u[2],v[2]) for u,v in zip(a,b))
    results.append({"fold":i,"training_inputs_invariant":True,"model_calls_checked":len(a)})
print(json.dumps({"synthetic_only":True,"folds_passed":len(results),"invalid_fold_tests_passed":len(invalid_folds),"results":results,"limitation":"Synthetic perturbation test with eight control panels per fold; not exhaustive leakage proof or independent review. No biological outcomes fitted."},indent=2))
