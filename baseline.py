"""Create a prediction for each evaluation row using the training median."""

import csv
from pathlib import Path
from statistics import median


def main():
    data = Path(__file__).resolve().parent / "data"
    with (data / "train.csv").open(newline="", encoding="utf-8") as file:
        prediction = median(float(row["energy_kwh"]) for row in csv.DictReader(file))

    destination = Path("baseline_predictions.csv")
    with (
        (data / "evaluation.csv").open(newline="", encoding="utf-8") as source,
        destination.open("w", newline="", encoding="utf-8") as output,
    ):
        writer = csv.writer(output)
        writer.writerow(["row_id", "energy_kwh"])
        for row in csv.DictReader(source):
            writer.writerow([row["row_id"], prediction])

    print(f"Wrote {destination} (training median: {prediction:.4f} kWh)")


if __name__ == "__main__":
    main()
