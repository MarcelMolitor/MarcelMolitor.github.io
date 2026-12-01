"""MOL-ECS-001 MODEL-16/17: reduced compartment model, synthetic only."""
import math
import itertools
import unittest


def validate(t,r,i,k,b,us,ue,alpha):
    if not all(map(math.isfinite,(t,r,i,k,b,us,ue,alpha))) or min(t,r,i,alpha)<0 or k<=0 or not 0<=us<=1 or not 0<=ue<=1 or r+i*us<=0:
        raise ValueError('Invalid time, rates, engagement or efficacy')


def analytic(t,r,i,k,b,us,ue,alpha):
    validate(t,r,i,k,b,us,ue,alpha)
    lam=r+i*us
    f=r/lam
    H=-math.expm1(-k*t)/k
    d=abs(k-lam)
    M=t*math.exp(-k*t) if d==0 else math.exp(-min(k,lam)*t)*(-math.expm1(-d*t))/d
    J=f*H+(1-f)*M
    R=f+(1-f)*math.exp(-lam*t)
    return R,b*(us*J+alpha*ue*(H-J))


def rk4(t,r,i,k,b,us,ue,alpha,step=.02):
    validate(t,r,i,k,b,us,ue,alpha)
    if not math.isfinite(step) or step<=0: raise ValueError('Invalid step')
    n=max(1,math.ceil(t/step)); h=t/n
    R,Y=1.,0.
    def rhs(x,y): return r*(1-x)-i*us*x,-k*y+b*(us*x+alpha*ue*(1-x))
    for _ in range(n):
        a,c=rhs(R,Y); d,e=rhs(R+h*a/2,Y+h*c/2)
        f,g=rhs(R+h*d/2,Y+h*e/2); j,l=rhs(R+h*f,Y+h*g)
        R+=h*(a+2*d+2*f+j)/6; Y+=h*(c+2*e+2*g+l)/6
    return R,Y


class Tests(unittest.TestCase):
    def test_initial(self): self.assertEqual(analytic(0,.15,.8,.25,-1,1,1,2),(1,0))
    def test_table(self):
        for t,expected in [(0,0),(.5,.059646),(2,.504542),(6,1.151999),(24,1.089920),(72,1.082707)]:
            for a in (0,.5,1,1.5,2):
                delta=analytic(t,.15,.8,.25,-1,1,1,a)[1]-analytic(t,.15,.2,.25,-1,1,1,a)[1]
                self.assertAlmostEqual(delta,(1-a)*expected,delta=1e-6)
    def test_threshold(self):
        for i in (.2,.8):
            self.assertAlmostEqual(analytic(6,.15,i,.25,-1,.5,1,.5)[1],-.5*(-math.expm1(-.25*6))/.25)
    def test_product(self):
        self.assertEqual(analytic(6,.15,.8,.25,-1,1,.5,2),analytic(6,.15,.8,.25,-1,1,1,1))
    def test_surface_only(self):
        self.assertAlmostEqual(analytic(24,.15,.8,.25,-1,1,1,0)[1],-.6329953770328753)
    def test_invalid(self):
        with self.assertRaises(ValueError): analytic(6,.15,.8,.25,-1,1,2,1)
    def test_rk4(self):
        worst=0.; count=0
        for i,us,ue,a,t in itertools.product((.2,.8),(.5,1),(0,.5,1),(0,.5,1,2),(.5,2,6,24)):
            for k in (.25,.15+i*us):
                p=(t,.15,i,k,-1,us,ue,a)
                worst=max(worst,*(abs(x-y) for x,y in zip(analytic(*p),rk4(*p))))
                count+=1
        print(f'RK4 cases={count}; max absolute error={worst:.12g}')
        self.assertEqual(count,384); self.assertLess(worst,1e-7)

if __name__=='__main__': unittest.main(verbosity=2)
