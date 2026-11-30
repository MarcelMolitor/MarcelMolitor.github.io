"""Synthetic RefSNP fixtures, not real variant records."""
import unittest
from refsnp_bio005 import placements, compare

class RefSNPTests(unittest.TestCase):
    def fixture(self, assembly="GRCh38.p14", ref="C", alt="A"):
        return {"refsnp_id":"123","primary_snapshot_data":{"placements_with_allele":[
            {"seq_id":"NC_000001.11","placement_annot":{"seq_id_traits_by_assembly":[
                {"assembly_name":assembly,"is_top_level":True,"is_chromosome":True}]},
             "alleles":[{"allele":{"spdi":{"seq_id":"NC_000001.11","position":99,
                       "deleted_sequence":ref,"inserted_sequence":alt}}}]}]}}
    def test_position(self):
        self.assertEqual(placements(self.fixture(),"rs123"),[("1",100,"C","A","NC_000001.11")])
    def test_old_assembly(self):
        self.assertEqual(placements(self.fixture("GRCh37"),"rs123"),[])
    def test_identity(self):
        with self.assertRaises(ValueError):
            placements(self.fixture(),"rs456")
    def test_indel_excluded(self):
        self.assertEqual(placements(self.fixture(alt="AA"),"rs123"),[])
    def test_reference_excluded(self):
        self.assertEqual(placements(self.fixture(alt="C"),"rs123"),[])
    def test_compare(self):
        hits=placements(self.fixture(),"rs123")
        v={"assembly":"GRCh38","chromosome":"1","position_1_based":100,"reference":"C","alternate":"A"}
        self.assertEqual(compare(v,hits),"match")
        self.assertEqual(compare(dict(v,alternate="G"),hits),"discordant")
        self.assertEqual(compare({},hits),"catalog_reference_incomplete")
        self.assertEqual(compare(v,[]),"no_supported_snv_placement")

if __name__=="__main__":
    unittest.main()
