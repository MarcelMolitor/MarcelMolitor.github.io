#!/usr/bin/env python3
"""MOL-ECS-001 supplemental descriptive audit, 2026-12-16.
Download the authors' DATA_SET IJMS / Fig 4 tab as CSV and pass its path.
Source: https://docs.google.com/spreadsheets/d/1WDWqlu1bTOljJ9stgt_zyQclW8hvW6kwSCeORXhsQck/edit#gid=1315000582
No raw values redistributed. No inferential p-values or biological replication claim.
"""
import csv
import itertools
import math
import statistics
import sys
from fractions import Fraction


def rank(rows):
    a = [[Fraction(x) for x in row] for row in rows]
    p = 0
    for j in range(len(a[0])):
        i = next((i for i in range(p, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[i], a[p] = a[p], a[i]
        q = a[p][j]
        a[p] = [x/q for x in a[p]]
        for k in range(len(a)):
            if k != p:
                d = a[k][j]
                a[k] = [x-d*y for x,y in zip(a[k],a[p])]
        p += 1
        if p == len(a):
            break
    return p


def design_audit():
    rows = [[1,a,s,t,a*s,a*t,s*t,a*s*t]
            for a,s,t in itertools.product((0,1), repeat=3)]
    extended = [r+[r[3],r[5],r[6],r[7]] for r in rows]
    observed = [[1,a,s,a*s] for a,s in ((0,0),(0,1),(1,1))]
    actual = (rank(rows),rank(extended),rank(observed),
              rank(observed+[[1,1,0,0]]))
    assert actual == (8,8,3,4)
    print("SMM-189 ranks (elapsed / augmented duration): 8/8, 8/12")
    print("GSE250616 ranks (observed / complete): 3/4, 4/4")


def descriptive_audit(path):
    groups = {}
    with open(path, newline="", encoding="utf-8-sig") as f:
        sample = f.read(4096)
        f.seek(0)
        dialect = csv.Sniffer().sniff(sample, delimiters=",;\t")
        for r in csv.DictReader(f, dialect=dialect):
            if not any(r.values()):
                continue
            g, t = r["Genotype"].strip(), r["Treatment"].strip()
            x = float(r["NO"].strip().replace(",","."))
            if not math.isfinite(x):
                raise ValueError("Nonfinite measurement")
            groups.setdefault((g,t),[]).append(x)
    expected = {(g,t) for g in ("WT","Tg")
                for t in ("CTRL","KT172","LPS","LPS_KT172")}
    if set(groups) != expected or any(len(a)!=5 for a in groups.values()):
        raise ValueError("Expected eight cells, five values per cell")
    m = statistics.mean
    for k in sorted(groups):
        print(k, len(groups[k]), f"mean={m(groups[k]):.3f}",
              f"sample_SD={statistics.stdev(groups[k]):.3f}")
    w,c,t,u = (groups[k] for k in (("WT","LPS"),("WT","LPS_KT172"),
                                      ("Tg","LPS"),("Tg","LPS_KT172")))
    wt,tg = m(c)-m(w),m(u)-m(t)
    did = tg-wt
    def omit(a,i):
        return m(a[:i]+a[i+1:])
    sensitivity = [omit(u,l)-omit(t,k)-omit(c,j)+omit(w,i)
                   for i,j,k,l in itertools.product(range(5), repeat=4)]
    basal = (m(groups["Tg","KT172"])-m(groups["Tg","CTRL"])
             -m(groups["WT","KT172"])+m(groups["WT","CTRL"]))
    print(f"WT {wt:.3f}; Tg {tg:.3f}; difference {did:.3f} uM")
    print(f"Omissions {len(sensitivity)}: {min(sensitivity):.4f} to {max(sensitivity):.4f}")
    print(f"Unstimulated {basal:.3f}; post hoc three-way {did-basal:.3f}")
    print("Descriptive only; DAGL inhibition is not selective CB2 intervention.")


if __name__ == "__main__":
    design_audit()
    if len(sys.argv)>1:
        descriptive_audit(sys.argv[1])
    else:
        print("Provide Fig 4 CSV to reproduce individual-value contrasts.")
