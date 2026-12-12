"""Network-free tests for the ChEMBL pilot downloader."""
import unittest
import fetch_chembl_evidence as fetcher


class ChEMBLQueryTests(unittest.TestCase):
    def test_query_contains_explicit_molecule_and_target_filters(self):
        url = fetcher.build_activity_url(["CHEMBL15848", "CHEMBL122972"], ["CHEMBL218", "CHEMBL253"])
        self.assertIn("molecule_chembl_id__in=CHEMBL15848%2CCHEMBL122972", url)
        self.assertIn("target_chembl_id__in=CHEMBL218%2CCHEMBL253", url)
        self.assertIn("activity_id", url)
        self.assertIn("assay_chembl_id", url)

    def test_default_targets_include_species_specific_cnr_records(self):
        self.assertIn("CHEMBL218", fetcher.DEFAULT_TARGETS)
        self.assertIn("CHEMBL253", fetcher.DEFAULT_TARGETS)
        self.assertIn("CHEMBL3571", fetcher.DEFAULT_TARGETS)
        self.assertIn("CHEMBL5373", fetcher.DEFAULT_TARGETS)
        self.assertIn("CHEMBL2470", fetcher.DEFAULT_TARGETS)

    def test_csv_fields_preserve_measurement_context(self):
        for field in ("standard_type", "standard_relation", "standard_value", "standard_units", "target_organism"):
            self.assertIn(field, fetcher.ACTIVITY_FIELDS)


if __name__ == "__main__":
    unittest.main()
