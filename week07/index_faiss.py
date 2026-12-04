# week07/index_faiss.py
import json
import faiss
import numpy as np
from week07.chunk import make_chunks
from week07.embed import embed_ollama

chunks = make_chunks()
texts = [c.page_content for c in chunks]
vecs = np.vstack([embed_ollama(texts[i:i+64]) for i in range(0, len(texts), 64)]).astype("float32")
faiss.normalize_L2(vecs)
index = faiss.IndexFlatIP(vecs.shape[1]); index.add(vecs)
faiss.write_index(index, "week07/kb.faiss")
json.dump([{"text": c.page_content, **c.metadata} for c in chunks], open("week07/chunks.json", "w"))

q = embed_ollama(["How much is the Pro plan?"]).astype("float32"); faiss.normalize_L2(q)
scores, ids = index.search(q, 3)
for s, i in zip(scores[0], ids[0]):
    print(f"{s:.3f}", chunks[i].metadata["source"], chunks[i].page_content[:80])

# run: uv run python -m week07.index_faiss
