# Semantic and Instance Segmentation

[ML-DL-CV overview](../README.md)

## In simple words

Semantic segmentation labels pixels; instance segmentation also distinguishes individual objects.

## What to understand

Study masks, pixel/class imbalance, IoU/Dice, boundary quality, and annotation consistency.

## Real-world example

Two adjacent people share a semantic class but require separate instance masks.

## Common mistake

Using overall pixel accuracy on a background-dominated dataset as the only metric.

## Check your understanding

Compare semantic and instance outputs for a crowded scene and choose evaluation measures.

Run the companion [segmentation.py](segmentation.py) from the repository root with `python ML-DL-CV/15-semantic-and-instance-segmentation/segmentation.py`. It calculates mask IoU and Dice on tiny semantic and instance examples.

## Recall check

- Explain the concept without reading the note.
- Explain why it fits the example and when you would choose something else.
- Describe one boundary or failure case before implementing.

## Reference

[Roadmap reference; explanations and exercises are original study notes](https://algomaster.io/roadmaps/dl). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
