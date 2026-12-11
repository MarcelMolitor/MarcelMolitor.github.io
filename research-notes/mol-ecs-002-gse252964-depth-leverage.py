"""MOL-ECS-002: exact conditional overlap arithmetic from archived GSE252964 margins.
Not a biological inference or a raw-data replication. No external dependencies.
"""
import argparse
import json
from fractions import Fraction
from math import comb
from pathlib import Path

BASE = Path(__file__).resolve().parent
SOURCE = BASE / "mol-ecs-002-gse252964-codetection-results.json"
OUT = BASE / "mol-ecs-002-gse252964-depth-leverage-results.json"

def distribution(b):
    n, a, g = (b[key] for key in ("n", "cnr2", "gpr55"))
    assert 0 <= a <= n and 0 <= g <= n
    assert max(0, a+g-n) <= b["both"] <= min(a,g)
    denominator = comb(n, g)
    return [Fraction(comb(a,k)*comb(n-a,g-k),denominator)
            if k<=a and g-k<=n-a else Fraction(0) for k in range(g+1)]

def convolve(a,b):
    c = [Fraction(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return c

def summarize(bins):
    pmf = [Fraction(1)]
    for b in bins:
        pmf = convolve(pmf, distribution(b))
    assert sum(pmf) == 1
    observed = sum(b["both"] for b in bins)
    expected = sum(Fraction(b["cnr2"]*b["gpr55"],b["n"]) for b in bins)
    assert expected == sum(i*p for i,p in enumerate(pmf))
    return dict(n=sum(b["n"] for b in bins), observed=observed, expected=float(expected),
                p_zero_reference=float(pmf[0]),
                p_at_most_observed_reference=float(sum(pmf[:observed+1])),
                p_at_least_observed_reference=float(sum(pmf[observed:])),
                pmf_reference=[float(x) for x in pmf])

def calculate(data):
    out = {"source_archive_sha256":data["sha256"],"interpretation":"conditional fixed-margin descriptive reference; not biological p-values","pools":{}}
    for name,pool in data["pools"].items():
        bins=pool["depth_stratified"]["bins"]
        total=summarize(bins)
        q=pool["qc200"]["1"]
        for key in ("n","cnr2","gpr55","both"):
            assert sum(b[key] for b in bins)==q[key]
        assert abs(total["expected"]-pool["depth_stratified"]["expected"])<1e-12
        assert abs(total["p_zero_reference"]-pool["depth_stratified"]["p_zero_reference"])<1e-12
        out["pools"][name]={"unstratified":{f"{sel}_{t}":summarize([pool[sel][t]])
            for sel in ("all","qc200","qc500","core5") for t in ("1","2")},
            "depth_stratified":total,
            "highest_bin_expected_share":(bins[-1]["cnr2"]*bins[-1]["gpr55"]/bins[-1]["n"])/total["expected"],
            "leave_one_bin_out":{str(i+1):summarize([b for j,b in enumerate(bins) if j!=i]) for i in range(len(bins))}}
    return out

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input",type=Path,default=SOURCE)
    p.add_argument("--output",type=Path,default=OUT)
    args=p.parse_args()
    out=calculate(json.loads(args.input.read_text()))
    args.output.write_text(json.dumps(out,indent=2)+"\n")
    print("Exact PMFs normalized; archived margins and references reconciled for both pools.")

if __name__=="__main__":
    main()
