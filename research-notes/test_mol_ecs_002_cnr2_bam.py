import importlib.util
import tempfile
import unittest
from pathlib import Path
import pysam

spec = importlib.util.spec_from_file_location("audit", Path(__file__).with_name("mol-ecs-002-cnr2-bam-audit.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class AuditTests(unittest.TestCase):
    def test_half_open_and_spliced_blocks(self):
        self.assertEqual(mod.overlap([(10,20)], (20,30)), 0)
        self.assertEqual(mod.overlap([(10,20),(40,50)], (15,45)), 10)
        self.assertEqual(mod.overlap([(10,20),(40,50)], (20,40)), 0)

    def test_indexed_bam(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = str(Path(tmp)/"test.bam")
            header = {"HD":{"VN":"1.6","SO":"coordinate"},"SQ":[{"SN":"chr4","LN":156508116}]}
            start = mod.REGIONS["coding_sequence"][0]
            with pysam.AlignmentFile(path,"wb",header=header) as out:
                def add(name,pos,nh=1,mapq=60,flag=0,tagged=True):
                    r=pysam.AlignedSegment(out.header)
                    r.query_name=name
                    r.query_sequence="A"*30
                    r.flag=flag
                    r.reference_id=0
                    r.reference_start=pos
                    r.mapping_quality=mapq
                    r.cigarstring="30M"
                    if nh is not None:
                        r.set_tag("NH",nh)
                    if tagged:
                        r.set_tag("CB","ACGT-1")
                        r.set_tag("UB","AAAA")
                    out.write(r)
                add("a",start)
                add("duplicate",start,flag=1024)
                add("multi",start,nh=2)
                add("low",start,mapq=10)
                add("missing_nh",start,nh=None)
                add("secondary",start,flag=256)
                add("untagged",mod.REGIONS["post_stop_utr"][0],tagged=False)
            pysam.index(path)
            result=mod.audit(path)
            self.assertEqual(result["counts"]["overlapping_records"],7)
            self.assertEqual(result["counts"]["unique_high_mapq_records"],3)
            self.assertEqual(result["counts"]["excluded_flags"],1)
            self.assertEqual(result["counts"]["excluded_uncertain_mapping"],3)
            self.assertEqual(result["counts"]["duplicate_flagged_records"],1)
            self.assertEqual(result["regions"]["coding_sequence"],{"aligned_records":2,"distinct_cb_ub_pairs":1})
            self.assertEqual(result["regions"]["post_stop_utr"],{"aligned_records":1,"distinct_cb_ub_pairs":0})
            self.assertEqual(result["regions"]["terminal_exon"]["aligned_records"],3)
            self.assertEqual(result["regions"]["upstream_exon_201"]["aligned_records"],0)

if __name__=="__main__":
    unittest.main()
