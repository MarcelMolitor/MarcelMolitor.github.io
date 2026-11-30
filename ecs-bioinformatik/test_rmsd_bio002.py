"""Synthetic tests for rigid-body coordinate superposition."""
import unittest
import numpy as np
from rmsd_bio002 import superpose

class RMSDTests(unittest.TestCase):
    def setUp(self):
        self.p = np.array([[0,0,0],[1,0,0],[0,2,0],[0,0,3]], dtype=float)

    def test_identity(self):
        self.assertAlmostEqual(superpose(self.p,self.p)["rmsd_angstrom"],0)

    def test_rigid_transform(self):
        r = np.array([[0,-1,0],[1,0,0],[0,0,1]])
        q = self.p @ r + [3,4,5]
        self.assertAlmostEqual(superpose(self.p,q)["rmsd_angstrom"],0)

    def test_reflection(self):
        q = self.p * [-1,1,1]
        result = superpose(self.p,q)
        self.assertGreater(result["rmsd_angstrom"],0.1)
        self.assertAlmostEqual(result["rotation_determinant"],1)

    def test_mismatch(self):
        with self.assertRaises(ValueError):
            superpose(self.p,self.p[:3])

    def test_nonfinite(self):
        q = self.p.copy()
        q[0,0] = np.nan
        with self.assertRaises(ValueError):
            superpose(self.p,q)

    def test_collinear(self):
        q = np.array([[0,0,0],[1,0,0],[2,0,0]])
        with self.assertRaises(ValueError):
            superpose(q,q)

if __name__ == "__main__":
    unittest.main()
