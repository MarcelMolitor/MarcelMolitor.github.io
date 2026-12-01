"""Synthetic tests: software behavior only, not biological validation."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from gpr55_quality_check import audit, EXPECTED

def fixture():
    d = {"_struct_ref_seq."+k:[v] for k,v in zip(
        ("pdbx_db_accession","pdbx_strand_id","seq_align_beg","seq_align_end","db_align_beg","db_align_end"),
        ("Q9Y2T6","A","1","300","1","300"))}
    keys = ("auth_asym_id","label_seq_id","label_comp_id","label_atom_id",
            "type_symbol","pdbx_PDB_model_num","occupancy","label_alt_id","label_asym_id")
    rows = [("A",str(p),res,a,a[0],"1","1",".","A")
            for p,(res,names) in EXPECTED.items() for a in sorted(names)]
    d.update({"_atom_site."+k:list(col) for k,col in zip(keys,zip(*rows))})
    return d

class QualityTests(unittest.TestCase):
    def run_audit(self,d):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"synthetic.cif"
            p.write_text("synthetic fixture")
            with patch("gpr55_quality_check.MMCIF2Dict",return_value=d):
                return audit(p,"A")

    def index(self,d,atom):
        return d["_atom_site.label_atom_id"].index(atom)

    def test_complete(self):
        r=self.run_audit(fixture())
        self.assertEqual(r["status"],"pass")
        self.assertEqual([x["observed_expected"] for x in r["target_residues"]],[9,11])

    def test_missing_atom(self):
        d=fixture()
        i=self.index(d,"NH1")
        for k in d:
            if k.startswith("_atom_site."): d[k].pop(i)
        r=self.run_audit(d)
        self.assertEqual(r["status"],"review")
        self.assertEqual(r["target_residues"][1]["missing"],["NH1"])

    def test_zero_occupancy(self):
        d=fixture()
        d["_atom_site.occupancy"][self.index(d,"NH2")]="0"
        self.assertIn("NH2",self.run_audit(d)["target_residues"][1]["missing"])

    def test_alternate(self):
        d=fixture()
        d["_atom_site.label_alt_id"][self.index(d,"NH1")]="B"
        self.assertIn("alternate_conformer",self.run_audit(d)["target_residues"][1]["flags"])

    def test_duplicate(self):
        d=fixture()
        i=self.index(d,"NH1")
        for k in d:
            if k.startswith("_atom_site."): d[k].append(d[k][i])
        self.assertIn("duplicate_atom",self.run_audit(d)["target_residues"][1]["flags"])

    def test_identity(self):
        d=fixture()
        d["_atom_site.label_comp_id"][self.index(d,"NH1")]="LYS"
        self.assertIn("identity_mismatch",self.run_audit(d)["target_residues"][1]["flags"])

    def test_mapping_absent(self):
        d=fixture()
        d["_struct_ref_seq.pdbx_db_accession"]=["OTHER"]
        with self.assertRaisesRegex(ValueError,"No matching UniProt mapping"):
            self.run_audit(d)

if __name__=="__main__":
    unittest.main()
