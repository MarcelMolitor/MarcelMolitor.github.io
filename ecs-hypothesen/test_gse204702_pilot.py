"""Synthetic regression tests; no biological data or conclusions."""
import tempfile
import unittest
from pathlib import Path
import h5py
import numpy as np
from scipy.sparse import csc_matrix
from gse204702_pilot import inspect

class PilotTest(unittest.TestCase):
    def test_counts_and_missing_feature(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "synthetic.h5"
            x = csc_matrix(np.array([[1,0,1],[2,0,0],[997,1000,10],[999,999,999]]))
            with h5py.File(p,"w") as f:
                m=f.create_group("matrix")
                for k,v in (("data",x.data),("indices",x.indices),("indptr",x.indptr),("shape",x.shape)):
                    m.create_dataset(k,data=v)
                g=m.create_group("features")
                g["name"]=[b"GPR55",b"CNR2",b"OTHER",b"ANTIBODY"]
                g["id"]=[b"g1",b"g2",b"g3",b"a1"]
                g["feature_type"]=[b"Gene Expression"]*3+[b"Antibody Capture"]
            r=inspect(p)
            self.assertEqual(r["eligible_barcodes"],2)
            self.assertEqual(r["total_eligible_gene_umis"],2000)
            self.assertEqual(r["targets"]["GPR55"]["aggregate_cpm"],500)
            self.assertEqual(r["targets"]["CNR2"]["aggregate_cpm"],1000)
            self.assertEqual(r["targets"]["CNR1"]["status"],"missing")
            self.assertEqual(r["gpr55_cnr2_double_detection"],1)
            self.assertEqual(r["targets"]["GPR55"]["detection_fraction"],0.5)

if __name__ == "__main__":
    unittest.main()
