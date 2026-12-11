import unittest
from sync_publication_metrics import match_orcid, orcid_dois

VERSION = "10.5281/zenodo.123"
CONCEPT = "10.5281/zenodo.122"

class OrcidMatchTests(unittest.TestCase):
    def test_version(self):
        self.assertEqual(match_orcid(VERSION, {VERSION}, CONCEPT), ("present", "version"))

    def test_concept(self):
        self.assertEqual(match_orcid(VERSION, {CONCEPT}, CONCEPT), ("present", "concept"))

    def test_unrelated(self):
        self.assertEqual(match_orcid(VERSION, {"10.5281/zenodo.999"}, CONCEPT), ("not_publicly_found", None))

    def test_missing_concept(self):
        self.assertEqual(match_orcid(VERSION, {CONCEPT}), ("not_publicly_found", None))

    def test_invalid_concept(self):
        self.assertEqual(match_orcid(VERSION, {"invalid"}, "invalid"), ("not_publicly_found", None))

    def test_relationship_and_normalization(self):
        identifiers = [
            {"external-id-type": "DOI", "external-id-relationship": "self",
             "external-id-value": "https://doi.org/" + VERSION},
            {"external-id-type": "doi", "external-id-relationship": "part-of",
             "external-id-value": CONCEPT}
        ]
        data = {"group": [{"work-summary": [{"external-ids": {"external-id": identifiers}}]}]}
        self.assertEqual(orcid_dois(data), {VERSION})

if __name__ == "__main__":
    unittest.main()
