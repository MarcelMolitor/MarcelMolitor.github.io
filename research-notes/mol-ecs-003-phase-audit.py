import math,csv,itertools
def step(n,c,t,kon,koff,model):
    rate=koff+(kon*c if model=='saturating' else 0)
    eq=kon*c/rate
    return eq+(n-eq)*math.exp(-rate*t),eq*t+(n-eq)*(-math.expm1(-rate*t))/rate
def run(p,kon,koff,model,phase):
    w=8/p
    n=area=0.
    for _ in range(p):
        for c in ([1,0] if phase=='leading' else [0,1]):
            n,a=step(n,c,w,kon,koff,model)
            area+=a
    return n,area/16,area+n/koff
rows=[]
for model,kon,koff,p,phase in itertools.product(['saturating','linear'],[.25,1,4],[.1,.5,2],[1,2,4,8,16,32],['leading','trailing']):
    n,m,a=run(p,kon,koff,model,phase)
    rows.append(dict(model=model,kon=kon,koff=koff,pulses=p,phase=phase,terminal=n,mean=m,full_area=a,calcium_auc=8))
assert len(rows)==216
assert all(abs(r['full_area']-8*r['kon']/r['koff'])<1e-10 for r in rows if r['model']=='linear')
for model,kon,koff,p in itertools.product(['saturating','linear'],[.25,1,4],[.1,.5,2],[1,2,4,8,16,32]):
    a,b=[r['full_area'] for r in rows if (r['model'],r['kon'],r['koff'],r['pulses'])==(model,kon,koff,p)]
    assert abs(a-b)<1e-10
with open('phase_audit.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
