import unittest
from unittest.mock import patch, MagicMock
import json
from import_literature import identity, collect

class ImportTests(unittest.TestCase):
    def test_identity(self):
        self.assertEqual(identity({"doi":"10.1234/ABC"}), "doi:10.1234/abc")
        self.assertEqual(identity({"pmid":"123"}), "pmid:123")

    @patch("import_literature.urllib.request.urlopen")
    def test_duplicate(self, urlopen):
        rows = [{"source":"MED","id":"123","pmid":"123","title":"Example"},
                {"source":"MED","id":"123","pmid":"123","doi":"10.1234/example","title":"Example"}]
        response = MagicMock()
        response.__enter__.return_value.read.return_value = json.dumps(
            {"hitCount":2,"resultList":{"result":rows},"nextCursorMark":"*"})
        urlopen.return_value = response
        result = collect(1)
        self.assertEqual(result["unique_candidates"], 1)
        self.assertEqual(result["records"][0]["doi"], "10.1234/example")
        self.assertEqual(result["records"][0]["review_status"], "unreviewed")
        self.assertTrue(result["pagination_exhausted"])

if __name__ == "__main__":
    unittest.main()
