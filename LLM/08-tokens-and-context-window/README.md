# 8. Tokens and Context Windows

Language models operate on tokens rather than whole words. A tokenizer might encode a common word as one token and split an uncommon word into several pieces. Spaces, punctuation, and non-English text also affect token counts. The exact tokenization depends on the model's tokenizer, so a word count is only a rough estimate.

## The context window

A model's context window limits how many tokens it can process in one request. The input may include system instructions, conversation history, tool descriptions, and retrieved passages, not just the latest user message. Generated tokens also use the available budget, so a long prompt can leave less room for the response. The limit varies by model and service.

For example, before sending a long statement to a model, count the tokens with that model's tokenizer and leave room for instructions and the answer. If the document does not fit, it may need to be split, summarized, or searched in smaller passages.

## Tokenization and position

Byte-pair encoding (BPE) is one common tokenization approach, though models use different tokenizers and variations. Positional information helps a Transformer distinguish the order of tokens. Rotary positional embeddings (RoPE), used by many models, apply position-dependent rotations to query and key representations; they are not literal timestamps attached to words.

## Counting with `tiktoken`

This example uses the `o200k_base` encoding. Use the encoding associated with your target model when one is known; this count is not a universal tokenizer measurement.

```python
import tiktoken

encoding = tiktoken.get_encoding("o200k_base")
statement = "Transaction 1: Amazon $45.99. Transaction 2: Grocery store $62.10."
token_count = len(encoding.encode(statement))

print(f"Token count: {token_count}")

context_limit = 128_000  # Example limit only; check the selected model.
if token_count > context_limit:
    print("The statement is larger than this example context limit.")
```

In an application, count the complete request—not only the document—and reserve tokens for the model's response.
