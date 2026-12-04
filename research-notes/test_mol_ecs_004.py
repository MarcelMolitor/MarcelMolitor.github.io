"""Synthetic software regression tests; no biological data or claims."""
import csv
import tempfile
import unittest
from pathlib import Path

import numpy as np

from mol_ecs_004_check_overlap import LIPID_FIELDS, read_participants, summarize
from mol_ecs_004_compare_models import MODELS, compare


def synthetic_exports(prefix="train", n=40, seed=1):
    rng = np.random.default_rng(seed)
    lipids, inflammation = {}, {}
    for i in range(n):
        key = f"{prefix}-{i:03}"
        a, b, baseline = rng.uniform(1, 5, 3)
        arm = "A" if i % 2 else "B"
        outcome = 10 + 2*a + 3*b + baseline + (arm == "B")
        lipids[key] = {"baseline_2ag": str(a), "baseline_pge2": str(b)}
        inflammation[key] = {"baseline_il6": str(baseline),
                             "week24_il6": str(outcome), "trial_arm": arm}
    return lipids, inflammation


class ComparisonTests(unittest.TestCase):
    def test_reproducible_cross_validation(self):
        lipids, inflammation = synthetic_exports()
        first = compare(lipids, inflammation)
        self.assertEqual(first, compare(lipids, inflammation))
        self.assertEqual(first["folds"], 5)
        self.assertEqual(first["evaluation_participants"], 40)
        self.assertEqual(set(first["mean_absolute_error"]), set(MODELS))
        self.assertGreater(first["error_reduction_vs_2ag"], 0)
        self.assertGreater(first["error_reduction_vs_pge2"], 0)
        self.assertNotIn("minimum_improvement_check", first)

    def test_independent_validation_and_threshold(self):
        lipids, inflammation = synthetic_exports()
        validation = synthetic_exports("validation", 20, seed=2)
        result = compare(lipids, inflammation, validation, minimum_improvement=0.01)
        self.assertEqual(result["evaluation_mode"], "independent_validation")
        self.assertEqual(result["evaluation_participants"], 20)
        self.assertIsNone(result["folds"])
        self.assertTrue(result["minimum_improvement_check"]["point_estimates_meet_threshold_against_both"])

    def test_reject_overlap(self):
        lipids, inflammation = synthetic_exports()
        with self.assertRaisesRegex(ValueError, "overlapping participant"):
            compare(lipids, inflammation, (lipids, inflammation))

    def test_reject_unknown_validation_arm(self):
        lipids, inflammation = synthetic_exports()
        validation = synthetic_exports("validation", 20, seed=2)
        next(iter(validation[1].values()))["trial_arm"] = "unknown"
        with self.assertRaisesRegex(ValueError, "trial-arm labels"):
            compare(lipids, inflammation, validation)

    def test_missing_values_use_common_complete_rows(self):
        lipids, inflammation = synthetic_exports()
        lipids["train-000"]["baseline_2ag"] = ""
        inflammation["train-001"]["baseline_il6"] = "nan"
        self.assertEqual(summarize(lipids, inflammation)["complete_matched_participants"], 38)
        self.assertEqual(compare(lipids, inflammation)["evaluation_participants"], 38)

    def test_reject_small_sample_or_invalid_threshold(self):
        lipids, inflammation = synthetic_exports(n=9)
        with self.assertRaisesRegex(ValueError, "At least 10"):
            compare(lipids, inflammation)
        lipids, inflammation = synthetic_exports()
        for threshold in (0, -1, float("nan"), float("inf")):
            with self.assertRaisesRegex(ValueError, "positive, finite"):
                compare(lipids, inflammation, minimum_improvement=threshold)

    def test_duplicate_participant_keys_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "lipids.csv"
            with path.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.writer(stream)
                writer.writerow(["participant_id", *LIPID_FIELDS])
                writer.writerows([["duplicate", 1, 2], ["duplicate", 3, 4]])
            with self.assertRaisesRegex(ValueError, "duplicate key"):
                read_participants(path, LIPID_FIELDS)


if __name__ == "__main__":
    unittest.main(verbosity=2)
