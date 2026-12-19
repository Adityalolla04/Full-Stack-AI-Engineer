# 14. Chunking Strategies

Chunking divides a long source into smaller passages that can be embedded, indexed, and retrieved. It matters because embedding models and language models have input limits, and because a search system usually needs to return the relevant part of a document rather than the whole file.

## Choosing chunk boundaries

The simplest approach is fixed-size chunking: split text after a chosen number of characters or tokens. It is easy to implement and gives predictable chunk sizes, but a split may land in the middle of a sentence or idea.

Structure-aware chunking uses boundaries already present in the source, such as headings, paragraphs, or sentences. Semantic chunking goes further by grouping text according to topic similarity. These approaches can preserve meaning more effectively, though they require more processing and may produce passages of uneven length.

Chunk overlap carries a short span of text from one chunk into the next. It helps when a relevant fact or sentence crosses a boundary, but too much overlap creates near-duplicate results and makes the index larger.

## Example: a loan policy

Suppose a 100-page loan regulation is too large to embed in one request. Splitting it into roughly 500-character passages with 50 characters of overlap gives the retriever smaller units to search while retaining a little context at each boundary. The right size depends on the embedding model, the source structure, and how much context an answer needs.

## Recursive character splitting

This example tries larger structural boundaries first, then falls back to smaller ones:

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

pdf_text = "Massive bank regulation document... [100 pages]"

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50,
    separators=["\n\n", "\n", ".", " "],
)
chunks = splitter.split_text(pdf_text)
print(f"Document split into {len(chunks)} chunks.")
```

In this configuration, `chunk_size` and `chunk_overlap` are character counts. The splitter prefers paragraph boundaries, then line breaks, periods, and spaces; a fixed character limit still cannot guarantee that every passage ends at a complete thought.

## Key idea

Good chunks are large enough to retain the context needed to interpret a fact, but small enough for retrieval to return focused passages. Compare chunk sizes and boundary strategies against representative queries rather than choosing a size by convention.
