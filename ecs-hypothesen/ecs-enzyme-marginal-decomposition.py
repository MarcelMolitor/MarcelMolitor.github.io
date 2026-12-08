"""Reproduce descriptive aggregate decomposition; no biological inference."""
import json, pathlib, math, sys
source = pathlib.Path(__file__).with_name("ecs-enzyme-codetection-marginal-audit.json")
rows = []
for r in json.loads(source.read_text())["results"]:
    d, f = r["discovery"], r["followup"]
    def rates(x):
        n = x["n"]
        a,b = x["marginals"]
        j = x["joint"]
        assert 0 < j <= min(a,b) <= max(a,b) <= n
        assert a+b-j <= n
        return j/n, (a/n)*(b/n)
    dj,dm = rates(d)
    fj,fm = rates(f)
    J,M,E = fj/dj,fm/dm,(fj/fm)/(dj/dm)
    assert math.isclose(J,M*E,rel_tol=1e-12)
    rows.append(dict(depth=r["depth"],pair="-".join(r["pair"]),discovery_joint_rate=dj,followup_joint_rate=fj,joint_rate_ratio=J,marginal_product_ratio=M,unstratified_enrichment_discovery=dj/dm,unstratified_enrichment_followup=fj/fm,enrichment_ratio=E))
expected=json.loads(pathlib.Path(__file__).with_suffix(".json").read_text())["results"]
assert len(rows)==len(expected)
for a,b in zip(rows,expected):
    assert a.keys()==b.keys()
    for k in a:
        assert math.isclose(a[k],b[k],rel_tol=1e-12) if isinstance(a[k],float) else a[k]==b[k], k
print(json.dumps(rows,indent=2))
print("Verified",len(rows),"aggregate identities and archived values",file=sys.stderr)
