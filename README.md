# ITU 5G Energy Consumption Modelling

## Problem description

A network operator wants to estimate the energy use of a 5G base station under a given operating condition. Hardware, radio settings, traffic load, and the use of energy-saving mechanisms all affect consumption. An accurate model can help the operator evaluate equipment and settings before deploying them.

The original challenge asked participants to estimate consumption across operating conditions, generalize to radio products absent from training, and predict energy use under configurations absent from training. For example, can a model trained on several radio products estimate the consumption of a different product when its configuration and operating measurements are available?

## Get the real data

1. Open [Huawei NETOP Team's 5G Network Energy Consumption dataset](https://huggingface.co/datasets/netop/5G-Network-Energy-Consumption).
2. Sign in to Hugging Face and complete the dataset's access form. Review the terms shown on the page.
3. In [Files](https://huggingface.co/datasets/netop/5G-Network-Energy-Consumption/tree/main), download the three CSV files below. Place them in a local `data/` folder next to this README. The supplied `.gitignore` keeps the local data out of your Git commits.

| File | What it contains | Keys |
| --- | --- | --- |
| `BSinfo.csv` | Static radio and cell configuration, including radio unit product (`RUType`), bandwidth, frequency, antenna count, and maximum transmit power | `BS`, `CellName` |
| `CLstat.csv` | Hourly measurements of load and energy-saving activity for individual cells | `Time`, `BS`, `CellName` |
| `ECstat.csv` | Hourly base-station energy observations. Predict the `Energy` field on its published scale | `Time`, `BS` |

Huawei describes the release as eight days of normalized measurements from more than 1,000 radio units across 12 products. TabArena identifies the Huawei publication as a release of the measurements used in the competition. The original contest is closed, and this exercise uses your own reproducible evaluation splits. The Huawei data card lists the three measurement tables above. The exact competition test split and scoring weights have not been verified for this release.

## Build and evaluate your model

1. **Prepare the station-hour table.** Join hourly cell statistics to static equipment metadata on `BS` and `CellName`. Aggregate or reshape the cell features to one row per `BS` and `Time`, then join the `Energy` target. Check key uniqueness, unmatched rows, and missing values. Describe how you represent stations with multiple cells or products.
2. **Compare a baseline and a model.** Start with the median `Energy` from the training partition. Fit at least one regression model using hardware, configuration, and operating features. For each experiment, fit preprocessing and feature selection on the training partition. Exclude the target, measurements from later hours, and station IDs as inputs to the model for unseen equipment.
3. **Run three evaluations.** For known stations, hold out the latest available hours. For unseen products, select a sufficiently represented `RUType` and exclude every station containing it from training. For unseen configurations, preselect a sufficiently represented configuration value or combination, such as a bandwidth setting, and hold it out of training. Document how you resolve stations containing a mix of held-out and other configurations. Keep your final holdouts out of model selection and publish the split logic and group sizes.
4. **Report MAE and WAPE** for both methods on each split. MAE is the mean absolute error in the published target units. WAPE is 100 × the sum of absolute errors divided by the sum of absolute observed values. If that denominator is zero, report WAPE as undefined. The original contest used a final weighted relative-error score that emphasized new equipment and configurations. Here, separate holdout scores show performance in each setting.

## Submit

- Reproducible code or a notebook, a dependency list, and commands to regenerate your results.
- A CSV of held-out predictions with columns `experiment,Time,BS,Energy_pred`.
- A short report describing the joins, validation splits, baseline and model results, and where errors increase for unseen equipment or configurations.

## Sources

- [ITU AI for Good challenge overview](https://aiforgood.itu.int/event/ai-ml-for-5g-energy-consumption-modelling/)
- [Archived Zindi challenge statement and evaluation rules](https://zindi.world/competitions/aiml-for-5g-energy-consumption-modelling)
- [Huawei NETOP Team dataset and data dictionary](https://huggingface.co/datasets/netop/5G-Network-Energy-Consumption)
- [TabArena's dataset provenance notes](https://huggingface.co/datasets/TabArena/BeyondArena/blob/main/5g_energy_consumption/019db4c5-d45f-7c07-80c9-bdd75ea01338/dataset_metadata.dataset-mold-v1.json)
