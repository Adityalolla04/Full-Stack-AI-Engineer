# Data Preparation and EDA

[ML-DL-CV overview](../README.md)

## In simple words

Understand the data before fitting a model.

## What to understand

Inspect missingness, duplicates, label quality, distributions, group structure, imbalance, and target leakage.

## Real-world example

Multiple records from one person may need to stay in the same split.

## Common mistake

Cleaning or selecting features using information from the final test set.

## Check your understanding

Create an EDA checklist for one existing dataset and list plausible leakage paths.

Run [data_preparation.py](data_preparation.py) from the repository root with `python ML-DL-CV/02-data-preparation-and-eda/data_preparation.py`. The example reports missing values, duplicate rows, category counts, and a simple imputation.

## Recall check

- Explain the concept without reading the note.
- Explain why it fits the example and when you would choose something else.
- Describe one boundary or failure case before implementing.

## Reference

[Roadmap reference; explanations and exercises are original study notes](https://algomaster.io/roadmaps/ml). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
