# Embeddings
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

past_texts = [
     "Fiber cut near SITE1042, backhaul down, crew dispatched",
    "Power failure at SITE1300, generator did not start",
    "High packet loss in TX-N after router config change",
    "Cell site down due to storm damage to antenna."
]
past_embeddings = model.encode(past_texts)
print(past_embeddings)

# Introduce a new incident
new_text = "Router failure at SITE1200, causing network outage"
new_embedding = model.encode(new_text)
print(new_embedding)

# Compute similarity with past incidents
similarities = util.cos_sim(new_embedding, past_embeddings)
print(similarities)

# Show past tickets from most to least similarities
for text, score in sorted(zip(past_texts, similarities[0]), key=lambda x: x[1]):
    print(f"Text: {text}, Similarity: {score}")
