"""Prototype the MOL-ECS-004 ACTIBATE long-term comparison on harmonized CSVs."""

import argparse
import csv
import json
import math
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


def complete_rows(lipids, inflammation):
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

    return np.array(rows, dtype=object), np.array(outcomes)


def compare(lipids, inflammation, validation=None, minimum_improvement=None):
    if minimum_improvement is not None and (not math.isfinite(minimum_improvement) or minimum_improvement <= 0):
        raise ValueError("Minimum improvement must be a positive, finite MAE difference.")
    features, target = complete_rows(lipids, inflammation)
    if len(target) < 10:
        raise ValueError("At least 10 complete matched training rows are required.")

    if validation is None:
        evaluation_target = target
        splits = list(KFold(n_splits=5, shuffle=True, random_state=4).split(features))
        evaluation_mode = "five_fold_cross_validation"
    else:
        validation_lipids, validation_inflammation = validation
        training_keys = lipids.keys() | inflammation.keys()
        validation_keys = validation_lipids.keys() | validation_inflammation.keys()
        if training_keys & validation_keys:
            raise ValueError("Training and validation exports contain overlapping participant keys.")
        evaluation_features, evaluation_target = complete_rows(*validation)
        if len(evaluation_target) < 2:
            raise ValueError("Independent validation requires at least two complete matched rows.")
        if set(evaluation_features[:, 3]) - set(features[:, 3]):
            raise ValueError("Validation contains trial-arm labels absent from complete training rows.")
        splits = None
        evaluation_mode = "independent_validation"

    absolute_errors = {}
    for model, numeric_columns in MODELS.items():
        preprocess = ColumnTransformer([
            ("scaled", StandardScaler(), list(numeric_columns)),
            ("arm", OneHotEncoder(handle_unknown="ignore"), [3]),
        ])
        pipeline = make_pipeline(preprocess, Ridge(alpha=1.0, solver="lsqr"))
        if splits is None:
            pipeline.fit(features, target)
            predictions = pipeline.predict(evaluation_features)
        else:
            predictions = cross_val_predict(pipeline, features, target, cv=splits)
        absolute_errors[model] = np.abs(evaluation_target - predictions)

    errors = {model: float(values.mean()) for model, values in absolute_errors.items()}
    combined_errors = absolute_errors["baseline_plus_both"]
    differences = np.column_stack([
        absolute_errors["baseline_plus_2ag"] - combined_errors,
        absolute_errors["baseline_plus_pge2"] - combined_errors,
    ])
    range_2ag, range_pge2 = paired_resampling_ranges(differences)

    report = {
        "evaluation_mode": evaluation_mode,
        "complete_matched_participants": len(target),
        "evaluation_participants": len(evaluation_target),
        "folds": len(splits) if splits is not None else None,
        "mean_absolute_error": errors,
        "error_reduction_vs_2ag": errors["baseline_plus_2ag"] - errors["baseline_plus_both"],
        "error_reduction_vs_pge2": errors["baseline_plus_pge2"] - errors["baseline_plus_both"],
        "descriptive_paired_resampling": {
            "method": "Participant resampling conditional on fixed evaluation predictions",
            "draws": 2000,
            "quantiles": [0.025, 0.975],
            "error_reduction_vs_2ag": range_2ag,
            "error_reduction_vs_pge2": range_pge2,
        },
    }
    if minimum_improvement is not None:
        report["minimum_improvement_check"] = {
            "threshold_in_outcome_units": minimum_improvement,
            "point_estimates_meet_threshold_against_both": all(
                report[key] >= minimum_improvement
                for key in ("error_reduction_vs_2ag", "error_reduction_vs_pge2")
            ),
            "descriptive_ranges_entirely_at_or_above_threshold": (
                min(range_2ag[0], range_pge2[0]) >= minimum_improvement
            ),
        }
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lipids", type=Path)
    parser.add_argument("inflammation", type=Path)
    parser.add_argument("--validation-lipids", type=Path)
    parser.add_argument("--validation-il6", type=Path)
    parser.add_argument("--minimum-improvement", type=float,
                        help="Prespecified absolute MAE reduction in the input IL-6 outcome units")
    args = parser.parse_args()
    if bool(args.validation_lipids) != bool(args.validation_il6):
        parser.error("Provide both validation CSVs or neither.")
    try:
        lipids = read_participants(args.lipids, LIPID_FIELDS)
        inflammation = read_participants(args.inflammation, (*IL6_FIELDS, "trial_arm"))
        validation = (
            read_participants(args.validation_lipids, LIPID_FIELDS),
            read_participants(args.validation_il6, (*IL6_FIELDS, "trial_arm")),
        ) if args.validation_lipids else None
        report = compare(lipids, inflammation, validation, args.minimum_improvement)
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        parser.exit(2, f"Comparison failed: {error}\n")
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
