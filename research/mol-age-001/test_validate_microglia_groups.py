import copy
import unittest
from validate_microglia_groups import audit

PANEL = "Cnr1 Cnr2 Gpr55 Gpr18 Dagla Daglb Napepld Faah Mgll Abhd6 Abhd12 Trem2 P2ry12 Aif1 Tmem119".split()

def fixture():
    return {"microglia_groups":{"group1":{"age":12,"cells":100,"library_total":2000,"batch":"Batch-1","hash":"A","gene_counts":dict.fromkeys(PANEL,10),"detected_cells":dict.fromkeys(PANEL,5)}},"excluded_microglia":3744}

class QualityTests(unittest.TestCase):
    def test_valid(self):
        r=audit(fixture())
        self.assertTrue(r["structural_checks_pass"])
        self.assertFalse(r["age_model_authorized"])
    def test_duplicate(self):
        d=fixture()
        d["microglia_groups"]["group2"]=copy.deepcopy(d["microglia_groups"]["group1"])
        self.assertFalse(audit(d)["structural_checks_pass"])
    def test_missing_gene(self):
        d=fixture()
        del d["microglia_groups"]["group1"]["gene_counts"]["Cnr2"]
        self.assertFalse(audit(d)["structural_checks_pass"])
    def test_impossible_total(self):
        d=fixture()
        d["microglia_groups"]["group1"]["library_total"]=100
        self.assertFalse(audit(d)["structural_checks_pass"])
    def test_ambiguous_age(self):
        d=fixture()
        d["microglia_groups"]["group1"]["age"]=[12,13]
        self.assertFalse(audit(d)["structural_checks_pass"])
    def test_cell_accounting(self):
        d=fixture()
        d["excluded_microglia"]=0
        self.assertFalse(audit(d)["structural_checks_pass"])

if __name__=="__main__":
    unittest.main()
