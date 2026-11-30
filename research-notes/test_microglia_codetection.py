import unittest
from microglia_codetection import summarize
def row(i,a,b,d="D1",s="S1"):
    return dict(cell_id=str(i),donor_id=d,state=s,CNR2=str(a),GPR55=str(b))
class Tests(unittest.TestCase):
    def test_four_categories(self):
        r=summarize([row(1,0,0),row(2,1,0),row(3,0,1),row(4,1,1)])[0]
        self.assertEqual([r[k] for k in ("neither","cnr2_only","gpr55_only","both")],[1,1,1,1])
        self.assertEqual(r["joint_fraction"],.25)
    def test_threshold(self):
        self.assertEqual(summarize([row(1,1,2)],2)[0]["both"],0)
    def test_donors(self):
        self.assertEqual(len(summarize([row(1,1,1),row(2,1,1,"D2")])),2)
    def test_duplicate(self):
        with self.assertRaises(ValueError): summarize([row(1,1,1),row(1,0,0)])
    def test_negative(self):
        with self.assertRaises(ValueError): summarize([row(1,-1,0)])
    def test_missing(self):
        with self.assertRaises(ValueError): summarize([row(1,1,0,"")])
if __name__=="__main__": unittest.main()
