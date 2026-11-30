#!/usr/bin/env python3
"""Synthetic tests only; no experimental receptor measurements."""
import gzip
import tempfile
import unittest
from pathlib import Path
import numpy as np
from bio009_sifts_mapping import mapping
from structure_alignment_bio009 import fit, self_test

class PipelineTests(unittest.TestCase):
    def fixture(self, path, chain, rows):
        xml = '<entry><entity><segment><listResidue>'
        for pos, num, observed in rows:
            xml += f'<residue><crossRefDb dbSource="PDB" dbChainId="{chain}" dbResNum="{num}"/><crossRefDb dbSource="UniProt" dbAccessionId="Q9Y2T6" dbResNum="{pos}"/>'
            if not observed:
                xml += '<residueDetail>Not_Observed</residueDetail>'
            xml += '</residue>'
        xml += '</listResidue></segment></entity></entry>'
        with gzip.open(path, 'wt', encoding='utf-8') as f:
            f.write(xml)

    def test_mapping_and_fit(self):
        with tempfile.TemporaryDirectory() as tmp:
            a,b=Path(tmp)/'a.gz',Path(tmp)/'b.gz'
            self.fixture(a,'R',[(1,11,True),(2,12,True),(3,13,True),(4,14,True),(5,15,False)])
            self.fixture(b,'A',[(1,101,True),(2,102,True),(3,103,True),(4,104,True),(6,106,True)])
            ma,mb=mapping(a,'R'),mapping(b,'A')
            common=sorted(ma.keys() & mb.keys())
            self.assertEqual(common,[1,2,3,4])
            self.assertEqual(ma[1],(11,''))
            self.assertEqual(mb[1],(101,''))
            coords=np.array([[0,0,0],[1,0,0],[0,2,0],[0,0,3]],float)
            other=coords@np.array([[0,-1,0],[1,0,0],[0,0,1]])+[3,5,7]
            _,_,dist=fit(coords,other)
            self.assertLess(float(np.max(dist)),1e-10)

    def test_duplicate_mapping_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            a=Path(tmp)/'a.gz'
            self.fixture(a,'R',[(1,11,True),(1,12,True)])
            with self.assertRaises(ValueError):
                mapping(a,'R')

    def test_missing_chain_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            a=Path(tmp)/'a.gz'
            self.fixture(a,'R',[(1,11,True)])
            with self.assertRaises(ValueError):
                mapping(a,'X')

    def test_numerical_selftest(self):
        self_test()

    def test_collinear_rejected(self):
        a=np.array([[0,0,0],[1,0,0],[2,0,0]])
        with self.assertRaises(ValueError):
            fit(a,a)

if __name__=='__main__':
    unittest.main()
