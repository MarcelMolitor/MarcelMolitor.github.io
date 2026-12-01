"""MODEL-15 regression benchmark. Python 3 standard library only."""
import math
import json
from cb2_repro01 import analytic

EXPECTED = [[[31,3,5,1],[0,37,0,3],[3,1,32,4],[0,24,0,16]],[[32,4,3,1],[0,37,0,3],[0,0,35,5],[0,18,0,22]],[[32,3,5,0],[0,36,0,4],[0,0,35,5],[0,14,0,26]],[[33,2,4,1],[0,36,0,4],[0,0,35,5],[0,12,0,28]]]
TIMES=(1,2,6,24)
SD=(None,.2,.1,.05)
FREE=((0,2,4),(0,1,2,4),(0,2,3,4),(0,1,2,3,4))
LO=(.04,.05,.06,.1,.5); HI=(.6,1.6,.9,2,1.5)
STARTS=((.15,.2,.25,1,1),(.08,.7,.15,.4,1),(.3,1,.5,1.4,1))

class RNG:
    def __init__(self): self.state=20261205
    def uniform(self):
        self.state=(1664525*self.state+1013904223)%2**32
        return (self.state+.5)/2**32
    def normal(self): return math.sqrt(-2*math.log(self.uniform()))*math.cos(2*math.pi*self.uniform())

def prediction(t,p):
    r,i,k,g,c=p
    R,Y=analytic(t,r,i,k,-g)
    return R,Y,c*g*R

def fit(obs,idx,sd,cal):
    def loss(p):
        v=0.
        for t,x in zip(TIMES,obs):
            R,Y,Z=prediction(t,p)
            v+=((x[0]-R)/.05)**2+((x[1]-Y)/.2)**2+((x[2]-Z)/.1)**2
        if sd is not None: v+=((cal-p[4])/sd)**2
        return v
    best=(math.inf,math.inf)
    for start in STARTS:
        p=list(start)
        for j, fixed in ((1,.2),(3,1)):
            if j not in idx: p[j]=fixed
        v=loss(p); step=.7
        for _ in range(240):
            if step<=1e-4: break
            improved=False
            for j in idx:
                for sign in (-1,1):
                    q=p.copy(); q[j]=max(LO[j],min(HI[j],p[j]*math.exp(sign*step)))
                    w=loss(q)
                    if w<v-1e-10: p,v,improved=q,w,True
            if not improved: step*=.5
        if v<best[0]: best=(v,step)
    return best

def run():
    rng=RNG(); matrices=[[[0]*4 for _ in range(4)] for _ in SD]; nc=[0]*4
    for z,(i,g) in enumerate(((.2,1),(.73,1),(.2,.43),(.73,.63))):
        for n in range(40):
            c=(.7,1,1.3)[n//9%3]
            p=((.091,.183,.267)[n%3],i,(.163,.287,.417)[n//3%3],g,c)
            obs=[tuple(v+rng.normal()*s for v,s in zip(prediction(t,p),(.05,.2,.1))) for t in TIMES]
            e=rng.normal()
            for d,sd in enumerate(SD):
                scores=[]
                for idx in FREE:
                    v,step=fit(obs,idx,sd,c+(sd or 0)*e)
                    nc[d]+=step>1e-4
                    scores.append(v+len(idx)*math.log(13 if sd else 12))
                matrices[d][z][min(range(4),key=scores.__getitem__)]+=1
    return {'matrices':matrices,'above_tolerance':nc,'matches_published':matrices==EXPECTED and nc==[0]*4}

if __name__=='__main__':
    result=run(); print(json.dumps(result,indent=2)); raise SystemExit(0 if result['matches_published'] else 1)
