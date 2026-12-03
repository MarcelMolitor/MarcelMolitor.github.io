"""Post hoc sample-level robustness of descriptive contrasts; no inference."""
import json
from pathlib import Path
from statistics import median
from itertools import product

root = Path(__file__).resolve().parent
data = json.loads((root / "gse139193-single-cell-results.json").read_text())
out = {"scope": "Post hoc, same study; sample-level descriptive contrasts only; no independent validation.", "thresholds": {}}
for threshold in ("500", "1000", "2000"):
    result = {}
    for gene in ("GPR55", "CNR2"):
        groups = {c: [s["thresholds"][threshold][gene+"_aggregate_cpm"] for s in data["samples"].values() if s["condition"] == c] for c in ("transplanted", "in_vitro")}
        a, b = groups.values()
        pairs = [x-y for x,y in product(a,b)]
        loo = [median(a[:i]+a[i+1:])-median(b) for i in range(len(a))] + [median(a)-median(b[:i]+b[i+1:]) for i in range(len(b))]
        result[gene] = {"median_difference_cpm": median(a)-median(b), "pairwise_positive": sum(x>0 for x in pairs), "pairwise_total": len(pairs), "pairwise_difference_range_cpm": [min(pairs),max(pairs)], "leave_one_out_difference_range_cpm": [min(loo),max(loo)], "leave_one_out_positive": sum(x>0 for x in loo), "leave_one_out_total": len(loo)}
    out["thresholds"][threshold] = result
print(json.dumps(out, indent=2))
