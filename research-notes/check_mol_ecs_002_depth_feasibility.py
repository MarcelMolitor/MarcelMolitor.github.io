import json, math, re
from pathlib import Path
root=Path(__file__).parent
s=(root/'MOL-ECS-002-HARMONIZED-RESULT-01.md').read_text(encoding='utf-8')
rows=re.findall(r'^\| (PM\d+|MA\d+|SC\d+B?) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$',s,re.M)
assert len(rows)==8
ref=json.loads((root/'MOL-ECS-002-depth-feasibility-2026-12-08.json').read_text())
for key,start in [('qc',1),('depth',5)]:
    nsum=0; expected=0.; lp=0.; informative=0
    for row in rows:
        n,a,b,both=map(int,row[start:start+4]); assert both==0 and a+b<=n
        nsum+=n; expected+=a*b/n; lp+=sum(math.log1p(-a/(n-i)) for i in range(b)); informative+=bool(a and b)
    actual=dict(total=nsum,expected=expected,p_zero=math.exp(lp),p_at_least_one=-math.expm1(lp),informative=informative)
    for k,v in actual.items(): assert math.isclose(v,ref[key][k],rel_tol=1e-12,abs_tol=1e-12),(key,k,v)
    print(key,actual)
