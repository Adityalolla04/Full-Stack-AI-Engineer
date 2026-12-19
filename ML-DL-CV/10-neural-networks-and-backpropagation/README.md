# Neural Networks and Backpropagation

[ML-DL-CV overview](../README.md)

## In simple words

Neural networks compose parameterized layers and learn through gradients.

## What to understand

Understand forward computation, loss, chain rule, batching, parameter updates, and tensor shapes.

## Real-world example

A classification network's final layer and loss must agree on labels and output interpretation.

## Common mistake

Mixing incompatible output activations and losses.

## Check your understanding

Trace a tiny network's forward pass, loss, and backward gradients; check that each tensor shape matches its layer.

Run the companion [neural_network_from_scratch.py](neural_network_from_scratch.py) from the repository root with `python ML-DL-CV/10-neural-networks-and-backpropagation/neural_network_from_scratch.py`. It trains a small tanh network on XOR using explicit backpropagation.

## Recall check

- Explain the concept without reading the note.
- Explain why it fits the example and when you would choose something else.
- Describe one boundary or failure case before implementing.

## Reference

[Roadmap reference; explanations and exercises are original study notes](https://algomaster.io/roadmaps/dl). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
