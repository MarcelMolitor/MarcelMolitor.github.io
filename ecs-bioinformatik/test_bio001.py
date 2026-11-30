import unittest
from bio001 import read_fasta, global_alignment

class Bio001Tests(unittest.TestCase):
    def test_identical(self):
        self.assertEqual(global_alignment('ACD','ACD'), dict(score=3,matches=3,columns=3,gap_columns=0,identity_fraction_all_columns=1.0))
    def test_mismatch(self):
        self.assertEqual(global_alignment('A','C')['score'], -1)
    def test_gap(self):
        r=global_alignment('ACD','AD')
        self.assertEqual((r['score'],r['matches'],r['columns'],r['gap_columns']), (0,2,3,1))
    def test_valid_fasta(self):
        self.assertEqual(read_fasta('>sp|P21554|TEST\nAC\nDE','P21554'),'ACDE')
    def test_wrong_accession(self):
        with self.assertRaises(ValueError):
            read_fasta('>sp|OTHER|TEST\nAC','P21554')
    def test_invalid_residue(self):
        with self.assertRaises(ValueError):
            read_fasta('>sp|P21554|TEST\nAX','P21554')

if __name__ == '__main__':
    unittest.main()
