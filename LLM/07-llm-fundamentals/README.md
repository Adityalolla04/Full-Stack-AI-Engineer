# 7. LLM Fundamentals

Large language models (LLMs) learn statistical patterns from text and use those patterns to generate or transform language. They do not retrieve a fact from a database simply because it sounds plausible; their output is shaped by the prompt, training, and decoding method.

## From pretraining to an assistant

During pretraining, a model is commonly taught to predict missing or next tokens from a large collection of text. This builds general language capabilities and associations. Many chat models are then instruction-tuned on examples of requests and responses. Some are further optimized using human preferences; reinforcement learning from human feedback (RLHF) is one approach, alongside other preference-training methods. These stages can make a model easier to use, but they do not ensure that it is always helpful, safe, or factual.

## Autoregressive generation

An autoregressive model predicts a distribution over the next token, appends a selected token to its context, and repeats. The decoder may choose the most likely token (greedy decoding) or sample from the distribution. Sampling settings affect variety and repeatability.

The following is pseudocode; model and tokenizer APIs differ:

```python
prompt = "The account statement shows a large increase in spending on"
input_ids = tokenizer.encode(prompt)

for _ in range(10):
    logits = model(input_ids)
    next_token = sample(logits[-1])  # Greedy decoding could use argmax instead.
    input_ids.append(next_token)

print(tokenizer.decode(input_ids))
```

Each iteration adds one token, which may be a word, part of a word, punctuation, or another token type. A generated financial summary should describe the supplied data; plausible continuation alone is not evidence that a recommendation is appropriate.

## Scaling and capability

Research on scaling laws describes empirical relationships among model size, training data, compute, and measured loss. It is not a rule that any linear increase in model size or data produces a predictable increase in general intelligence. Data quality, training methods, evaluation, and inference all affect what a model can do.