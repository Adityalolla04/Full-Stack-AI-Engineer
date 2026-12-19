# Object Detection

[ML-DL-CV overview](../README.md)

## In simple words

Detection identifies both category and location of objects.

## What to understand

Learn bounding boxes, IoU, matching, confidence thresholds, non-maximum suppression, and mAP conventions.

## Real-world example

A correct class with a poorly located box may still be a failed detection.

## Common mistake

Comparing mAP values without matching thresholds, datasets, and evaluation definitions.

## Check your understanding

Trace a simple box-overlap example and list false-positive/false-negative detection cases.

Run the companion [object_detection.py](object_detection.py) from the repository root with `python ML-DL-CV/14-object-detection/object_detection.py`. It calculates box IoU and applies non-maximum suppression to toy detections.

## Recall check

- Explain the concept without reading the note.
- Explain why it fits the example and when you would choose something else.
- Describe one boundary or failure case before implementing.

## Reference

[Roadmap reference; explanations and exercises are original study notes](https://algomaster.io/roadmaps/dl). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
