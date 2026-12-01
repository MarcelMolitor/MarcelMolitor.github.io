"""Reproduce VALID-05 from adjacent approximate Fig. 2 CSV; standard library."""
import csv
import json
import math
from pathlib import Path

LO=(0,.001,0,.001,0,.001,0)
HI=(1,15,1,30,1.5,20,6)
BASE=(.1/.28,.28,.3,5,1.5*.7/1.1,1.1,1)
MODELS=(("N",(0,1,2,3),{4:0,5:1,6:0}),
        ("I",(0,1,2,3,4,5),{6:0}),
        ("D",tuple(range(7)),{}))


def predict(x,t):
    v,l,a,m,P,k,d=x
    V=v+(1-v)*math.exp(-l*t)
    A=a+(1-a)*math.exp(-m*t)
    S=V+1.5*v*(1-math.exp(-l*t))
    U=P*(-math.expm1(-k*max(0,t-d)))
    return (100*V,100*A,100*(A+U)/S)


def run():
    with Path(__file__).with_name("cb2-valid03-fig2-approx.csv").open(newline="") as f:
        rows=[r for r in csv.DictReader(f) if float(r["time_h"])>0]
    times=[float(r["time_h"]) for r in rows]
    obs=[tuple(float(r[k]) for k in ("A_vehicle_pct_basal","A_agonist_pct_basal","B_agonist_pct_vehicle")) for r in rows]
    assert times==[.5,1,2,4,6]
    seed=20261225
    def rand():
        nonlocal seed
        seed=(1664525*seed+1013904223)%2**32
        return seed/2**32
    def loss(x,idx):
        return sum(sum((v-o)**2 for v,o in zip(predict(x,times[j]),obs[j])) for j in idx)
    def fit(active,fixed,idx):
        best=None
        for n in range(40):
            x=list(BASE) if n==0 else [a+(b-a)*rand() for a,b in zip(LO,HI)]
            for j,v in fixed.items(): x[j]=v
            s=loss(x,idx)
            step=[.15*(b-a) for a,b in zip(LO,HI)]
            for _ in range(3000):
                moved=False
                for j in active:
                    for sign in (-1,1):
                        y=x.copy()
                        y[j]=max(LO[j],min(HI[j],x[j]+sign*step[j]))
                        z=loss(y,idx)
                        if z<s-1e-10: x,s,moved=y,z,True
                if not moved: step=[v*.5 for v in step]
                if max(step[j] for j in active)<1e-6: break
            if best is None or s<best[0]: best=(s,x)
        return best
    result=[]
    idx=list(range(5))
    for name,active,fixed in MODELS:
        s,x=fit(active,fixed,idx)
        folds=[]
        for j in idx:
            _,y=fit(active,fixed,[i for i in idx if i!=j])
            folds.append({"time":times[j],"prediction":predict(y,times[j]),"sse":loss(y,[j]),"parameters":y})
        result.append({"model":name,"train_rmse":math.sqrt(s/15),"cv_rmse":math.sqrt(sum(f["sse"] for f in folds)/15),"parameters":x,"folds":folds})
    return result


if __name__=="__main__":
    result=run()
    print(json.dumps(result,indent=2))
    expected=((11.10216,11.72724),(3.45055,7.64903),(3.18610,9.36092))
    for r,(a,b) in zip(result,expected):
        if abs(r["train_rmse"]-a)>.02 or abs(r["cv_rmse"]-b)>.1:
            raise SystemExit("Reproduction tolerance exceeded: "+r["model"])
