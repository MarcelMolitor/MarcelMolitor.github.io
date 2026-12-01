"""MOL-ECS-001: standard-library analytic model and numerical cross-check."""
import math
import unittest


def analytic(t, r, i, k, b, u=1.0):
    if not all(math.isfinite(x) for x in (t,r,i,k,b,u)) or min(t,r,i,k)<0 or k==0 or r+i*u<=0 or not 0<=u<=1:
        raise ValueError('Require finite nonnegative time/rates, positive decay and total rate, 0<=u<=1')
    lam=r+i*u
    q=r/lam
    R=q+(1-q)*math.exp(-lam*t)
    delta=k-lam
    # Stable exponential quotient, factoring out the slower exponential.
    mix=t*math.exp(-k*t) if delta==0 else math.exp(-min(k,lam)*t)*(-math.expm1(-abs(delta)*t))/abs(delta)
    Y=b*u*(q*(-math.expm1(-k*t))/k+(1-q)*mix)
    return R,Y


def numerical(t,r,i,k,b,u=1.0,step=.01):
    """Independent RK4 integration of the original ODE, not its closed form."""
    n=max(1,math.ceil(t/step)); h=t/n
    R,Y=1.,0.
    def rhs(a,z): return r*(1-a)-i*u*a, -k*z+b*u*a
    for _ in range(n):
        a,c=rhs(R,Y); d,e=rhs(R+h*a/2,Y+h*c/2)
        f,g=rhs(R+h*d/2,Y+h*e/2); j,l=rhs(R+h*f,Y+h*g)
        R+=h*(a+2*d+2*f+j)/6; Y+=h*(c+2*e+2*g+l)/6
    return R,Y


class ModelTests(unittest.TestCase):
    def test_initial(self): self.assertEqual(analytic(0,.15,.2,.25,-1),(1,0))
    def test_zero_stimulation(self): self.assertEqual(analytic(24,.15,.2,.25,-1,0),(1,0))
    def test_equilibrium(self):
        R,Y=analytic(1000,.15,.8,.25,-1)
        self.assertAlmostEqual(R,.15/.95); self.assertAlmostEqual(Y,-R/.25)
    def test_model01_table(self):
        for t,ra,rb,ya,yb in [(0.5,.9083,.6816,-.4474,-.3877),(6,.4985,.1607,-1.9071,-.7551),(24,.4287,.1579,-1.7229,-.6330),(72,.4286,.1579,-1.7143,-.6316)]:
            for i,R,Y in [(.2,ra,ya),(.8,rb,yb)]:
                x,z=analytic(t,.15,i,.25,-1)
                self.assertLess(abs(x-R),.000051); self.assertLess(abs(z-Y),.000051)
    def test_near_equal(self):
        a=analytic(12,.15,.2,.35,-1)
        for d in [-1e-12,1e-12]:
            self.assertLess(max(abs(x-y) for x,y in zip(a,analytic(12,.15,.2,.35+d,-1))),1e-10)
    def test_rk4(self):
        worst=0.; count=0
        for r in [.075,.15,.3]:
            for i in [.1,.2,.8]:
                for k in [.125,.25,r+i]:
                    for u in [0,.5,1]:
                        for t in [.5,6,24,72]:
                            a=analytic(t,r,i,k,-1,u); b=numerical(t,r,i,k,-1,u)
                            worst=max(worst,*(abs(x-y) for x,y in zip(a,b))); count+=1
        print(f'RK4 cases={count}; max absolute error={worst:.12g}')
        self.assertLess(worst,1e-7)
    def test_invalid(self):
        with self.assertRaises(ValueError): analytic(-1,.15,.2,.25,-1)

if __name__=='__main__': unittest.main(verbosity=2)
