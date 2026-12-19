# Optimization and Regularization

[ML-DL-CV overview](../README.md)

## In simple words

Training choices influence convergence and generalization.

## What to understand

Compare learning rates, SGD/momentum/Adam, schedules, weight decay, dropout, early stopping, and train/eval modes.

## Real-world example

A training loss falling while validation loss rises suggests a generalization problem.

## Common mistake

Treating batch normalization and dropout as interchangeable or leaving evaluation in training mode.

## Check your understanding

Diagnose three hypothetical training curves and propose one controlled experiment for each.

Run the companion [optimization.py](optimization.py) from the repository root with `python ML-DL-CV/11-optimization-and-regularization/optimization.py`. It compares SGD, momentum, Adam, and an L2 penalty on a small objective.

## Recall check

- Explain the concept without reading the note.
- Explain why it fits the example and when you would choose something else.
- Describe one boundary or failure case before implementing.

## Reference

[Roadmap reference; explanations and exercises are original study notes](https://algomaster.io/roadmaps/dl). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
