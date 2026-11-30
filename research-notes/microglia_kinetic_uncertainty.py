"""Synthetic calcium weight recovery with unknown kinetic parameters.
Grid search profiles two desensitization rates; all other kinetics fixed.
No biological calibration or donor inference.
"""
import json
import numpy as np
from microglia_time_model import simulate
from microglia_signal_model import downstream

TRUTH=np.array([.2,1.,.5])
TRUE_RATES=(.12,.06)
TRAIN=[(0,0),(1,0),(0,1),(1,1)]
HOLDOUT=[(.3,.3),(3,3),(3,.3)]

def matrix(conditions,d1,d2):
    columns=[]
    for j in range(3):
        weights=tuple(float(i==j) for i in range(3))
        column=[]
        for a,b in conditions:
            p=downstream(simulate(c1=a,c2=b,d1=d1,d2=d2),ca_weights=weights)
            column.extend(q["calcium_response"] for q in p[::20])
        columns.append(column)
    return np.array(columns).T

def study(repeats=100,seed=20261130):
    rng=np.random.default_rng(seed)
    train=matrix(TRAIN,*TRUE_RATES)
    holdout=matrix(HOLDOUT,*TRUE_RATES)@TRUTH
    candidates=[]
    for d1 in (.06,.09,.12,.15,.18):
        for d2 in (.03,.045,.06,.075,.09):
            x=matrix(TRAIN,d1,d2)
            candidates.append((d1,d2,x,np.linalg.pinv(x),matrix(HOLDOUT,d1,d2)))
    noise=rng.normal(size=(len(train),repeats))
    report={}
    for sd in (0.,.005,.02,.05):
        Y=(train@TRUTH)[:,None]+sd*noise
        fits=[]
        for d1,d2,x,pinv,h in candidates:
            beta=pinv@Y
            rss=np.sum((Y-x@beta)**2,axis=0)
            prediction_error=np.sqrt(np.mean((h@beta-holdout[:,None])**2,axis=0))
            fits.append((beta,rss,prediction_error))
        best=np.argmin(np.array([f[1] for f in fits]),axis=0)
        fixed=next(i for i,c in enumerate(candidates) if c[:2]==TRUE_RATES)
        wrong=next(i for i,c in enumerate(candidates) if c[:2]==(.06,.09))
        outcomes={}
        for label,chosen in (("profiled",best),("known",np.full(repeats,fixed)),("misspecified",np.full(repeats,wrong))):
            values=np.array([fits[i][0][2,j] for j,i in enumerate(chosen)])
            errors=np.array([fits[i][2][j] for j,i in enumerate(chosen)])
            outcomes[label]={"interaction_median":float(np.median(values)),
                "interaction_p05":float(np.quantile(values,.05)),
                "interaction_p95":float(np.quantile(values,.95)),
                "interaction_rmse":float(np.sqrt(np.mean((values-TRUTH[2])**2))),
                "median_holdout_rmse":float(np.median(errors)),
                "true_rate_pair_selected_fraction":float(np.mean(chosen==fixed))}
        report[str(sd)]=outcomes
    return {"scope":"Synthetic conditional grid profiling; only two desensitization rates unknown, true rates included in grid, same generating and fitting model, independent Gaussian noise, no biological inference.",
        "seed":seed,"repeats_per_noise":repeats,"candidate_rate_pairs":len(candidates),"train_observations":len(train),"holdout_observations":len(holdout),
        "true_rates":TRUE_RATES,"truth":TRUTH.tolist(),"results":report}

def self_test():
    x=matrix(TRAIN,*TRUE_RATES)
    assert x.shape==(52,3) and np.linalg.matrix_rank(x)==3
    assert np.allclose(np.linalg.lstsq(x,x@TRUTH,rcond=None)[0],TRUTH)
    r=study(repeats=3)
    assert r["results"]["0.0"]["profiled"]["interaction_rmse"]<1e-8
    assert r["results"]["0.0"]["profiled"]["median_holdout_rmse"]<1e-8
    assert r["results"]["0.0"]["misspecified"]["median_holdout_rmse"]>1e-6

if __name__=="__main__":
    self_test()
    print(json.dumps(study(),indent=2,allow_nan=False))
