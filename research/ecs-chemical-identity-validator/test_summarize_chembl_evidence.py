"""Network-free tests for the conservative ChEMBL review-queue join."""
import unittest
from summarize_chembl_evidence import join_records, summarize

class ReviewQueueTests(unittest.TestCase):
    def test_join_adds_assay_and_document_context(self):
        activities = [{"activity_id":"1","molecule_chembl_id":"CHEMBL15848","target_chembl_id":"CHEMBL218","assay_chembl_id":"CHEMBL900","document_chembl_id":"CHEMBL800","standard_type":"Ki","standard_value":"10","standard_units":"nM"}]
        assays = [{"assay_chembl_id":"CHEMBL900","assay_type":"B","assay_description":"radioligand binding","assay_organism":"Homo sapiens","assay_cell_type":"membrane"}]
        documents = [{"document_chembl_id":"CHEMBL800","title":"Example","doi":"10.1000/example","pubmed_id":"123"}]
        rows = join_records(activities, assays, documents)
        self.assertEqual(rows[0]["assay_type"], "B")
        self.assertEqual(rows[0]["assay_organism"], "Homo sapiens")
        self.assertEqual(rows[0]["document_doi"], "10.1000/example")

    def test_summary_keeps_measurement_types_and_units_separate(self):
        rows = [
            {"molecule_chembl_id":"A","target_chembl_id":"T","target_organism":"human","assay_type":"B","standard_type":"Ki","standard_units":"nM"},
            {"molecule_chembl_id":"A","target_chembl_id":"T","target_organism":"human","assay_type":"F","standard_type":"EC50","standard_units":"nM"},
        ]
        report = summarize(rows)
        self.assertEqual(len(report["measurement_context_groups"]), 2)
        self.assertEqual(report["activity_row_count"], 2)

    def test_no_activity_is_counted_as_replicate(self):
        report = summarize([{"activity_id":"1","molecule_chembl_id":"A"}])
        self.assertTrue(any("not independent biological replicates" in x for x in report["interpretation_guardrails"]))

if __name__ == "__main__":
    unittest.main()
