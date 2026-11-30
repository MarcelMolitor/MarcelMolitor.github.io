"""Conditional linear identifiability of synthetic response weights, not biological evidence."""
import json
import numpy as np
from microglia_time_model import simulate
from microglia_signal_model import downstream

def design(conditions, signal="calcium_response", tau=2.):
    columns=[]
    for j in range(3):
        weights=tuple(float(i==j) for i in range(3))
        column=[]
        for a,b in conditions:
            points=simulate(c1=a,c2=b)
            response=downstream(points,tau_ca=tau,tau_erk=tau,ca_weights=weights,erk_weights=weights)
            column.extend(p[signal] for p in response[::4])
        columns.append(column)
    return np.array(columns).T

def recover(X, truth, noise=0., seed=20261130):
    rng=np.random.default_rng(seed)
    y=X@truth+rng.normal(0,noise,len(X))
    fit,_,rank,s=np.linalg.lstsq(X,y,rcond=None)
    return {"rank":int(rank),"singular_values":s.tolist(),"condition_number":float(s[0]/s[-1]) if rank==X.shape[1] else None,
            "estimate":fit.tolist(),"rmse":float(np.sqrt(np.mean((X@fit-y)**2)))}

def study():
    truth=np.array([.2,1.,.5])
    designs={"combined_only":[(1,1)],"factorial":[(0,0),(1,0),(0,1),(1,1)],"factorial_multiple_doses":[(0,0),(.3,0),(0,.3),(.3,.3),(1,0),(0,1),(1,1),(3,3)]}
    result={}
    for name,conditions in designs.items():
        X=design(conditions)
        exact=recover(X,truth)
        estimates=[recover(X,truth,.02,seed=20261130+i)["estimate"] for i in range(100)]
        result[name]={"n_timepoints":len(X),"noiseless":exact,"noise_sd":.02,
          "empirical_p05":np.quantile(estimates,.05,axis=0).tolist(),"empirical_median":np.median(estimates,axis=0).tolist(),
          "empirical_p95":np.quantile(estimates,.95,axis=0).tolist()}
    return {"scope":"Synthetic conditional calcium weight recovery; kinetics known and fixed; independent Gaussian noise assumed. Not full nonlinear or biological identifiability.","truth":truth.tolist(),"designs":result}

def self_test():
    X=design([(0,0),(1,0),(0,1),(1,1)])
    truth=np.array([.2,1.,.5])
    r=recover(X,truth)
    assert r["rank"]==3 and np.allclose(r["estimate"],truth)
    assert recover(design([(1,0)]),truth)["rank"]==1
    assert recover(X,truth,.02)==recover(X,truth,.02)
    assert recover(X,truth)["rmse"]<1e-10

if __name__=="__main__":
    self_test()
    print(json.dumps(study(),indent=2))
