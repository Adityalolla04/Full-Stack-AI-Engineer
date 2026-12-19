# 4. Attention and Transformers

Attention lets a model build a representation of each token using information from other tokens. In self-attention, the model creates a query, key, and value vector for each position. It compares each query with the keys, turns those scores into weights, and uses the weights to combine the values.

Scaled dot-product attention is commonly written as:

```text
Attention(Q, K, V) = softmax(Q K^T / sqrt(d_k)) V
```

The scale `sqrt(d_k)` helps keep scores in a range where the softmax behaves well. Multiple attention heads perform this operation with different learned projections. Heads can capture different relationships, but it is too strong to assume that any particular head always represents a human-readable idea such as grammar or emotion.

## Why context matters

In “I checked the balance in my account” and “I lost my balance on the stairs,” nearby words help distinguish two senses of *balance*. Attention gives a Transformer a way to connect relevant words even when they are far apart.

Transformers can process the positions in an input in parallel during training, unlike a recurrent network that must update its state token by token. Decoder-only language models still generate text one token at a time. They use a causal mask so a position cannot attend to future tokens that have not been generated yet. Attention also has a cost that grows quickly with sequence length, which is one reason long contexts can be expensive.

## The core calculation in PyTorch

This function assumes `query`, `key`, and `value` have compatible shapes. It demonstrates unmasked attention; a decoder language model must apply a causal mask to `scores` before the softmax.

```python
import math
import torch


def calculate_attention(query: torch.Tensor,
                        key: torch.Tensor,
                        value: torch.Tensor) -> torch.Tensor:
    scores = query @ key.transpose(-2, -1)
    scores = scores / math.sqrt(query.size(-1))
    weights = torch.softmax(scores, dim=-1)
    return weights @ value
```

The function is only one part of a Transformer. A complete model also needs token and positional information, learned projections, multiple heads, feed-forward layers, residual connections, and normalization.
