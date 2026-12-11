"""MOL-AGE-001 bulk pilot: synthetic-only test entrypoint.
Real outcome fitting remains gated by provenance and author-approved protocol.
"""
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import balanced_accuracy_score, roc_auc_score

def predict(x, y, tr, te):
    scaler = StandardScaler().fit(x[tr])
    model = LogisticRegression(C=1, penalty="l2", solver="lbfgs",
                               class_weight="balanced", max_iter=2000)
    model.fit(scaler.transform(x[tr]), y[tr])
    return model.predict_proba(scaler.transform(x[te]))[0, 1]

def evaluate(counts, ids, panel, y, sex, n_panels=1000):
    counts=np.asarray(counts,dtype=float)
    ids=np.asarray(ids,dtype=str)
    y=np.asarray(y,dtype=int)
    sex=np.asarray(sex,dtype=float).reshape(-1,1)
    assert counts.shape==(len(y),len(ids))
    assert len(set(ids))==len(ids) and len(panel)==9 and len(set(panel))==9
    assert np.isfinite(counts).all() and (counts>=0).all()
    assert (counts.sum(axis=1)>0).all() and set(y)=={0,1}
    x=np.log1p(counts/counts.sum(axis=1,keepdims=True)*1e6)
    target=np.array([list(ids).index(g) for g in panel])
    scores=np.zeros(len(y)); baseline=scores.copy()
    controls=np.zeros((n_panels,len(y)))
    for i in range(len(y)):
        tr=np.flatnonzero(np.arange(len(y))!=i); te=[i]
        var=x[tr].var(axis=0)
        if np.any(var[target]==0):
            raise ValueError("Zero training variance in ECS target")
        eligible=np.flatnonzero((var>0)&~np.isin(np.arange(len(ids)),target))
        if len(eligible)<100: raise ValueError("Insufficient control genes")
        features=np.column_stack([x[tr].mean(axis=0),(counts[tr]>0).mean(axis=0)])
        z=StandardScaler().fit(features[np.r_[eligible,target]]).transform(features)
        pools=[]
        for t in target:
            dist=np.linalg.norm(z[eligible]-z[t],axis=1)
            pools.append(eligible[np.lexsort((ids[eligible],dist))[:100]])
        scores[i]=predict(x[:,target],y,tr,te)
        baseline[i]=predict(sex,y,tr,te)
        rng=np.random.default_rng(42+i)
        for k in range(n_panels):
            selected=[]
            for pool in pools:
                available=pool[~np.isin(pool,selected)]
                selected.append(int(rng.choice(available)))
            assert len(set(selected))==9 and not np.isin(selected,target).any()
            controls[k,i]=predict(x[:,selected],y,tr,te)
    ba=lambda p:float(balanced_accuracy_score(y,p>0.5))
    b=ba(scores); cb=np.array([ba(p) for p in controls])
    q=float(np.quantile(cb,.95,method="linear"))
    return {"balanced_accuracy":b,"auroc":float(roc_auc_score(y,scores)),
            "sex_baseline_ba":ba(baseline),"sex_baseline_auroc":float(roc_auc_score(y,baseline)),
            "control_count":n_panels,"control_ba_p95":q,
            "descriptive_exceedance":float((1+(cb>=b).sum())/(1+n_panels)),
            "pilot_threshold_met":bool(b>=.70 and b>q)}

if __name__=="__main__":
    import json
    rng=np.random.default_rng(7)
    ids=[f"synthetic_{i:04d}" for i in range(250)]
    y=np.repeat([0,1],10); sex=np.tile([0,1],10)
    counts=rng.poisson(30,size=(20,250))
    counts[y==1,:9]+=80
    result=evaluate(counts,ids,ids[:9],y,sex,n_panels=1000)
    assert result["control_count"]==1000
    assert result["balanced_accuracy"]>=.7
    try:
        evaluate(np.column_stack([np.zeros(20),counts[:,1:]]),ids,ids[:9],y,sex,1)
    except ValueError as e:
        assert "Zero training variance" in str(e)
    else:
        raise AssertionError("Expected constant target failure")
    print(json.dumps({"synthetic_only":True,"result":result,"constant_target_test":"passed"},indent=2))
