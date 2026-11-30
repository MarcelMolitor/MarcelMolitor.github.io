"""Equal observation budget comparison; conditional synthetic calcium model only."""
import json
import numpy as np
from microglia_identifiability import design

TRUTH=np.array([.2,1.,.5])
CONDITIONS={"combined_only":[(1,1)],"factorial":[(0,0),(1,0),(0,1),(1,1)],
            "multiple_doses":[(0,0),(.3,0),(0,.3),(.3,.3),(1,0),(0,1),(1,1),(3,3)]}
def budget_design(conditions,budget=48):
    if budget%len(conditions) or budget//len(conditions)>61 or budget//len(conditions)<2:
        raise ValueError("Invalid balanced observation budget")
    times=np.rint(np.linspace(0,60,budget//len(conditions))).astype(int)
    X=design(conditions)
    assert X.shape==(61*len(conditions),3)
    return X[np.concatenate([61*i+times for i in range(len(conditions))])]

def study(budget=48,repeats=500,seed=20261130):
    rng=np.random.default_rng(seed)
    errors=rng.standard_normal((budget,repeats))
    result={}
    for name,conditions in CONDITIONS.items():
        X=budget_design(conditions,budget)
        s=np.linalg.svd(X,compute_uv=False)
        rank=int(np.linalg.matrix_rank(X))
        scenarios={}
        for sd in (.005,.02,.05):
            Y=(X@TRUTH)[:,None]+sd*errors
            estimates=np.linalg.lstsq(X,Y,rcond=None)[0].T
            e=estimates[:,2]-TRUTH[2]
            scenarios[str(sd)]={"interaction_median":float(np.median(estimates[:,2])),
                "interaction_p05":float(np.quantile(estimates[:,2],.05)),
                "interaction_p95":float(np.quantile(estimates[:,2],.95)),
                "interaction_rmse":float(np.sqrt(np.mean(e**2)))}
        result[name]={"observations":len(X),"conditions":len(conditions),"rank":rank,
            "condition_number":float(s[0]/s[-1]) if rank==3 else None,"noise_scenarios":scenarios}
    return {"scope":"Synthetic known-kinetics calcium weight recovery. Equal observations, not equal biological cost. Independent Gaussian errors, shared random draws for comparison, no biological inference.","budget":budget,"repeats_per_scenario":repeats,"seed":seed,"truth":TRUTH.tolist(),"designs":result}

def self_test():
    for conditions in CONDITIONS.values():
        X=budget_design(conditions)
        assert X.shape==(48,3)
        assert np.linalg.matrix_rank(X)==3
        assert np.allclose(np.linalg.lstsq(X,X@TRUTH,rcond=None)[0],TRUTH)
    assert study(repeats=5)==study(repeats=5)
    try: budget_design(CONDITIONS["multiple_doses"],47)
    except ValueError: pass
    else: raise AssertionError("Invalid budget accepted")

if __name__=="__main__":
    self_test()
    print(json.dumps(study(),indent=2))
