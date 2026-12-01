"""MODEL-04: deterministic discrete factorial sensitivity, no measured data."""
from itertools import product
from math import exp, expm1
from statistics import mean
import csv
import sys

GRIDS = {
  "baseline": [
    [
      0.075,
      0.15,
      0.3
    ],
    [
      0.1,
      0.2,
      0.4
    ],
    [
      0.125,
      0.25,
      0.5
    ],
    [
      -0.5,
      -1,
      -2
    ]
  ],
  "narrow_gain": [
    [
      0.075,
      0.15,
      0.3
    ],
    [
      0.1,
      0.2,
      0.4
    ],
    [
      0.125,
      0.25,
      0.5
    ],
    [
      -0.9,
      -1,
      -1.1
    ]
  ],
  "wide_trafficking": [
    [
      0.03,
      0.15,
      0.75
    ],
    [
      0.04,
      0.2,
      1
    ],
    [
      0.125,
      0.25,
      0.5
    ],
    [
      -0.5,
      -1,
      -2
    ]
  ]
}
TIMES = (0.5, 6, 24, 72)

def response(t, p):
    r, i, k, b = p
    lam = r + i
    q = r / lam
    term = t * exp(-k*t) if abs(k-lam)<1e-10 else (exp(-lam*t)-exp(-k*t))/(k-lam)
    return b*(q*(-expm1(-k*t))/k+(1-q)*term)

def analyze(grid, t):
    points = list(product(*grid))
    values = [response(t,p) for p in points]
    m = mean(values)
    v = mean((y-m)**2 for y in values)
    first = [mean((mean(y for p,y in zip(points,values) if p[j]==level)-m)**2
                  for level in levels)/v for j,levels in enumerate(grid)]
    return [*first,1-sum(first)]

if __name__ == "__main__":
    w=csv.writer(sys.stdout)
    w.writerow(["scenario","hours","recycling","internalization","decay","gain","interaction"])
    for name, grid in GRIDS.items():
        for t in TIMES:
            w.writerow([name,t,*analyze(grid,t)])
