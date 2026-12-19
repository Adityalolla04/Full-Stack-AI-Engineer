# Transfer Learning and Fine Tuning

[ML-DL-CV overview](../README.md)

## In simple words

Reuse pretrained representations rather than learning every feature from scratch.

## What to understand

Compare frozen-feature extraction with partial/full fine-tuning; align preprocessing and learning rates with the pretrained model.

## Real-world example

A limited image dataset may benefit from a pretrained encoder and a smaller task-specific head.

## Common mistake

Unfreezing everything immediately without monitoring overfitting.

## Check your understanding

Plan staged fine-tuning and compare it with a frozen baseline.

Run the companion [transfer_learning.py](transfer_learning.py) from the repository root with `python ML-DL-CV/13-transfer-learning-and-fine-tuning/transfer_learning.py`. It demonstrates freezing a feature extractor and training a task head; its toy backbone is randomly initialized, not pretrained.

## Recall check

- Explain the concept without reading the note.
- Explain why it fits the example and when you would choose something else.
- Describe one boundary or failure case before implementing.

## Reference

[Roadmap reference; explanations and exercises are original study notes](https://algomaster.io/roadmaps/dl). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
