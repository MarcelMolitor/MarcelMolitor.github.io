"""Synthetic structural audit regression tests, no biological validation."""
import copy
import unittest
from audit_bio005 import audit

class AuditTests(unittest.TestCase):
    def setUp(self):
        self.v={"gene":"FAAH","rsid":"rs123","source":"https://example.org/ref",
                "assembly":"GRCh38","chromosome":"1","position_1_based":123,
                "reference":"C","alternate":"A",
                "functional_evidence":[{"source":"https://example.org/study"}]}
    def run_audit(self,*entries):
        return audit({"protocol":"BIO-005-v1","variants":list(entries)})
    def test_valid(self):
        r=self.run_audit(self.v)
        self.assertEqual(r["errors"],[])
        self.assertEqual(r["warnings"],[])
    def test_duplicate(self):
        self.assertTrue(any("duplicate identifier" in e for e in self.run_audit(self.v,copy.deepcopy(self.v))["errors"]))
    def test_missing_source(self):
        self.v.pop("source")
        self.assertTrue(self.run_audit(self.v)["errors"])
    def test_missing_coordinates(self):
        self.v.pop("assembly")
        r=self.run_audit(self.v)
        self.assertEqual(r["errors"],[])
        self.assertFalse(r["records"][0]["coordinates_recorded"])
    def test_bad_evidence_url(self):
        self.v["functional_evidence"]=[{"source":"http://example.org"}]
        self.assertTrue(self.run_audit(self.v)["errors"])
    def test_clinvar_only(self):
        self.v.pop("rsid")
        self.v["clinvar"]="VCV000000123.1"
        self.assertEqual(self.run_audit(self.v)["errors"],[])
    def test_clinvar_versions_duplicate(self):
        a=dict(self.v,clinvar="VCV000000123.1")
        b=dict(self.v,rsid="rs456",clinvar="VCV000000123.2")
        self.assertTrue(any("duplicate identifier VCV" in e for e in self.run_audit(a,b)["errors"]))
    def test_identical_alleles(self):
        self.v["alternate"]="C"
        self.assertFalse(self.run_audit(self.v)["records"][0]["coordinates_recorded"])

if __name__=="__main__":
    unittest.main()
