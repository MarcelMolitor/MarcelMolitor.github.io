"""Synthetic tests for motif scanning and topology overlap."""
import unittest
from bio003 import scan, annotate

class MotifTests(unittest.TestCase):
    def test_positions(self):
        hits = scan("AADRYACWAPNPVVY")
        self.assertEqual(hits["DRY_like"], [{"start":3,"end":5,"sequence":"DRY"}])
        self.assertEqual(hits["CWxP"][0]["start"],7)
        self.assertEqual(hits["NPxxY"][0]["end"],15)

    def test_variant(self):
        self.assertEqual(scan("ERY")["DRY_like"][0]["sequence"],"ERY")

    def test_no_hits(self):
        self.assertTrue(all(not rows for rows in scan("AAAAAA").values()))

    def test_containment(self):
        hit = annotate(scan("AADRYAA"), [{"start":2,"end":6}])["DRY_like"][0]
        self.assertEqual(hit["contained_tm"],[1])
        self.assertEqual(hit["overlapping_tm"],[1])

    def test_partial_overlap(self):
        hit = annotate(scan("AADRYAA"), [{"start":4,"end":7}])["DRY_like"][0]
        self.assertEqual(hit["contained_tm"],[])
        self.assertEqual(hit["overlapping_tm"],[1])

    def test_outside(self):
        hit = annotate(scan("AADRYAA"), [{"start":6,"end":7}])["DRY_like"][0]
        self.assertEqual(hit["overlapping_tm"],[])

if __name__ == "__main__":
    unittest.main()
