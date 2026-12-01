"""Additional CB2 invariant tests; no biological inference."""
import math
import unittest
from cb2_repro01 import analytic, numerical

class Invariants(unittest.TestCase):
    def test_gain_linearity(self):
        for t in (0,.25,2,24,72):
            R,Y=analytic(t,.15,.8,.25,-1)
            for b in (-2,0,.5):
                a,z=analytic(t,.15,.8,.25,b)
                self.assertAlmostEqual(a,R,places=12)
                self.assertAlmostEqual(z,-b*Y,places=12)
    def test_bounds_and_monotonicity(self):
        for u in (0,.1,.5,1):
            prev=1.
            for t in (0,.25,1,6,24,72):
                R,Y=analytic(t,.15,.8,.25,-1,u)
                self.assertGreaterEqual(R,.15/(.15+.8*u)-1e-12)
                self.assertLessEqual(R,prev+1e-12)
                self.assertLessEqual(Y,1e-12)
                prev=R
    def test_internalization_order(self):
        for t in (.25,1,6,24,72):
            a,x=analytic(t,.15,.2,.25,-1)
            b,y=analytic(t,.15,.8,.25,-1)
            self.assertLess(b,a)
            self.assertGreater(y,x)
    def test_initial_derivatives(self):
        h=1e-6
        R,Y=analytic(h,.15,.8,.25,-1,.5)
        self.assertAlmostEqual((R-1)/h,-.4,places=6)
        self.assertAlmostEqual(Y/h,-.5,places=6)
    def test_invalid_nonfinite(self):
        for x in (math.inf,-math.inf,math.nan):
            with self.assertRaises(ValueError):
                analytic(x,.15,.8,.25,-1)
    def test_rk4_refinement(self):
        truth=analytic(2,.15,.8,.25,-1)
        errors=[max(abs(a-b) for a,b in zip(truth,numerical(2,.15,.8,.25,-1,step=h))) for h in (.2,.1,.05)]
        self.assertGreater(errors[0],errors[1])
        self.assertGreater(errors[1],errors[2])
        for a,b in zip(errors,errors[1:]):
            self.assertGreater(a/b,12)
            self.assertLess(a/b,20)

if __name__=='__main__': unittest.main(verbosity=2)
