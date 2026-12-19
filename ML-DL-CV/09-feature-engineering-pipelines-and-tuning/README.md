# Feature Engineering Pipelines and Tuning

[ML-DL-CV overview](../README.md)

## In simple words

A pipeline keeps transformation and estimation steps consistent.

## What to understand

Fit transformations inside training folds, tune against validation, and reserve the test set for final assessment.

## Real-world example

Imputation learned from training data should be reused consistently at inference.

## Common mistake

Tuning until the test score looks good.

## Check your understanding

Sketch a leakage-safe preprocessing and model-selection workflow with a baseline.

Run the companion [feature_pipelines.py](feature_pipelines.py) from the repository root with `python ML-DL-CV/09-feature-engineering-pipelines-and-tuning/feature_pipelines.py`. It keeps imputation, scaling, and encoding inside cross-validated model selection.

## Recall check

- Explain the concept without reading the note.
- Explain why it fits the example and when you would choose something else.
- Describe one boundary or failure case before implementing.

## Reference

[Roadmap reference; explanations and exercises are original study notes](https://algomaster.io/roadmaps/ml). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
