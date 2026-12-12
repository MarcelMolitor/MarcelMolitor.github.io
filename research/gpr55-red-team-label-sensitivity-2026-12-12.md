# GPR55 red-team audit — 2026-12-12

Source: [stored benchmark values and LOO analysis](gpr55-loo-sensitivity-2026-12-12.md), blob 120ae4429ea0e0ebb3ef6c3a039a05543500e73f. No new coordinate extraction.

Enumerated all 84 assignments of three of nine structures to the high-distance group. For each assignment calculate min(high)-max(low). Also calculate half the observed full-set gap: the uniform per-distance perturbation bound below which the original separation cannot disappear (strict inequality). This is arithmetic sensitivity, not a coordinate uncertainty estimate.

```json
[
  {
    "n": "M274-F239",
    "g": 1.1193618784131747,
    "margin": 0.5596809392065873,
    "assignments": 84,
    "positive": 1,
    "atLeast": 1
  },
  {
    "n": "R119-Y288",
    "g": 1.2409718109105903,
    "margin": 0.6204859054552951,
    "assignments": 84,
    "positive": 1,
    "atLeast": 1
  }
]
```

Reproduction: for each descriptor iterate itertools.combinations(range(9),3), compute min(v[i] for i in group)-max(v[i] for i in range(9) if i not in group). Count positive gaps and gaps at least the observed gap. The unique positive assignment is mathematically expected for distinct sorted values; this is not evidence of novelty or a valid inferential p-value. Labels and descriptors were selected on the existing ensemble, structures are not exchangeable independent biological replicates, and apo/state annotations require verification. The comparator retains a larger full-set gap. Do not claim M274 superiority, activation prediction, or mechanism. Next gate: verify annotations and publication/construct grouping, freeze descriptors and evaluate independent structures.
