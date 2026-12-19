# Reranking
from sentence_transformers import SentenceTransformer, CrossEncoder, util  # type: ignore[import-not-found]

question = "What is the maximum debt-to-income ratio for self-employed borrowers?"
chunks = [
    "Self-employed borrowers must provide two years of tax returns and a P&L statement.",
    "The maximum debt-to-income ratio is 43%; self-employed borrowers follow the same limit.",
    "Self-employed applicants often have variable income month to month.",
    "Credit scores below 620 require manual underwriting review.",
    "Debt includes car loans, student loans, and minimum credit card payments.",
]

# Stage 1: bi-encoder (fast and rough)
bi = SentenceTransformer("all-MiniLM-L6-v2")
sims = util.cos_sim(bi.encode(question), bi.encode(chunks))[0]
stage1 = sorted(zip(chunks, sims.tolist()), key=lambda x: -x[1])
print("STAGE 1 - vector search:")
for c, s in stage1:
    print(f"  {s:.2f}  {c}")

# Stage 2: cross-encoder (slow and precise) on the candidates
ce = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
candidates = [c for c, _ in stage1]
scores = ce.predict([(question, c) for c in candidates])
stage2 = sorted(zip(candidates, scores), key=lambda x: -x[1])
print("\nSTAGE 2 - re-ranked:")
for c, s in stage2:
    print(f"  {s:6.2f}  {c}")

top_k = [c for c, s in stage2[:2]]
print("\nSent to LLM:", top_k)