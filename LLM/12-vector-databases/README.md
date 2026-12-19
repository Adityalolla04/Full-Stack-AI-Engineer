# 12. Vector Databases

A vector database stores vectors and provides ways to search for nearby ones. Records commonly include the source text and metadata alongside each vector, so an application can return the passage and filter by fields such as department or region. This makes vector databases useful for semantic retrieval, though a conventional database can be sufficient for a small collection.

## Nearest-neighbor search

An exact nearest-neighbor search compares a query with every stored vector. That may be acceptable for small collections, but becomes expensive as the collection grows. Approximate nearest-neighbor (ANN) indexes trade some recall for faster search. Hierarchical Navigable Small World (HNSW) is one common graph-based index; not every vector database uses it, and its settings affect the speed/recall trade-off.

The distance metric also matters. Cosine similarity compares vector directions, while Euclidean distance measures straight-line distance. The embedding model and database must use compatible assumptions; normalized vectors can make some metrics produce equivalent rankings, but this should be checked rather than assumed.

## Add and search records with Chroma

This example uses Sentence Transformers to create vectors explicitly. Install the dependencies with `python -m pip install chromadb sentence-transformers`.

```python
import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.Client()
collection = client.get_or_create_collection("bank_policies")

documents = [
    "Employees receive 20 days of paid time off each year.",
    "The retirement plan matches 5% of eligible contributions.",
]
vectors = model.encode(documents, normalize_embeddings=True).tolist()

collection.add(
    ids=["pto", "retirement"],
    documents=documents,
    embeddings=vectors,
    metadatas=[{"department": "people"}, {"department": "benefits"}],
)

query = "How much vacation time do employees receive?"
query_vector = model.encode(
    [query],
    normalize_embeddings=True,
).tolist()
results = collection.query(
    query_embeddings=query_vector,
    n_results=1,
)
print(results["documents"])
```

Chroma's in-memory client is convenient for a short example; use a persistent client or hosted database when records need to survive a process restart. For a local example using Chroma's document embedding interface and metadata filtering, see [vector_databases.py](vector_databases.py).
