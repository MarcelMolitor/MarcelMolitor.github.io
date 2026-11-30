"""BIO-010 contact kernel. Input: curated JSON, generic position -> list of heavy atom XYZ coordinates in Angstrom. No structural parsing or mapping is implied."""
import math
import json
import argparse

def validate(data):
    for pos, atoms in data.items():
        if not isinstance(atoms, list) or not atoms:
            raise ValueError(f"Missing coordinates: {pos}; omit unobservable positions")
        for xyz in atoms:
            if len(xyz) != 3 or not all(isinstance(v, (int,float)) and math.isfinite(v) for v in xyz):
                raise ValueError(f"Invalid coordinate: {pos}")

def distances(data, anchor, shared):
    return {p: min(math.dist(a,b) for a in data[anchor] for b in data[p])
            for p in sorted(shared) if p != anchor}

def compare(a,b,anchor,cutoffs=(4.0,4.5,5.0)):
    validate(a); validate(b)
    shared = set(a) & set(b)
    if anchor not in shared:
        raise ValueError("Anchor must be observed in both structures")
    da,db = distances(a,anchor,shared),distances(b,anchor,shared)
    out = []
    for c in cutoffs:
        x = {p for p,d in da.items() if d <= c}
        y = {p for p,d in db.items() if d <= c}
        union = x | y
        out.append(dict(cutoff=c,count_a=len(x),count_b=len(y),shared=sorted(x&y),
                        only_a=sorted(x-y),only_b=sorted(y-x),union_count=len(union),
                        jaccard=len(x&y)/len(union) if union else None))
    return dict(anchor=anchor,distances_a=da,distances_b=db,
                excluded_a=sorted(set(a)-shared),excluded_b=sorted(set(b)-shared),comparisons=out)

def self_test():
    a={"6.48":[[0,0,0]],"3.36":[[4,0,0]],"5.51":[[5,0,0]],"7.53":[[1,0,0]]}
    b={"6.48":[[0,0,0]],"3.36":[[4.5,0,0]],"5.51":[[5,0,0]]}
    r=compare(a,b,"6.48")
    assert r["comparisons"][0]["only_a"] == ["3.36"]
    assert r["comparisons"][1]["jaccard"] == 1
    assert r["comparisons"][2]["union_count"] == 2
    assert r["excluded_a"] == ["7.53"]
    assert compare(a,b,"6.48",(1,))["comparisons"][0]["jaccard"] is None
    assert compare({"x":[[0,0,0],[1,0,0]],"y":[[3,0,0]]},{"x":[[0,0,0]],"y":[[3,0,0]]},"x")["distances_a"]["y"] == 2
    print("Six synthetic assertions passed")

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--self-test",action="store_true")
    p.add_argument("--input")
    args=p.parse_args()
    if args.self_test: self_test()
    elif args.input:
        with open(args.input,encoding="utf-8") as f: d=json.load(f)
        print(json.dumps(compare(d["a"],d["b"],d["anchor"]),indent=2,allow_nan=False))
    else: p.error("Specify --self-test or --input")
