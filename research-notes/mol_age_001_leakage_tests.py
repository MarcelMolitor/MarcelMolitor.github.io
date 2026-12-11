"""Synthetic regression tests; never fit biological outcomes."""
import numpy as np
import json
from unittest.mock import patch
import mol_age_001_paired_synthetic as m
rng=np.random.default_rng(108)
x=rng.poisson(30,(20,250))
ids=[f"synthetic_{i:04d}" for i in range(250)]
y=np.repeat([0,1],10)
sex=np.tile([0,1],10)
folds=[[i,i+10] for i in range(10)]
original=m.predict
def trace(counts):
    calls=[]
    def record(features,labels,tr,te):
        p=original(features,labels,tr,te)
        calls.append((tuple(te),features[tr].copy(),p.copy()))
        return p
    with patch.object(m,"predict",side_effect=record):
        result=m.evaluate(counts,ids,ids[:9],y,sex,n_panels=8,folds=folds)
    return result,calls
r,a=trace(x)
r2,b=trace(x)
assert r==r2 and len(a)==len(b)==100
assert all(u[0]==v[0] and np.array_equal(u[1],v[1]) and np.array_equal(u[2],v[2]) for u,v in zip(a,b))
changed=x.copy()
changed[folds[0]]+=1000
_,c=trace(changed)
# First fold: training features, including matched control selections, cannot change.
assert all(u[0]==v[0] and np.array_equal(u[1],v[1]) for u,v in zip(a[:10],c[:10]))
assert not np.array_equal(a[0][2],c[0][2])
try:
    m.evaluate(x[:,:108],ids[:108],ids[:9],y,sex,n_panels=1,folds=folds)
except ValueError as e:
    assert "Insufficient control genes" in str(e)
else:raise AssertionError("Expected candidate shortage rejection")
print(json.dumps({"synthetic_only":True,"tests_passed":3,"tests":["deterministic repeated predictions","first-fold training feature invariance to held-out expression perturbation","insufficient candidate rejection"],"limitation":"Eight control panels per fold for regression testing only; no independent review or biological validation."},indent=2))
