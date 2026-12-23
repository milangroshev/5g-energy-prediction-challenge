# 5G Base Station Energy Prediction

An assignment adapted from the 2023 ITU AI/ML for 5G-Energy Consumption Modelling challenge. The supplied data are synthetic. You can run the starter code locally with Python 3.10 or later using the standard library.

## Problem description

A mobile-network operator needs to estimate how much energy a 5G base station will use under a given operating condition. Hourly energy use depends on the radio hardware, antenna count, channel bandwidth, configured transmit power, traffic load, and the time the radio spends in energy-saving modes. An accurate model can help the operator compare deployment configurations and identify opportunities for saving energy.

Build a regression model that uses those inputs to estimate **the total energy consumed by one base station over one hour, in kWh**. Assume that the traffic load and sleep fraction for the hour are supplied as inputs.

### Original challenge objectives

1. **Estimate energy use under different operating conditions.** Learn how equipment, radio settings, traffic, and energy-saving features affect consumption.
2. **Generalize to new equipment.** Given measurements from existing products, estimate energy use for a base-station product absent from training.
3. **Generalize to new settings.** Estimate energy use at a transmit-power setting or other configuration absent from training. For example, an operator could ask for an estimate at 45 dBm after measuring stations at 43 and 46 dBm.

### How this assignment tests generalization

The supplied evaluation set covers later hours for known stations and later hours for eight stations held out of training. This tests transfer across station IDs. A held-out station can share a radio type or configuration with training stations. To investigate the original challenge's configuration objective, you can separately hold out a bandwidth or transmit-power value within `data/train.csv` and report the resulting error as an additional experiment. Explain whether stations in that experiment overlap between training and validation.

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

The original competition used base-station inventory, hourly cell counters, and hourly energy measurements. The two CSVs above provide a simplified, synthetic station-level dataset. The records represent plausible relationships among load, hardware, and sleep mode, with noise and differences among stations. Use the results to compare models within the exercise.

## What to submit

- A script or notebook that reproduces your results, with setup and run instructions.
- A `predictions.csv` with the header `row_id,energy_kwh` and one finite, non-negative prediction per evaluation row. Row order is flexible.
- A short report with your validation approach, features, overall and per-group scores, and an error analysis.

Score your submission with:

```bash
python3 evaluate.py data/evaluation.csv predictions.csv
```

For each group, WAPE is 100 × the sum of absolute errors divided by the sum of observed energy. The overall score applies this formula across all rows.

The original final leaderboard used a weighted relative-error score that emphasized new equipment and configurations. Here the scorer reports WAPE separately for the known and unseen station groups, so you can see how your model transfers to new sites.

## Sources

- [ITU AI for Good event overview](https://aiforgood.itu.int/event/ai-ml-for-5g-energy-consumption-modelling/)
- [Original competition brief and evaluation rules on Zindi](https://zindi.world/competitions/aiml-for-5g-energy-consumption-modelling)
- [Original competition data description on Zindi](https://zindi.world/competitions/aiml-for-5g-energy-consumption-modelling/data)
