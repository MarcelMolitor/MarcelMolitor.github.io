#!/usr/bin/env python3
"""Conditional random-placement benchmark, not a biological hypothesis test."""
import json, math, sys
from pathlib import Path

def overlap_pmf(n, a, b):
    assert 0 <= a <= n and 0 <= b <= n
    assert a+b <= n # holds for the sparse detection data
    p0 = math.prod((n-b-i)/(n-i) for i in range(a))
    p = [p0]
    for k in range(min(a,b)):
        p.append(p[k]*(a-k)*(b-k)/((k+1)*(n-a-b+k+1)))
    return p

def convolve(a,b):
    out=[0.0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out

def main(root):
    groups={}
    for acc in ("GSE139193","GSE133433"):
        data=json.loads((root/(acc.lower()+"-single-cell-results.json")).read_text())
        for sample,s in data["samples"].items():
            key=acc+" "+(s["condition"] if acc=="GSE139193" else "xenograft")
            t=s["thresholds"]["1000" if acc=="GSE139193" else "1000_markers_0"]
            groups.setdefault(key,[]).append((t["eligible_barcodes"],t["GPR55_positive"],t["CNR2_positive"],t["both_positive"]))
    out={}
    for key,rows in groups.items():
        pmf=[1.]
        for n,a,b,obs in rows:
            assert 0<=obs<=min(a,b)
            pmf=convolve(pmf,overlap_pmf(n,a,b))
        assert abs(sum(pmf)-1)<1e-9
        out[key]={"samples":len(rows),"expected":sum(a*b/n for n,a,b,_ in rows),
            "observed":sum(o for _,_,_,o in rows),"hypothetical_probability_zero":pmf[0],
            "hypothetical_probability_at_least_two":sum(pmf[2:]),"probability_sum":sum(pmf)}
    print(json.dumps(out,indent=2))
if __name__=="__main__":
    main(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent)
