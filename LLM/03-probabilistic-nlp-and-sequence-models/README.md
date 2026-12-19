# 3. Probabilistic NLP and Sequence Models

[Back to the LLM curriculum](../README.md) · [Companion example](probabilistic_nlp.py)

Language is ordered: a word's likely continuation depends on the words around it. Probabilistic language models describe that dependence with conditional probabilities. Sequence models use the same idea while maintaining a state that changes as each token is read.

## N-grams and context

The chain rule expresses the probability of a sequence as a product of conditional probabilities:

```text
P(w1, w2, ..., wn) = P(w1) P(w2 | w1) ... P(wn | w1, ..., wn-1)
```

In practice, an n-gram model approximates each next-word probability using only a short suffix of the preceding words. A bigram model, for example, estimates `P(next word | previous word)`. This makes the model relatively simple to count and inspect, but it misses information farther back in the sentence. Smoothing assigns some probability to sequences that were not observed in the training data, avoiding a zero probability merely because a phrase was absent from the sample.

For example, after “The money was deposited at the ...”, a bigram model sees only the immediately preceding word. It may not use “money” to distinguish a bank branch from a river bank.

## Recurrent models

An RNN processes tokens in order and carries a hidden state forward:

```text
h_t = f(x_t, h_(t-1))
```

The state summarizes information from earlier tokens. Basic RNNs can struggle to preserve useful information over long spans, in part because gradients may vanish or grow during training. LSTMs and GRUs use gates to control what information is retained or updated. They helped model longer dependencies, though processing tokens sequentially can limit parallelism.

Transformers use attention to relate tokens directly and are now common in large language models. Comparing n-grams and recurrent models is still useful: it shows what context means and why longer-range dependencies are difficult.

## Likelihood is not truth

A model assigns likelihood according to patterns in its training data. A fluent or probable sentence can still be false, outdated, or unsupported. Use separate evidence and evaluation when factual correctness matters.

For a small implementation, see the [companion example](probabilistic_nlp.py). The [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1) offers additional background.
