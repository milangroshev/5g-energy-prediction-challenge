# 5G Base Station Energy Prediction

Build a regression model that estimates hourly energy use at a mobile-network base station. The deployment question is whether a model trained on existing stations can also make reliable estimates for stations it has never seen.

This student assignment is inspired by the 2023 ITU AI/ML for 5G-Energy Consumption Modelling challenge. It uses synthetic data and a classroom evaluation protocol. You can run it locally with Python 3.10 or later. No account or third-party package is needed for the starter code.

## Quick start

From the repository folder, run:

```bash
python3 baseline.py
python3 evaluate.py data/evaluation.csv baseline_predictions.csv
```

The baseline predicts the median hourly energy use in the training set for every row. The evaluator reports weighted absolute percentage error (WAPE) as a percentage, overall and for each evaluation group. Lower is better.

## Your task

1. Explore how energy varies with traffic load, hardware and sleep-mode use. Include at least one plot and describe a pattern you observe.
2. Train a regression model using `data/train.csv`. Use a chronological split within the training data for model selection. To check generalization during development, also try holding out entire stations from the training set.
3. Once you have chosen your model, predict every row in `data/evaluation.csv`. Use its `energy_kwh` column only for final scoring or error analysis. Exclude `row_id` and `evaluation_group` from the model. If you use `station_id`, explain how you handle unseen IDs.
4. Compare your results with the median baseline overall, on later hours for known stations, and on unseen stations. Explain where your model does well and where it struggles.

## Data

| File | Contents |
| --- | --- |
| `data/train.csv` | 14 days of hourly records for 24 base stations |
| `data/evaluation.csv` | The following 7 days for those 24 stations and 8 additional stations |

| Column | Meaning |
| --- | --- |
| `row_id` | Unique identifier used to join predictions to evaluation rows |
| `timestamp_utc` | Start of the hourly measurement interval in UTC |
| `station_id` | Synthetic base station identifier |
| `radio_type` | Radio hardware category (RRU or AAU) |
| `antennas` | Number of antenna elements |
| `bandwidth_mhz` | Configured channel bandwidth in MHz |
| `tx_power_dbm` | Configured transmit power in dBm |
| `traffic_load` | Fraction of available radio capacity used during the hour |
| `sleep_fraction` | Fraction of the hour spent in energy-saving mode |
| `energy_kwh` | Total energy used during the hour, in kWh. This is the prediction target |
| `evaluation_group` | `known_station` or `unseen_station`. Present only in the evaluation file |

The measurements were generated for this exercise. They represent plausible relationships among load, hardware, and sleep mode, with noise and differences among stations. Use the results to compare models within the exercise.

## What to submit

- A script or notebook that reproduces your results, with setup and run instructions.
- A `predictions.csv` with the header `row_id,energy_kwh` and one finite, non-negative prediction per evaluation row. Row order is flexible.
- A short report with your validation approach, features, overall and per-group scores, and an error analysis.

Score your submission with:

```bash
python3 evaluate.py data/evaluation.csv predictions.csv
```

For each group, WAPE is 100 × the sum of absolute errors divided by the sum of observed energy. The overall score applies this formula across all rows.

## Source

[ITU AI for Good event overview](https://aiforgood.itu.int/event/ai-ml-for-5g-energy-consumption-modelling/)
