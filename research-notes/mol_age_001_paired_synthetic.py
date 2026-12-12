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
    return model.predict_proba(scaler.transform(x[te]))[:, 1]

def evaluate(counts, ids, panel, y, sex, n_panels=1000, folds=None):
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
    if folds is None: folds=[[i] for i in range(len(y))]
    # Validate the entire partition before any model is fitted.
    folds = [list(fold) for fold in folds]
    if not folds or any(not fold for fold in folds):
        raise ValueError("Empty validation fold")
    if any(isinstance(j, (bool, np.bool_)) or not isinstance(j, (int, np.integer))
           for fold in folds for j in fold):
        raise ValueError("Fold indices must be integers")
    if sorted(j for fold in folds for j in fold) != list(range(len(y))):
        raise ValueError("Folds must partition all samples exactly once")
    for te in folds:
        tr = np.setdiff1d(np.arange(len(y)), te)
        if set(y[tr]) != {0, 1}:
            raise ValueError("Training fold must contain both age groups")
    for i,te in enumerate(folds):
        tr=np.setdiff1d(np.arange(len(y)),te)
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
        scores[te]=predict(x[:,target],y,tr,te)
        baseline[te]=predict(sex,y,tr,te)
        rng=np.random.default_rng(42+i)
        for k in range(n_panels):
            selected=[]
            for pool in pools:
                available=pool[~np.isin(pool,selected)]
                selected.append(int(rng.choice(available)))
            assert len(set(selected))==9 and not np.isin(selected,target).any()
            controls[k,te]=predict(x[:,selected],y,tr,te)
    ba=lambda p:float(balanced_accuracy_score(y,p>0.5))
    b=ba(scores); cb=np.array([ba(p) for p in controls])
    q=float(np.quantile(cb,.95,method="linear"))
    return {"balanced_accuracy":b,"auroc":float(roc_auc_score(y,scores)),
            "sex_baseline_ba":ba(baseline),"sex_baseline_auroc":float(roc_auc_score(y,baseline)),
            "control_count":n_panels,"control_ba_p95":q,
            "descriptive_exceedance":float((1+(cb>=b).sum())/(1+n_panels)),
            "pilot_threshold_met":bool(b>=.70 and b>q)}


if __name__=="__main__":
    import json,warnings
    from sklearn.exceptions import ConvergenceWarning
    warnings.simplefilter("error",ConvergenceWarning)
    ids=[f"synthetic_{i:04d}" for i in range(250)]
    y=np.repeat([0,1],10); sex=np.tile([0,1],10)
    folds=[[i,i+10] for i in range(10)]
    assert all(sex[a]==sex[b] and y[a]!=y[b] for a,b in folds)
    results={}
    for signal in (False,True):
        counts=np.random.default_rng(7).poisson(30,size=(20,250))
        if signal: counts[y==1,:9]+=80
        results[str(signal)]={"loo":evaluate(counts,ids,ids[:9],y,sex),
                              "paired":evaluate(counts,ids,ids[:9],y,sex,folds=folds)}
        assert results[str(signal)]["paired"]["sex_baseline_ba"]==.5
    print(json.dumps({"synthetic_only":True,"signal_present_key":results,"note":"Single seeded null and positive scenarios; no calibration or biological validation."},indent=2))
