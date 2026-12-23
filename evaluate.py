"""Score energy predictions overall and by evaluation group."""

import argparse
import csv
from collections import defaultdict
from math import isfinite
from pathlib import Path


def read_predictions(path):
    predictions = {}
    with path.open(newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != ["row_id", "energy_kwh"]:
            raise ValueError("Prediction header must be row_id,energy_kwh")
        for row in reader:
            row_id = row["row_id"]
            if not row_id or row_id in predictions:
                raise ValueError(f"Missing or duplicate row_id at line {reader.line_num}")
            try:
                value = float(row["energy_kwh"])
            except (TypeError, ValueError):
                raise ValueError(f"Invalid energy_kwh for {row_id}") from None
            if not isfinite(value) or value < 0:
                raise ValueError(f"Expected finite, non-negative energy_kwh for {row_id}")
            predictions[row_id] = value
    return predictions


def score(evaluation_path, predictions):
    totals = defaultdict(lambda: [0.0, 0.0, 0])
    with evaluation_path.open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            row_id = row["row_id"]
            try:
                prediction = predictions.pop(row_id)
            except KeyError:
                raise ValueError(f"Missing prediction for {row_id}") from None
            actual = float(row["energy_kwh"])
            error = abs(actual - prediction)
            for group in ("overall", row["evaluation_group"]):
                total = totals[group]
                total[0] += error
                total[1] += actual
                total[2] += 1
    if predictions:
        raise ValueError(f"Unexpected prediction row_id: {next(iter(predictions))}")
    if not totals:
        raise ValueError("The evaluation file has no records")
    for group, (error, energy, count) in totals.items():
        print(f"{group:15s} WAPE {100 * error / energy:6.2f}%  ({count:,} rows)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("evaluation", type=Path)
    parser.add_argument("predictions", type=Path)
    args = parser.parse_args()
    try:
        score(args.evaluation, read_predictions(args.predictions))
    except (OSError, ValueError, KeyError) as error:
        parser.exit(2, f"Error: {error}\n")


if __name__ == "__main__":
    main()
