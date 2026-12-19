# Vector Databases
import os

import chromadb

OUTPUT_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "outputs",
)
os.makedirs(OUTPUT_DIR, exist_ok=True)

client = chromadb.PersistentClient(path=os.path.join(OUTPUT_DIR, "vector_database"))
tickets = client.get_or_create_collection("tickets")

tickets.add(
    ids=["T1", "T2", "T3", "T4"],
    documents=[
        "Fiber cut near SITE1042, backhaul down, crew dispatched",
        "Power failure at SITE1300, generator did not start",
        "High packet loss in TX-N after router config change",
        "Cell site down due to storm damage to antenna",
    ],
    metadatas=[
        {"region": "TX-N"}, {"region": "CA-W"},
        {"region": "TX-N"}, {"region": "FL-S"},
    ],
)

results = tickets.query(
    query_texts=["Router failure at SITE1200, causing network outage"],
    n_results=3
)
print(results)

# Search meaning ann filter my field

results = tickets.query(
    query_texts=["Router failure at SITE1200, causing network outage"],
    n_results=3,
    where={"region": "TX-N"}
)
print(results)