import unittest
import numpy as np
from gse204702_prospective_endpoints import endpoints

class EndpointTests(unittest.TestCase):
    def fixture(self):
        n=44
        total=np.full(n,1500)
        micro=np.arange(n)<22
        top=np.arange(n)<42
        labels=np.where(micro,"2","")
        targets={k:np.zeros(n,dtype=int) for k in ("GPR55","CNR1","CNR2")}
        targets["GPR55"][[0,22,23]]=1
        targets["CNR2"][[0,24]]=1
        return total,targets,micro,top,labels
    def test_primary(self):
        out=endpoints(*self.fixture())
        self.assertTrue(out["primary_eligible"])
        self.assertAlmostEqual(out["primary_difference_pp"],100*(2/20-1/22))
        rows={(r["threshold"],r["group"]):r for r in out["rows"]}
        self.assertEqual(rows[1000,"microglia"]["both_GPR55_CNR2"],1)
        self.assertAlmostEqual(rows[1000,"microglia"]["targets"]["GPR55"]["cpm"],1e6/33000)
        self.assertEqual(rows[2000,"microglia"]["eligible"],0)
        self.assertIsNone(rows[2000,"microglia"]["targets"]["GPR55"]["fraction"])
    def test_insufficient_group(self):
        total,targets,micro,top,labels=self.fixture()
        total[22]=999
        out=endpoints(total,targets,micro,top,labels)
        self.assertFalse(out["primary_eligible"])
        self.assertIsNone(out["primary_difference_pp"])
    def test_zero_zero(self):
        total,targets,micro,top,labels=self.fixture()
        targets["GPR55"][:]=0
        self.assertEqual(endpoints(total,targets,micro,top,labels)["primary_difference_pp"],0)
    def test_invalid_subset(self):
        total,targets,micro,top,labels=self.fixture()
        top[0]=False
        with self.assertRaises(ValueError): endpoints(total,targets,micro,top,labels)
    def test_invalid_counts(self):
        total,targets,micro,top,labels=self.fixture()
        targets["GPR55"][0]=-1
        with self.assertRaises(ValueError): endpoints(total,targets,micro,top,labels)
    def test_misalignment(self):
        total,targets,micro,top,labels=self.fixture()
        with self.assertRaises(ValueError): endpoints(total,targets,micro,top,labels[:-1])

if __name__=="__main__":
    unittest.main()
