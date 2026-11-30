"""Regression tests for the editorial inventory parser (not scientific validity)."""
import unittest
from audit_inventory import Atlas, summarize

def parse(html):
    parser = Atlas()
    parser.feed(html)
    parser.close()
    return parser.records

class InventoryTests(unittest.TestCase):
    def test_extract_fields_and_audit_note(self):
        rows = parse('<article id="pmid-123" data-model="Cell model" data-review="abstract"><p class="note external-source-audit">Audit</p></article>')
        self.assertEqual(rows, [{"id": "pmid-123", "model": "Cell model", "review": "abstract", "audit_note": True}])

    def test_duplicate_ids_detectable(self):
        html = '<article id="pmid-123" data-model="Cell model" data-review="abstract"></article>'
        report = summarize(parse(html * 2))
        self.assertEqual(report["records"], 2)
        self.assertEqual(report["unique_ids"], 1)

    def test_retracted_label_preserved(self):
        report = summarize(parse('<article id="pmid-123" data-model="Animal model" data-review="retracted"></article>'))
        self.assertEqual(report["review_labels"], {"retracted": 1})
        self.assertEqual(report["audit_notes"], 0)

    def test_missing_fields_not_invented(self):
        self.assertIsNone(parse('<article></article>')[0]["id"])

    def test_empty_document(self):
        self.assertEqual(summarize(parse("<main></main>"))["records"], 0)

if __name__ == "__main__":
    unittest.main()
