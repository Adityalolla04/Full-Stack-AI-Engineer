# Sequence Models and Attention

[ML-DL-CV overview](../README.md)

## In simple words

Sequence architectures handle ordered information and context.

## What to understand

Review RNN/LSTM/GRU state, padding/masking, attention, and transformer roles; link to the LLM track for detail.

## Real-world example

A padded sequence should not treat padding as meaningful evidence.

## Common mistake

Ignoring masks or leaking future information in a causal task.

## Check your understanding

Compare recurrent and attention-based approaches for a sequence classification problem.

Run the companion [sequence_models.py](sequence_models.py) from the repository root with `python ML-DL-CV/16-sequence-models-and-attention/sequence_models.py`. It traces a recurrent state and attention weights while masking padding.

## Recall check

- Explain the concept without reading the note.
- Explain why it fits the example and when you would choose something else.
- Describe one boundary or failure case before implementing.

## Reference

[Roadmap reference; explanations and exercises are original study notes](https://algomaster.io/roadmaps/dl). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
