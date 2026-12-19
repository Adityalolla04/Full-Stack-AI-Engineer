# 15. Reranking

Vector search is useful for finding likely matches quickly, but its first results are only candidates. A query and each document are usually embedded separately, so a nearest-neighbor score may miss details such as which year, product, or condition the user asked about.

Reranking adds a second scoring step. The retriever returns a manageable set of candidates; a reranker then compares each candidate with the query and sorts them by relevance. A cross-encoder reads the query and document together, which often gives it a more precise view of their relationship than separate embeddings do. This extra computation is why rerankers are usually applied to a shortlist rather than an entire collection.

## Example: finding the current policy

A search for a vacation policy might retrieve several passages about different years. A reranker can put the passage about the requested year ahead of older policy descriptions before the application sends the best candidates to the language model. Reranking can improve ordering, but it cannot recover a relevant passage that retrieval did not return.

## Cross-encoder example

```python
from sentence_transformers import CrossEncoder

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
query = "What is the 2026 vacation policy?"
retrieved_docs = [
    "In 2024, PTO is 15 days.",
    "In 2026, PTO increased to 20 days.",
    "Holiday schedule for 2026.",
]

# Score each query-document pair, then sort by score.
scores = reranker.predict([[query, doc] for doc in retrieved_docs])
ranked_results = sorted(
    zip(scores, retrieved_docs),
    key=lambda item: item[0],
    reverse=True,
)
print("Top result:", ranked_results[0][1])
```

The scores are relevance estimates for this model, not probabilities that a passage is correct. In a production retrieval pipeline, inspect the top candidates and measure whether reranking improves answer quality on the queries that matter.

## Key idea

Use retrieval to find candidates efficiently, then use reranking when the order of those candidates affects the answer. The added precision is most useful when the initial search returns several plausible but subtly different passages.
