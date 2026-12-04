# week07/index_milvus.py
import json
from pymilvus import MilvusClient
from week07.embed import embed_ollama

chunks = json.load(open("week07/chunks.json"))
db = MilvusClient("week07/milvus.db")
if db.has_collection("kb"):
    db.drop_collection("kb")
db.create_collection("kb", dimension=768, metric_type="COSINE")
for start in range(0, len(chunks), 64):
    batch = chunks[start:start+64]
    vecs = embed_ollama([c["text"] for c in batch])
    db.insert("kb", [{"id": start + i, "vector": v.tolist(), "text": c["text"],
                      "source": c["source"], "type": c["type"]}
                     for i, (c, v) in enumerate(zip(batch, vecs))])
print(db.get_collection_stats("kb"))

# run: uv run python -m week07.index_milvus
