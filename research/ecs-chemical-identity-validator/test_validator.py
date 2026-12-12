"""Unit tests for deterministic, network-free validator helpers."""
import unittest
import validate_chemical_identities as validator

class DuplicateValueTests(unittest.TestCase):
    def test_detects_repeated_values(self):
        self.assertEqual(validator.duplicate_values(["CBD", "OEA", "CBD"]), ["CBD"])

    def test_ignores_blank_values_and_whitespace(self):
        self.assertEqual(validator.duplicate_values(["", "  ", "OEA", " OEA "]), ["OEA"])

    def test_no_duplicates(self):
        self.assertEqual(validator.duplicate_values(["AEA", "2-AG", "CBD"]), [])

if __name__ == "__main__":
    unittest.main()
