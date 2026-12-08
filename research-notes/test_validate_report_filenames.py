"""Regression tests for research report basename validation."""
import unittest
from validate_dataset import valid_report_filename

class ReportFilenameTests(unittest.TestCase):
    def test_existing_case_styles(self):
        for name in ("MOL-ECS-001-AUDIT.md", "MOL-ECS-001-followup-2026-12-08.md",
                     "mol-ecs-001-reopened-panel-audit.md"):
            with self.subTest(name=name):
                self.assertTrue(valid_report_filename("MOL-ECS-001", name))

    def test_wrong_hypothesis(self):
        self.assertFalse(valid_report_filename("MOL-ECS-001", "MOL-ECS-002-audit.md"))

    def test_reject_paths(self):
        for name in ("../MOL-ECS-001-audit.md", "MOL-ECS-001-../audit.md",
                     "MOL-ECS-001-a/b.md", "MOL-ECS-001-a\\b.md",
                     "MOL-ECS-001-a%2Fb.md"):
            with self.subTest(name=name):
                self.assertFalse(valid_report_filename("MOL-ECS-001", name))

    def test_reject_invalid_suffix(self):
        for name in ("MOL-ECS-001-.md", "MOL-ECS-001-a--b.md", "MOL-ECS-001-a.md.exe",
                     "MOL-ECS-001-a b.md", "MOL-ECS-001-ä.md", None):
            with self.subTest(name=name):
                self.assertFalse(valid_report_filename("MOL-ECS-001", name))

    def test_extended_ids(self):
        self.assertTrue(valid_report_filename("MOL-ECS-BBB-001", "MOL-ECS-BBB-001-barrier.md"))
        self.assertTrue(valid_report_filename("MOL-GPR18-004", "MOL-GPR18-004-lysosome.md"))

if __name__ == "__main__":
    unittest.main()
