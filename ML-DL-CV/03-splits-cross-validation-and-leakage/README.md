# Splits Cross Validation and Leakage

[ML-DL-CV overview](../README.md)

## In simple words

Evaluation should simulate the conditions in which predictions will be used.

## What to understand

Choose random, grouped, stratified, or time-based splits appropriately. Fit preprocessing only on training data within each fold.

## Real-world example

Future records must not inform a model evaluated on past-to-future forecasting.

## Common mistake

Scaling the full dataset before cross-validation.

## Check your understanding

Choose split strategies for patient records, images from the same video, and time-series data.

Run [evaluation_splits.py](evaluation_splits.py) from the repository root with `python ML-DL-CV/03-splits-cross-validation-and-leakage/evaluation_splits.py`. It compares a random split with a grouped customer split and checks for overlap.

## Recall check

- Explain the concept without reading the note.
- Explain why it fits the example and when you would choose something else.
- Describe one boundary or failure case before implementing.

## Reference

[Roadmap reference; explanations and exercises are original study notes](https://algomaster.io/roadmaps/ml). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
