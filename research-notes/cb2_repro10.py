"""Synthetic CB2 cAMP benchmarks MODEL-29–33; standard library only."""
import math, itertools, json, argparse, unittest
DESIGNS=((30,40,45,60),(30,45,60,75),(30,40,60,90),(20,30,60,75),(30,40,45,75,90,120))
GRID=[list(itertools.product((.369,.397,.425),(5,10,15),z)) for z in ((35,40,45),(.75,1,1.5))]
def pulse(t,d,tau):
    x=(t-d)/tau
    return x*math.exp(1-x) if x>0 else 0.
def curve(f,a,d,z,t):
    def I(s): return a*pulse(s,d,30-d)
    if f==0: return 100*(1+I(60)*pulse(t,z,60-z)-I(t))
    return 100*(1-(I(t) if t<=30 else a*((1+math.cos(math.pi*(t-30)/30))/2)**z if t<60 else 0))
class RNG:
    def __init__(self,seed): self.seed=seed
    def u(self):
        self.seed=(1664525*self.seed+1013904223)%2**32
        return (self.seed+.5)/2**32
    def normal(self): return math.sqrt(-2*math.log(self.u()))*math.cos(2*math.pi*self.u())
def sensitivity():
    return {t:sum(abs(curve(0,a,d,s,t)-curve(1,a,d,r,t)) for a,d,s,r in itertools.product((.369,.397,.425),(5,10,15),(35,40,45),(.75,1,1.5)))/81 for t in (35,40,45,50,55,65,75,90,120)}
def scores(pred,y,rho):
    c=rho/(1-rho+len(y)*rho)
    best=[float('inf'),float('inf')]
    for p in pred:
        r=[v-w for v,w in zip(p,y)]; s=sum(v*v for v in r); g=s-c*sum(r)**2
        best[0]=min(best[0],s); best[1]=min(best[1],g)
    return best
def benchmark(model,quick=False):
    rng=RNG(20261201 if model==32 else 20261202)
    for ts in DESIGNS[:1] if quick else DESIGNS:
        pred=[[tuple(curve(f,*x,t) for t in ts) for x in GRID[f]] for f in (0,1)]
        for sd in (2,5,10):
            for rho in ((0,) if model==32 else (0,.5,.8)):
                hits=[[0.,0.],[0.,0.]]; n=0
                for f in (0,1):
                    for p in (pred[f] if model==32 else [None]):
                        for _ in range((5 if quick else 100) if model==32 else (20 if quick else 1000)):
                            if model==32: y=[v+sd*rng.normal() for v in p]
                            else:
                                a=.369+.056*rng.u(); d=5+10*rng.u(); z=35+10*rng.u() if f==0 else .75+.75*rng.u(); b=rng.normal()
                                y=[curve(f,a,d,z,t)+sd*(math.sqrt(rho)*b+math.sqrt(1-rho)*rng.normal()) for t in ts]
                            s=[scores(ps,y,rho) for ps in pred]
                            for j in (0,1): hits[j][f]+=.5 if abs(s[0][j]-s[1][j])<1e-10 else int(s[f][j]<s[1-f][j])
                            n+=1
                yield dict(times=ts,sd=sd,rho=rho,n=n,hits=hits)
class Tests(unittest.TestCase):
    def test_pulse(self): self.assertEqual(pulse(3,0,3),1); self.assertEqual(pulse(10,10,20),0)
    def test_anchors(self):
        for f in (0,1):
            for x in GRID[f]:
                self.assertAlmostEqual(curve(f,*x,30),100*(1-x[0])); self.assertAlmostEqual(curve(f,*x,60),100)
    def test_model29(self): self.assertAlmostEqual(100*(1+.397-pulse(60,10,20)*.397),117.55433160526833)
    def test_model30(self): self.assertAlmostEqual(curve(1,.397,10,1,40)-curve(0,.397,10,40,40),6.343900785887,places=9)
    def test_model31(self): self.assertAlmostEqual(sensitivity()[45],6.981265789666565,places=9)
    def test_rng(self): self.assertEqual(RNG(1).u(),(1015568748+.5)/2**32)
    def test_gls(self): self.assertEqual(scores([(1,2)],(0,0),0),[5,5]); self.assertAlmostEqual(scores([(1,2)],(0,0),.5)[1],2)
    def test_smoke(self):
        for model in (32,33):
            for row in benchmark(model,True):
                self.assertTrue(all(0<=sum(h)<=row['n'] for h in row['hits']))
                if row['rho']==0: self.assertEqual(*row['hits'])
if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--benchmark',type=int,choices=(32,33)); args=parser.parse_args()
    if args.benchmark: print(json.dumps(list(benchmark(args.benchmark)),indent=2))
    else: unittest.main(argv=['cb2_repro10'],verbosity=2)
