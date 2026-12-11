import json,itertools
# Approximate graphical summaries of Taylor et al. Fig 5C, not digitized raw values.
# vehicle medium, vehicle PTX, agonist medium, agonist PTX
data={'JWH133':(1.0,.5,2.7,1.3),'HU308':(1.0,.5,2.7,1.35)}
def f(x):return (x[3]-x[1])-(x[2]-x[0])
out={}
for name,v in data.items():
 results={}
 for e in (0,.05,.1,.2,.25):
  c=[f(tuple(a+b for a,b in zip(v,d))) for d in itertools.product((-e,e),repeat=4)]
  results[str(e)]=[round(min(c),3),round(max(c),3)]
 out[name]={'contrast':round(f(v),3),'bounds':results}
assert out['JWH133']['contrast']==-.9
print(json.dumps(out,indent=2))
