"""MOL-ECS-001 MODEL-25–28: conditional pathway models, standard library."""
import math
import itertools
import unittest

A,M,P,K,T=.3433771,30.,.4524947,.4363188,2.5
TIMES=(.05,.1,.25,.5,1,2,3,4,6)
HS=(.5,1,2,4)

def surface(t,f):
    if not math.isfinite(t) or t<0 or not 0<=f<=1: raise ValueError('invalid time or delivery')
    return A+(1-A)*math.exp(-M*t)+f*P*(-math.expm1(-K*t))

def relative(t,f):
    v,l=.0309884,.1180752
    control=v+(1-v)*math.exp(-l*t)+1.5*v*(-math.expm1(-l*t))
    return 100*surface(t,f)/control

def basis(t,f,h):
    surface(t,f)
    if not math.isfinite(h) or h<=0: raise ValueError('invalid decay')
    H=-math.expm1(-h*t)/h
    def E(z):
        d=abs(h-z)
        return t*math.exp(-h*t) if d==0 else math.exp(-min(h,z)*t)*(-math.expm1(-d*t))/d
    J=(A+f*P)*H+(1-A)*E(M)-f*P*E(K)
    return J,T*H-J

def response(t,f,h,p,q):
    x,y=basis(t,f,h)
    return p*x+q*y

def rk4(t,f,h,p,q):
    n=max(1,math.ceil(t/.001)); dt=t/n; y=0.
    def rhs(s,z):
        x=surface(s,f); return -h*z+p*x+q*(T-x)
    for j in range(n):
        s=j*dt; a=rhs(s,y); b=rhs(s+dt/2,y+dt*a/2); c=rhs(s+dt/2,y+dt*b/2); d=rhs(s+dt,y+dt*c)
        y+=dt*(a+2*b+2*c+d)/6
    return y

def determinant(ts,h):
    rows=[basis(t,f,h) for t in ts for f in (0,1)]
    # Cauchy-Binet: stable sum of squared two-row minors.
    return sum((a*d-b*c)**2 for (a,b),(c,d) in itertools.combinations(rows,2))

def designs():
    schedules=list(itertools.combinations(TIMES,4))
    maxima=[max(determinant(ts,h) for ts in schedules) for h in HS]
    def score(ts): return min(math.sqrt(determinant(ts,h)/mx) for h,mx in zip(HS,maxima))
    return len(schedules),max(schedules,key=score),max((ts for ts in schedules if ts[0]<=.25),key=score),score((.25,3,4,6))

class Tests(unittest.TestCase):
    def test_initial(self): self.assertEqual(surface(0,1),1); self.assertEqual(response(0,1,2,1,.1),0)
    def test_model25(self): self.assertAlmostEqual(relative(6,1),143.46755,delta=1e-5); self.assertAlmostEqual(relative(6,0),64.57734,delta=1e-5)
    def test_model26(self): self.assertAlmostEqual(response(6,1,.25,1,.5),4.941031,delta=1e-6)
    def test_model27(self):
        for f,c,e in [(0,.279518,2.185479),(1,.464141,1.830161)]:
            self.assertAlmostEqual(response(6,f,2,1,.1),c,delta=1e-6); self.assertAlmostEqual(response(6,f,1,.1,1),e,delta=1e-6)
    def test_equal_weights(self):
        for t in TIMES: self.assertAlmostEqual(response(t,0,1,1,1),response(t,1,1,1,1))
    def test_design(self):
        n,b,e,s=designs(); self.assertEqual((n,b,e),(126,(2,3,4,6),(.25,3,4,6))); self.assertAlmostEqual(s,.8365876906741382,places=10)
        print('Schedules:',n,'best:',b,'early:',e,'efficiency:',s)
    def test_rk4(self):
        worst=0.; count=0
        for t,f,h,(p,q) in itertools.product((.1,.5,2,6),(0,.5,1),(.25,1,2,K,M),((1,.1),(.1,1),(1,1))):
            worst=max(worst,abs(response(t,f,h,p,q)-rk4(t,f,h,p,q))); count+=1
        print('RK4 cases:',count,'max error:',worst); self.assertLess(worst,1e-7)
    def test_invalid(self):
        with self.assertRaises(ValueError): basis(1,1,0)
        with self.assertRaises(ValueError): surface(-1,1)

if __name__=='__main__': unittest.main(verbosity=2)
