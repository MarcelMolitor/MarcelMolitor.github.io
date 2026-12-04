"""Synthetic tests only; no human or animal measurements."""
import csv
import tempfile
import unittest
from pathlib import Path

from mol_ecs_004_screen_longitudinal import screen

UNITS = {"2-AG": "nmol/L", "PGE2": "nmol/L", "IL-6": "pg/mL"}
ROWS = [
    ["a", 0, "2-AG", 1, "nmol/L", "quantified"],
    ["a", 0, "PGE2", 2, "nmol/L", "quantified"],
    ["a", 24, "IL-6", 3, "pg/mL", "quantified"],
    ["b", 0, "2-AG", 1, "nmol/L", "quantified"],
    ["b", 0, "PGE2", "", "nmol/L", "below_lloq"],
    ["b", 24, "IL-6", 3, "pg/mL", "quantified"],
    ["a", 48, "IL-6", 4, "pg/mL", "quantified"],
]


class ScreenTests(unittest.TestCase):
    def run_screen(self, rows, early=0, late=24):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "test.csv"
            with path.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(["unit_id", "time_hours", "analyte", "value", "unit", "status"])
                writer.writerows(rows)
            return screen(path, early, late, UNITS)

    def test_count_unique_units_and_censoring(self):
        result = self.run_screen(ROWS)
        self.assertEqual(result["biological_units"], 2)
        self.assertEqual(result["complete_temporal_units"], 1)
        self.assertEqual(result["unavailable_selected_measurements"], {"PGE2:below_lloq": 1})

    def test_wrong_time_not_matched(self):
        result = self.run_screen(ROWS, late=48)
        self.assertEqual(result["complete_temporal_units"], 1)
        self.assertEqual(result["unavailable_selected_measurements"]["IL-6:absent"], 1)

    def test_reject_non_temporal(self):
        with self.assertRaisesRegex(ValueError, "strictly later"):
            self.run_screen(ROWS, late=0)

    def test_duplicate_rejected(self):
        with self.assertRaisesRegex(ValueError, "Duplicate selected"):
            self.run_screen(ROWS + [ROWS[0]])

    def test_unit_mismatch_rejected(self):
        rows = [r[:] for r in ROWS]
        rows[0][4] = "ng/mL"
        with self.assertRaisesRegex(ValueError, "Unit mismatch"):
            self.run_screen(rows)

    def test_nonfinite_quantity_rejected(self):
        rows = [r[:] for r in ROWS]
        rows[0][3] = "nan"
        with self.assertRaisesRegex(ValueError, "finite numeric"):
            self.run_screen(rows)


if __name__ == "__main__":
    unittest.main(verbosity=2)
