# Metrics Imbalance and Calibration

[ML-DL-CV overview](../README.md)

## In simple words

Metrics translate predictions into task-specific quality measures.

## What to understand

Compare precision, recall, F1, PR/ROC curves, MAE/RMSE, calibration, and threshold costs.

## Real-world example

For a rare condition, predicting negative every time can have high accuracy and no useful recall.

## Common mistake

Choosing accuracy alone or interpreting every score as a calibrated probability.

## Check your understanding

Build a confusion-matrix example and choose thresholds for two different error costs.

Run the companion [classification_metrics.py](classification_metrics.py) from the repository root with `python ML-DL-CV/08-metrics-imbalance-and-calibration/classification_metrics.py`. It compares precision/recall at two thresholds and reports a Brier score.

## Recall check

- Explain the concept without reading the note.
- Explain why it fits the example and when you would choose something else.
- Describe one boundary or failure case before implementing.

## Reference

[Roadmap reference; explanations and exercises are original study notes](https://algomaster.io/roadmaps/ml). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
