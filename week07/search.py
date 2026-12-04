# week07/search.py
from pymilvus import MilvusClient
from week07.embed import embed_ollama

db = MilvusClient("week07/milvus.db")
db.load_collection("kb")   # newer Milvus Lite opens collections "released"; load into memory before searching


def search(question: str, k: int = 4, where: str = "") -> list[dict]:
    hits = db.search("kb", data=[embed_ollama([question])[0].tolist()], limit=k,
                     filter=where, output_fields=["text", "source", "type"])[0]
    return [{"score": h["distance"], **h["entity"]} for h in hits]

if __name__ == "__main__":
    for h in search("refund rules"):
        print(round(h["score"], 3), h["source"])
    print("--- pdf only")
    for h in search("refund rules", where='type == "pdf"'):
        print(round(h["score"], 3), h["source"])

# run: uv run python -m week07.search
