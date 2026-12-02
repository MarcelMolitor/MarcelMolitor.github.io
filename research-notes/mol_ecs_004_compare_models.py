"""Prototype the MOL-ECS-004 ACTIBATE long-term comparison on harmonized CSVs."""

import argparse
import csv
import json
from pathlib import Path

import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import Ridge
from sklearn.model_selection import KFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from mol_ecs_004_check_overlap import IL6_FIELDS, LIPID_FIELDS, read_participants, usable_number


MODELS = {
    "baseline": (0,),
    "baseline_plus_2ag": (0, 1),
    "baseline_plus_pge2": (0, 2),
    "baseline_plus_both": (0, 1, 2),
}


def paired_resampling_ranges(differences, draws=2000):
    """Describe sensitivity to participant mix conditional on fixed predictions."""
    rng = np.random.default_rng(42)
    means = np.empty((draws, differences.shape[1]))
    for draw in range(draws):
        sample = rng.integers(0, len(differences), size=len(differences))
        means[draw] = differences[sample].mean(axis=0)
    return np.quantile(means, [0.025, 0.975], axis=0).T.tolist()


def compare(lipids, inflammation):
    rows = []
    outcomes = []
    for key in sorted(lipids.keys() & inflammation.keys()):
        record = lipids[key] | inflammation[key]
        if not record["trial_arm"] or not all(usable_number(record[field])
                                              for field in (*LIPID_FIELDS, *IL6_FIELDS)):
            continue
        rows.append([float(record["baseline_il6"]), float(record["baseline_2ag"]),
                     float(record["baseline_pge2"]), record["trial_arm"]])
        outcomes.append(float(record["week24_il6"]))

    if len(rows) < 10:
        raise ValueError("Five-fold comparison requires at least 10 complete matched rows.")

    features = np.array(rows, dtype=object)
    target = np.array(outcomes)
    splits = list(KFold(n_splits=5, shuffle=True, random_state=4).split(features))
    absolute_errors = {}
    for model, numeric_columns in MODELS.items():
        preprocess = ColumnTransformer([
            ("scaled", StandardScaler(), list(numeric_columns)),
            ("arm", OneHotEncoder(handle_unknown="ignore"), [3]),
        ])
        pipeline = make_pipeline(preprocess, Ridge(alpha=1.0, solver="lsqr"))
        predictions = cross_val_predict(pipeline, features, target, cv=splits)
        absolute_errors[model] = np.abs(target - predictions)

    errors = {model: float(values.mean()) for model, values in absolute_errors.items()}
    combined_errors = absolute_errors["baseline_plus_both"]
    differences = np.column_stack([
        absolute_errors["baseline_plus_2ag"] - combined_errors,
        absolute_errors["baseline_plus_pge2"] - combined_errors,
    ])
    range_2ag, range_pge2 = paired_resampling_ranges(differences)

    return {
        "complete_matched_participants": len(rows),
        "folds": len(splits),
        "mean_absolute_error": errors,
        "error_reduction_vs_2ag": errors["baseline_plus_2ag"] - errors["baseline_plus_both"],
        "error_reduction_vs_pge2": errors["baseline_plus_pge2"] - errors["baseline_plus_both"],
        "descriptive_paired_resampling": {
            "method": "Participant resampling conditional on fixed out-of-fold predictions",
            "draws": 2000,
            "quantiles": [0.025, 0.975],
            "error_reduction_vs_2ag": range_2ag,
            "error_reduction_vs_pge2": range_pge2,
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lipids", type=Path)
    parser.add_argument("inflammation", type=Path)
    args = parser.parse_args()
    try:
        lipids = read_participants(args.lipids, LIPID_FIELDS)
        inflammation = read_participants(args.inflammation, (*IL6_FIELDS, "trial_arm"))
        report = compare(lipids, inflammation)
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        parser.exit(2, f"Comparison failed: {error}\n")
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
