# GPR55 internal leave-one-out sensitivity analysis — 2026-12-12

Exploratory working note, not a release-ready report. Source: stored gpr55_activation_benchmark.csv, library file libfile_9f2c3519b9f88191a29744b3a6ae2f3e. No fresh coordinate extraction. Groups follow the benchmark split (first three vs remaining six, including apo); not a validated activation classifier. Descriptors were selected using existing data, so held-out predictions are not independent validation.

## Reproduction (Python 3, standard library)

```python
ids = ['9TC7','9TC8','9IYA','9TC9','9GE2','9GE3','8ZX4','8ZX5','9IY8']
rows = [["M274-F239",[10.209830018173635,10.221602075995715,10.271629812254728,9.07993507686042,8.80566033866853,9.03856658989689,8.752676504932642,9.09046813976046,9.028361811535918]],["R119-Y288",[14.90097906179322,14.739428618504842,14.622335381189965,13.016406608584422,12.213275768605255,12.45947326334463,12.355785770237356,13.381363570279374,12.258611911631755]]]
for name, values in rows:
    for i, x in enumerate(values):
        a = [y for j,y in enumerate(values) if j < 3 and j != i]
        b = [y for j,y in enumerate(values) if j >= 3 and j != i]
        gap = min(a)-max(b)
        threshold = (min(a)+max(b))/2
        print(name, ids[i], gap, (x > threshold) == (i < 3))
```

## Results (computed in JavaScript using equivalent logic)

| Descriptor | Held out | Training gap (angstrom) | Correct group |
|---|---|---:|---|
| M274-F239 | 9TC7 | 1.131134 | true |
| M274-F239 | 9TC8 | 1.119362 | true |
| M274-F239 | 9IYA | 1.119362 | true |
| M274-F239 | 9TC9 | 1.119362 | true |
| M274-F239 | 9GE2 | 1.119362 | true |
| M274-F239 | 9GE3 | 1.119362 | true |
| M274-F239 | 8ZX4 | 1.119362 | true |
| M274-F239 | 8ZX5 | 1.129895 | true |
| M274-F239 | 9IY8 | 1.119362 | true |
| R119-Y288 | 9TC7 | 1.240972 | true |
| R119-Y288 | 9TC8 | 1.240972 | true |
| R119-Y288 | 9IYA | 1.358065 | true |
| R119-Y288 | 9TC9 | 1.240972 | true |
| R119-Y288 | 9GE2 | 1.240972 | true |
| R119-Y288 | 9GE3 | 1.240972 | true |
| R119-Y288 | 8ZX4 | 1.240972 | true |
| R119-Y288 | 8ZX5 | 1.605929 | true |
| R119-Y288 | 9IY8 | 1.240972 | true |

Both descriptors: 9/9 internal assignments. Minimum gaps 1.119362 and 1.240972 angstrom respectively. R119-Y288 retains the larger minimum gap. Limitations: small selected ensemble, shared experimental provenance, construct and ligand confounding, descriptor selection leakage, apo grouping. Next: verify state annotations, freeze rules and evaluate genuinely unseen structures; no mechanistic or novelty claim.
