# 13. RAG Pipelines

Retrieval-augmented generation (RAG) gives a language model selected source material at question time. It is useful when an application needs to answer from documents that change more often than the model can be retrained.

## From documents to an answer

A typical RAG application has two paths:

1. **Prepare the collection.** Split documents into passages, attach source metadata, create embeddings, and store the passages in a searchable index. Chunk size and overlap affect what can be retrieved together.
2. **Handle a question.** Optionally rewrite or route the query, retrieve relevant passages, and put them into the model's prompt. The model answers using that context, ideally with source references and an instruction to say when the evidence is insufficient.

Small chunks can make matching more precise, while returning a parent section can restore surrounding context. Query rewriting and routing can help with vague requests or multiple collections, but add steps that should be evaluated. RAG does not guarantee factual answers: the system may retrieve the wrong passage, miss relevant evidence, or misread what it retrieved.

## Retrieval and prompt construction

The following excerpt shows the central retrieval-and-augmentation step. It assumes `col` is a Chroma collection that has already been populated:

```python
question = "A site lost power and the generator did not start. What should I do?"

hits = col.query(query_texts=[question], n_results=2)
context = "\n\n".join(hits["documents"][0])

prompt = f"""Answer using only the context below.
If it does not contain the answer, say "I don't know".

Context:
{context}

Question: {question}"""
```

In a complete application, send this prompt to a model, retain the retrieved source identifiers, and check that the answer is supported by those sources. The [local example](rag_pipelines.py) demonstrates indexing a short runbook and building this prompt.

From the repository root, install Chroma and run the example:

```bash
python -m pip install chromadb
python LLM/13-rag-pipelines/rag_pipelines.py
```

Without `ANTHROPIC_API_KEY`, the script prints the assembled prompt instead of calling a model. With the key set, it uses the provider and model identifier configured in the script; verify those settings before relying on that optional API path.
