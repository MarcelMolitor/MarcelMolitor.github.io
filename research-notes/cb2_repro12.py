"""Synthetic MODEL-39–45 reference implementation (standard library)."""
import math, itertools, argparse, json, unittest
LO=(8,18,28,55); HI=(12,22,32,65)
DESIGNS=((10,20,30,40,45,60),(30,35,40,42.5,45,60),(30,40,42.5,45,50,60),(10,20,30,35,40,45,50,60))
X=list(itertools.product(*[(l,(l+h)/2,h) for l,h in zip(LO,HI)]))
H=(.369,.397,.425)
def g(t,k): return t/k*math.exp(1-t/k)
def pars(x):
    s,i,m,r=x; R=g(m,i)*(1/i-1/m)/(g(m,s)*(1/s-1/m)); a=1/(g(m,i)-R*g(m,s)); b=a*R
    return a,b,b*g(r,s)/(a*g(r,i))
def basis(x,f,ts):
    s,i,m,r=x; a,b,q=pars(x); result=[]
    for t in ts:
        z=max(0,t-m)/(r-m)
        D=1 if f==-1 else 1/(1+(1/q-1)*z*z) if f==3 else math.exp(math.log(q)*z**(1.5,2,3)[f])
        result.append(100*(b*g(t,s)-a*g(t,i)*D))
    return result
class RNG:
    def __init__(self,seed): self.seed=seed
    def u(self):
        self.seed=(1664525*self.seed+1013904223)%2**32
        return (self.seed+.5)/2**32
    def normal(self): return math.sqrt(-2*math.log(self.u()))*math.cos(2*math.pi*self.u())
def sse(b,h,y): return sum((h*v-o)**2 for v,o in zip(b,y))
def profile(b,y):
    h=max(.369,min(.425,sum(v*o for v,o in zip(b,y))/sum(v*v for v in b)))
    return sse(b,h,y)
def grid(ts): return [[(x,basis(x,f,ts)) for x in X] for f in range(4)]
def fit(y,f,ts,gr,continuous=False):
    old=min(sse(b,h,y) for x,b in gr for h in H)
    if not continuous: return old
    ranked=sorted([(profile(b,y),j,x) for j,(x,b) in enumerate(gr)])
    best=ranked[0][0]
    for score,_,start in ranked[:2]:
        x=list(start); step=[(h-l)/4 for l,h in zip(LO,HI)]
        for _ in range(100):
            moved=False
            for j in range(4):
                for sign in (-1,1):
                    z=x.copy(); z[j]=max(LO[j],min(HI[j],x[j]+sign*step[j])); q=profile(basis(z,f,ts),y)
                    if q<score-1e-10: x=z; score=q; moved=True
            if not moved: step=[v/2 for v in step]
            if all(v/(h-l)<1e-5 for v,l,h in zip(step,LO,HI)): break
        best=min(best,score)
    return old,best
def credit(scores,f):
    w=[i for i,s in enumerate(scores) if s-min(scores)<1e-9]
    return 1/len(w) if f in w else 0
def sensitivity():
    rows=[]
    for t in (35,37.5,40,42.5,45,47.5,50,55,60):
        spreads=[]
        for x in X:
            vals=[basis(x,f,[t])[0] for f in range(4)]
            spreads.extend(h*(max(vals)-min(vals)) for h in H)
        rows.append((t,min(spreads),sum(spreads)/len(spreads),max(spreads)))
    return rows
def benchmark45(n=100):
    rng=RNG(20261210); ts=DESIGNS[-1]; gr=grid(ts)
    for sd in (0,2,5):
        hits=[0.,0.]; better=worse=0; sums=[0.,0.]
        for f in range(4):
            for _ in range(n):
                x=[l+(h-l)*rng.u() for l,h in zip(LO,HI)]; h=.369+.056*rng.u()
                y=[h*v+sd*rng.normal() for v in basis(x,f,ts)]
                fits=[fit(y,k,ts,gr[k],True) for k in range(4)]
                c=[credit([v[k] for v in fits],f) for k in range(2)]
                for k in range(2): hits[k]+=c[k]; sums[k]+=fits[f][k]
                better+=c[1]>c[0]; worse+=c[1]<c[0]
        yield dict(sd=sd,hits=hits,better=better,worse=worse,mean_true_sse=[v/(4*n) for v in sums])
def benchmark_grid(model,n=None):
    rng=RNG(20261208 if model==43 else 20261209); grids=[grid(ts) for ts in DESIGNS]; union=sorted(set(itertools.chain(*DESIGNS)))
    if model==43:
        truths=list(itertools.product(X,H))*2
        for ts,gr in zip(DESIGNS,grids):
            for sd in (0,2,5):
                hits=0; count=0
                for f in range(4):
                    for x,h in truths[:n]:
                        y=[h*v+sd*rng.normal() for v in basis(x,f,ts)]; hits+=credit([fit(y,k,ts,gr[k]) for k in range(4)],f); count+=1
                yield dict(times=ts,sd=sd,hits=hits,n=count)
    else:
        n=600 if n is None else n
        for sd in (0,2,5):
            hits=[0.]*4
            for f in range(4):
                for _ in range(n):
                    x=[l+(h-l)*rng.u() for l,h in zip(LO,HI)]; h=.369+.056*rng.u(); y=dict(zip(union,[h*v+sd*rng.normal() for v in basis(x,f,union)]))
                    for j,(ts,gr) in enumerate(zip(DESIGNS,grids)):
                        hits[j]+=credit([fit([y[t] for t in ts],k,ts,gr[k]) for k in range(4)],f)
            yield dict(sd=sd,hits=hits,n=4*n)
class Tests(unittest.TestCase):
    def test_base(self): self.assertAlmostEqual(100+.397*basis((10,20,30,60),-1,[60])[0],77.695651455089)
    def test_anchors(self):
        for x in X:
            for f in range(4):
                self.assertAlmostEqual(basis(x,f,[x[2]])[0],-100); self.assertAlmostEqual(basis(x,f,[x[3]])[0],0)
    def test_reference(self): self.assertAlmostEqual(100+.397*basis((10,20,30,60),1,[40])[0],75.42807312896697)
    def test_spread(self): self.assertAlmostEqual(sensitivity()[2][2],22.309647102238422)
    def test_profile(self): self.assertAlmostEqual(profile([1,2],[.4,.8]),0)
    def test_rng(self): self.assertEqual(RNG(1).u(),(1015568748+.5)/2**32)
    def test_fit(self):
        ts=DESIGNS[-1]; y=[.4*v for v in basis((9.1,19.2,29.3,59.4),1,ts)]; a,b=fit(y,1,ts,grid(ts)[1],True); self.assertLessEqual(b,a+1e-9)
    def test_smoke(self): self.assertEqual(len(list(benchmark45(1))),3)
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--benchmark',type=int,choices=(43,44,45)); p.add_argument('--n',type=int); a=p.parse_args()
    if a.benchmark: print(json.dumps(list(benchmark45(a.n or 100) if a.benchmark==45 else benchmark_grid(a.benchmark,a.n)),indent=2))
    else: unittest.main(argv=['cb2_repro12'],verbosity=2)
