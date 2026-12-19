# 11. Embeddings

An embedding model maps text to a numeric vector. The model learns a space in which texts used in related ways often have vectors that are close under a suitable distance or similarity measure. This supports semantic search: a query about “time off” may retrieve a policy that says “paid leave,” even without an exact keyword match.

An embedding is not a complete or guaranteed representation of a passage's meaning. Different models produce different vectors and dimensions, and a similarity score is useful only in the context of a particular model and task. Sparse methods such as BM25 can be stronger for exact names, codes, or rare terms; combining lexical and vector search can work well.

## Create and compare embeddings

The `all-MiniLM-L6-v2` Sentence Transformers model produces 384-dimensional vectors. Its output dimension is a property of that model, not a standard for all embeddings. Install the package with `python -m pip install sentence-transformers`.

```python
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")
incidents = [
    "Fiber cut near the site; a repair crew was dispatched.",
    "Router failure caused a network outage.",
    "The office will close early on Friday.",
]

incident_vectors = model.encode(incidents, normalize_embeddings=True)
query_vector = model.encode(
    "A router problem interrupted network service.",
    normalize_embeddings=True,
)
scores = util.cos_sim(query_vector, incident_vectors)[0]

for text, score in sorted(
    zip(incidents, scores),
    key=lambda item: item[1],
    reverse=True,
):
    print(f"{score:.3f}: {text}")
```

The highest score ranks the closest candidate in this small example; it is not a calibrated probability that the passages are equivalent. Use the same model and preprocessing for documents and queries, then evaluate retrieval on examples from your own data.

For a companion implementation that compares network incident descriptions, see [embeddings.py](embeddings.py).
