"""Synthetic open-set benchmarks MODEL-34–36; standard library only."""
import argparse
import itertools
import json
import math
import unittest

TIMES=(30,40,45,75,90,120)

def pulse(t,d,tau):
    x=(t-d)/tau
    return x*math.exp(1-x) if x>0 else 0.

def curve(f,a,d,s,r,w,t):
    i=a*pulse(t,d,30-d)
    b=100*(1+a*pulse(60,d,30-d)*pulse(t,s,60-s)-i)
    c=100*(1-(i if t<=30 else a*((1+math.cos(math.pi*(t-30)/30))/2)**r if t<60 else 0))
    return (b,c,w*b+(1-w)*c,c-15*pulse(t,60,20))[f]

class RNG:
    def __init__(self,seed): self.seed=seed
    def u(self):
        self.seed=(1664525*self.seed+1013904223)%2**32
        return (self.seed+.5)/2**32
    def normal(self): return math.sqrt(-2*math.log(self.u()))*math.cos(2*math.pi*self.u())

def templates(ts):
    return [[tuple(curve(f,a,d,z if f==0 else 40,z if f==1 else 1,.5,t) for t in ts) for a,d,z in itertools.product((.369,.397,.425),(5,10,15),(35,40,45) if f==0 else (.75,1,1.5))] for f in (0,1)]

def sample(rng,ts,grid,f,sd,controls):
    a=.369+.056*rng.u(); d=5+10*rng.u(); s=35+10*rng.u(); r=.75+.75*rng.u(); w=.25+.5*rng.u()
    y=[curve(f,a,d,s,r,w,t)+sd*rng.normal() for t in ts]
    ss=[min(sum((v-o)**2 for v,o in zip(p,y)) for p in family) for family in grid]
    q=min(ss)/(sd*sd); pick=0 if ss[0]<ss[1] else 1
    if not controls: return (q,),pick
    z=[rng.normal()**2 for _ in range(32)]
    return (q,q/(sum(z[:8])/8),q/(sum(z)/32)),pick

def quantile(x): return sorted(x)[math.ceil(.95*len(x))-1]

def benchmark(model,quick=False):
    rng=RNG(20261203+model-34)
    n=20 if quick else 2000
    if model in (34,35):
        for ts in ((30,40,60,90),TIMES) if model==34 else (TIMES,):
            grid=templates(ts)
            for sd in (2,5,10):
                cal=[sample(rng,ts,grid,f,sd,model==35)[0] for f in (0,1) for _ in range(n)]
                th=[quantile(x) for x in zip(*cal)]
                stats=[]
                for f in range(4):
                    count=[0]*(1 if model==34 else 5); correct=0
                    for _ in range(n):
                        x,pick=sample(rng,ts,grid,f,sd,model==35)
                        pairs=[(x[0],th[0])] if model==34 else [(x[0],th[0]),(x[0]/.7**2,th[0]),(x[0]/1.3**2,th[0]),(x[1],th[1]),(x[2],th[2])]
                        for j,(v,h) in enumerate(pairs): count[j]+=v>h
                        correct+=x[0]<=th[0] and pick==f
                    stats.append(dict(rejected=count,accepted_correct=correct))
                yield dict(times=ts,sd=sd,n=n,thresholds=th,stats=stats)
    else:
        grid=templates(TIMES); groups=[]; all_scores=[]
        for sd in (2,3,5,7,10):
            cal=[sample(rng,TIMES,grid,f,sd,True)[0][1:] for f in (0,1) for _ in range(20 if quick else 1500)]
            all_scores.extend(cal); groups.append([quantile(x) for x in zip(*cal)])
        pooled=[quantile(x) for x in zip(*all_scores)]; robust=[max(x) for x in zip(*groups)]
        for sd in (1,2,4,6,8,10,15):
            stats=[]
            for f in range(4):
                count=[0]*4
                for _ in range(n):
                    (_,a,b),_=sample(rng,TIMES,grid,f,sd,True)
                    for j,v in enumerate((a>pooled[0],a>robust[0],b>pooled[1],b>robust[1])): count[j]+=v
                stats.append(count)
            yield dict(sd=sd,n=n,pooled=pooled,robust=robust,stats=stats)

class Tests(unittest.TestCase):
    def test_anchors(self):
        for f in range(4):
            self.assertAlmostEqual(curve(f,.397,10,40,1,.5,30),60.3)
            self.assertAlmostEqual(curve(f,.397,10,40,1,.5,60),100)
    def test_templates(self): self.assertEqual(list(map(len,templates(TIMES))),[27,27])
    def test_late(self): self.assertAlmostEqual(curve(3,.397,10,40,1,.5,80),85)
    def test_quantile(self): self.assertEqual(quantile(range(1,101)),95)
    def test_rng(self): self.assertEqual(RNG(1).u(),(1015568748+.5)/2**32)
    def test_smoke(self):
        for m,n in ((34,6),(35,3),(36,7)):
            rows=list(benchmark(m,True)); self.assertEqual(len(rows),n)
            for row in rows:
                self.assertEqual(len(row['stats']),4)
                if m==36: self.assertTrue(all(a<=b for a,b in zip(row['pooled'],row['robust'])))

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--benchmark',type=int,choices=(34,35,36)); p.add_argument('--quick',action='store_true'); a=p.parse_args()
    if a.benchmark: print(json.dumps(list(benchmark(a.benchmark,a.quick)),indent=2))
    else: unittest.main(argv=['cb2_repro11'],verbosity=2)
