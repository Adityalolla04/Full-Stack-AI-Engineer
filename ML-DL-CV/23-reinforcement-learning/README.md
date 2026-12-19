# Reinforcement Learning

[ML-DL-CV overview](../README.md)

## In simple terms

An agent learns a policy by taking actions in an environment and using rewards to improve future decisions. Unlike supervised learning, the agent discovers which actions work through interaction.

## Core ideas

- A state describes the situation; an action changes the state and earns a reward.
- A Q-value estimates the expected discounted return from an action in a state.
- Exploration gathers information; exploitation chooses the best-known action.
- Evaluation should use separate episodes and fixed policies, not only training rewards.

## Real-world example

A warehouse robot can learn routes that reach a destination while avoiding costly detours. Real deployment requires safe constraints and evaluation in simulation before testing physical equipment.

## Runnable Python example

Run [reinforcement_learning.py](reinforcement_learning.py) from the repository root:

```bash
python ML-DL-CV/23-reinforcement-learning/reinforcement_learning.py
```

The script trains tabular Q-learning in a small gridworld and prints the greedy route after training.

## Check your understanding

Explain how the discount factor affects delayed rewards and why an agent must sometimes explore rather than always choose its current highest Q-value.
