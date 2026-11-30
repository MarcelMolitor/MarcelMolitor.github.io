"""Synthetic fixtures only: test BIO-004 parser and descriptive summaries."""
import tempfile
import unittest
import zipfile
from pathlib import Path
from bio004 import TARGETS, analyze

class ExpressionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "fixture.zip"
        self.rows = [(f"ENSG{i:011d}", g, t, v) for i,g in enumerate(TARGETS,1)
                     for t,v in [("synthetic A",2),("synthetic B",8)]]
    def run_fixture(self, rows):
        with zipfile.ZipFile(self.path,"w") as z:
            z.writestr("rna_tissue_consensus.tsv","Gene\tGene name\tTissue\tnTPM\n" +
                       "\n".join("\t".join(map(str,row)) for row in rows))
        return analyze(self.path)
    def test_summary(self):
        r=self.run_fixture(self.rows)
        self.assertEqual(len(r["genes"]),9)
        self.assertEqual(r["genes"]["CNR1"]["median_ntpm"],5)
        self.assertEqual(r["genes"]["CNR1"]["top_tissues"][0],("synthetic B",8.0))
    def test_missing_tissue(self):
        r=self.run_fixture(self.rows[1:])
        self.assertEqual(r["common_tissues"],["synthetic B"])
        self.assertEqual(r["genes"]["CNR1"]["missing_tissues"],["synthetic A"])
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            self.run_fixture(self.rows+[self.rows[0]])
    def test_negative(self):
        with self.assertRaises(ValueError):
            self.run_fixture([(*self.rows[0][:3],-1)]+self.rows[1:])
    def test_missing_gene(self):
        with self.assertRaises(ValueError):
            self.run_fixture(self.rows[2:])
    def test_nonfinite(self):
        with self.assertRaises(ValueError):
            self.run_fixture([(*self.rows[0][:3],"NaN")]+self.rows[1:])

    def test_explicit_mapping_without_symbols(self):
        mapping = {g:f"ENSG{i:011d}" for i,g in enumerate(TARGETS,1)}
        with zipfile.ZipFile(self.path,"w") as z:
            z.writestr("rna_tissue_consensus.tsv","Gene\tTissue\tnTPM\n"+
                       "\n".join("\t".join(map(str,(i,t,v))) for i,g,t,v in self.rows))
        result = analyze(self.path,mapping)
        self.assertEqual(result["genes"]["CNR1"]["median_ntpm"],5)
        self.assertEqual(result["gene_mapping"],mapping)
        self.assertEqual(len(result["gene_mapping_sha256"]),64)
        with self.assertRaises(ValueError):
            analyze(self.path)

    def test_duplicate_mapping(self):
        mapping = {g:"ENSG00000000001" for g in TARGETS}
        with self.assertRaises(ValueError):
            analyze(self.path,mapping)

    def test_invalid_mapping(self):
        mapping = {g:f"ENSG{i:011d}" for i,g in enumerate(TARGETS,1)}
        mapping["CNR1"]="invalid"
        with self.assertRaises(ValueError):
            analyze(self.path,mapping)

    def test_incomplete_mapping(self):
        with self.assertRaises(ValueError):
            analyze(self.path,{})

    def test_symbol_conflict(self):
        self.run_fixture(self.rows)
        mapping = {g:f"ENSG{i:011d}" for i,g in enumerate(TARGETS,1)}
        mapping["CNR1"],mapping["CNR2"]=mapping["CNR2"],mapping["CNR1"]
        with self.assertRaises(ValueError):
            analyze(self.path,mapping)

    def test_strict_complete_coverage(self):
        self.run_fixture(self.rows)
        result = analyze(self.path, expected_tissue_count=2)
        self.assertEqual(result["expected_tissue_count"], 2)

    def test_strict_missing_tissue_all_genes(self):
        self.run_fixture([row for row in self.rows if row[2] == "synthetic B"])
        with self.assertRaises(ValueError):
            analyze(self.path, expected_tissue_count=2)

    def test_strict_missing_tissue_one_gene(self):
        self.run_fixture(self.rows[1:])
        with self.assertRaises(ValueError):
            analyze(self.path, expected_tissue_count=2)

if __name__ == "__main__":
    unittest.main()
