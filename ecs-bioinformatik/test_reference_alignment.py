"""Independent exhaustive enumeration oracle for short synthetic sequences."""
from itertools import product
import unittest
from bio001 import global_alignment

def exhaustive_scores(a, b):
    if not a:
        return {-2 * len(b)}
    if not b:
        return {-2 * len(a)}
    diagonal = 1 if a[0] == b[0] else -1
    return ({diagonal + s for s in exhaustive_scores(a[1:], b[1:])}
            | {-2 + s for s in exhaustive_scores(a[1:], b)}
            | {-2 + s for s in exhaustive_scores(a, b[1:])})

class ReferenceAlignmentTests(unittest.TestCase):
    def test_exhaustive_short_sequences(self):
        sequences = ["".join(p) for n in range(1, 5) for p in product("AC", repeat=n)]
        for a,b in product(sequences, repeat=2):
            with self.subTest(a=a,b=b):
                r = global_alignment(a,b)
                self.assertEqual(r["score"], max(exhaustive_scores(a,b)))
                self.assertEqual(2*r["columns"]-r["gap_columns"], len(a)+len(b))
                self.assertEqual(r["score"], 2*r["matches"]-r["columns"]-r["gap_columns"])
                self.assertAlmostEqual(r["identity_fraction_all_columns"], r["matches"]/r["columns"])

if __name__ == "__main__":
    unittest.main()
