"""MODEL-23/24: conserved labelled and unlabelled CB2 cohorts."""
import math
import itertools
import unittest


def propagate(state, rates, duration, numerical=False, step=.01):
    """State (Ls, Li, Us, Ui); rates (aL, bL, aU, bU)."""
    if len(state)!=4 or len(rates)!=4 or any(not math.isfinite(x) or x<0 for x in (*state,*rates,duration)):
        raise ValueError('Require four finite nonnegative states and rates, nonnegative duration')
    if not math.isfinite(step) or step<=0:
        raise ValueError('Require positive finite step')
    if not numerical:
        out=[]
        for s,i,a,b in zip(state[::2],state[1::2],rates[::2],rates[1::2]):
            lam=a+b
            w=-math.expm1(-lam*duration) if lam else 0.
            out.extend((s*(1-w)+((s+i)*b/lam*w if lam else 0), i*(1-w)+((s+i)*a/lam*w if lam else 0)))
        return tuple(out)
    def rhs(x):
        ls,li,us,ui=x; a,b,c,d=rates
        f=-a*ls+b*li; g=-c*us+d*ui
        return f,-f,g,-g
    n=max(1,math.ceil(duration/step)); h=duration/n; x=tuple(state)
    for _ in range(n):
        p=rhs(x); q=rhs(tuple(v+h*z/2 for v,z in zip(x,p)))
        r=rhs(tuple(v+h*z/2 for v,z in zip(x,q)))
        s=rhs(tuple(v+h*z for v,z in zip(x,r)))
        x=tuple(v+h*(a+2*b+2*c+d)/6 for v,a,b,c,d in zip(x,p,q,r,s))
    return x


def trajectory(t, agonist=True, numerical=False):
    initial=(1.,0.,0.,1.5)
    if not math.isfinite(t) or t<0: raise ValueError('Invalid time')
    if not agonist: return propagate(initial,(.18,.1,.18,.1),t,numerical)
    x=propagate(initial,(3.5,1.5,0.,0.),min(t,1),numerical)
    return propagate(x,(3.5,1.5,.4,.7),max(0,t-1),numerical)


def observe(x): return x[0],x[0]+x[2]


class Tests(unittest.TestCase):
    def test_initial(self): self.assertEqual(trajectory(0),(1,0,0,1.5))
    def test_zero_rates(self): self.assertEqual(propagate((1,2,3,4),(0,0,0,0),24),(1,2,3,4))
    def test_table(self):
        for t,a,b,c,d in [(0,1,1,1,1),(.5,.357459,.357459,.916016,.986003),(1,.304717,.304717,.843004,.973834),(2,.300032,.936837,.724349,.954058),(4,.3,1.219339,.566894,.927816),(6,.3,1.250644,.476955,.912826)]:
            for actual,expected in zip((*observe(trajectory(t)),*observe(trajectory(t,False))),(a,b,c,d)):
                self.assertAlmostEqual(actual,expected,delta=1e-6)
    def test_delay(self):
        self.assertEqual(trajectory(1)[2],0)
        self.assertGreater(trajectory(1.001)[2],0)
    def test_ambiguity(self):
        for t in (0,1,3,5):
            values=[propagate((1,0,0,T),(3.5,1.5,1.1-1.05/T,1.05/T),t)[2] for T in (1.25,1.5,2)]
            self.assertLess(max(values)-min(values),1e-12)
    def test_invalid(self):
        with self.assertRaises(ValueError): trajectory(-1)
        with self.assertRaises(ValueError): propagate((1,0,0,1.5),(0,0,-1,0),1)
    def test_independent_rk4(self):
        worst=mass=0.; count=0; minimum=0.
        for a,b,c,d,t in itertools.product((0,.18,3.5),(0,.1,1.5),(0,.4),(0,.7),(0,.5,1,6,24)):
            x=(.7,.3,.2,1.3); rates=(a,b,c,d)
            exact=propagate(x,rates,t); num=propagate(x,rates,t,True)
            worst=max(worst,*(abs(v-w) for v,w in zip(exact,num)))
            mass=max(mass,abs(num[0]+num[1]-1),abs(num[2]+num[3]-1.5)); minimum=min(minimum,*num); count+=1
        for agonist,t in itertools.product((True,False),(0,.5,1,1.001,2,4,6,24)):
            exact=trajectory(t,agonist); num=trajectory(t,agonist,True)
            worst=max(worst,*(abs(v-w) for v,w in zip(exact,num)))
            mass=max(mass,abs(num[0]+num[1]-1),abs(num[2]+num[3]-1.5)); minimum=min(minimum,*num); count+=1
        print(f'RK4 cases={count}; max absolute error={worst:.12g}; mass residual={mass:.12g}; min including zero={minimum:.12g}')
        self.assertLess(worst,1e-7); self.assertLess(mass,1e-12); self.assertGreaterEqual(minimum,-1e-12)

if __name__=='__main__': unittest.main(verbosity=2)
