# RAG Pipelines
import os
import chromadb

# ---------- PHASE 1: INDEXING ----------
runbook = """
Power failure procedure: check generator status first. If the generator failed,
dispatch a field tech and switch the site to battery. Batteries last about 4 hours.
Fiber cut procedure: confirm with an OTDR test, reroute traffic to the backup ring,
and open a ticket with the fiber vendor. Typical repair time is 6 to 8 hours.
Packet loss procedure: check recent router config changes and roll back the last
change if loss started right after it. Escalate to Tier 3 if loss stays above 5%.
"""

def chunks(text, chunk_size = 40, overlap = 8):
    words = text.split()
    steps = chunk_size - overlap
    return [" ".join(words[i:i+chunk_size]) for i in range(0, len(words), steps)]

chunks  = chunks(runbook)
OUTPUT_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "outputs",
)
os.makedirs(OUTPUT_DIR, exist_ok=True)
db = chromadb.PersistentClient(path=os.path.join(OUTPUT_DIR, "rag_vector_database"))
col = db.get_or_create_collection("runbook")
col.upsert(
    ids=[f"chunk_{i}" for i in range(len(chunks))],
    documents=chunks,
    metadatas=[{"source": "runbook"} for _ in range(len(chunks))]
)
# ---------- PHASE 2: QUERY ----------
question = "A site lost power and the generator didn't start. What should I do?"

# Retrieve
hits = col.query(query_texts=[question], n_results=2)
context = "\n\n".join(hits["documents"][0])

# Augment
prompt = f"""Answer using ONLY the context below. If the answer is not in it, say "I don't know".

Context:
{context}

Question: {question}"""

# Generate
if os.getenv("ANTHROPIC_API_KEY"):
    import anthropic
    client = anthropic.Anthropic()
    reply = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=300,
        messages=[{"role": "user", "content": prompt}],
    )
    print(reply.content[0].text)
else:
    print("No API key set, so here is the prompt that would go to the LLM:\n")
    print(prompt)
