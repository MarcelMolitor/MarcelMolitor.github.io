"""Synthetic global screening; rank correlations are not variance decomposition."""
import json
import math
import random
import statistics
from microglia_sensitivity_model import BASE, metrics

def ranks(xs):
    order=sorted(range(len(xs)),key=xs.__getitem__)
    out=[0.]*len(xs)
    i=0
    while i<len(xs):
        j=i+1
        while j<len(xs) and xs[order[j]]==xs[order[i]]: j+=1
        for k in range(i,j): out[order[k]]=(i+j-1)/2+1
        i=j
    return out

def spearman(x,y):
    a,b=ranks(x),ranks(y)
    if min(statistics.pvariance(a),statistics.pvariance(b))==0: return None
    return statistics.correlation(a,b)

def design(n,seed,fraction=.5):
    if not isinstance(n,int) or not 2<=n<=10000 or not 0<fraction<1:
        raise ValueError("Invalid design")
    rng=random.Random(seed)
    columns={}
    for k,v in BASE.items():
        u=[(i+rng.random())/n for i in range(n)]
        rng.shuffle(u)
        columns[k]=[v*(1-fraction+2*fraction*x) for x in u]
    return [{k:columns[k][i] for k in BASE} for i in range(n)]

def screen(n=512,seed=20261130):
    samples=design(n,seed)
    responses=[metrics(p) for p in samples]
    assert all(math.isfinite(v) for row in responses for v in row.values())
    return {"scope":"Synthetic Latin hypercube screening, independent uniform ranges +/-50% of arbitrary baseline; marginal Spearman associations, not causal effects or Sobol indices",
            "n":n,"seed":seed,"ranges":{k:[v*.5,v*1.5] for k,v in BASE.items()},
            "outputs":{m:{"min":min(q[m] for q in responses),"median":statistics.median(q[m] for q in responses),"max":max(q[m] for q in responses),
                          "spearman":{k:spearman([p[k] for p in samples],[q[m] for q in responses]) for k in BASE}} for m in responses[0]}}
def self_test():
    assert ranks([3,1,1])==[3,1.5,1.5]
    assert math.isclose(spearman([1,2,3],[3,2,1]),-1)
    assert spearman([1,1],[1,2]) is None
    x=design(16,123)
    assert x==design(16,123) and x!=design(16,124)
    for k,v in BASE.items():
        assert sorted(int((p[k]/v-.5)*16) for p in x)==list(range(16))
    r=screen(16,123)
    assert r==screen(16,123)
    assert len(r["outputs"])==4
    assert all(v is None or abs(v)<=1.000000000001 for o in r["outputs"].values() for v in o["spearman"].values())

if __name__=="__main__":
    self_test()
    print(json.dumps({"primary":screen(),"repeat":screen(seed=20261131)},indent=2))
