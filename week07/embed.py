# week07/embed.py  — the shared helper (imported all week)
import numpy as np
from llm import client


def embed_ollama(texts: list[str]) -> np.ndarray:
    r = client("ollama").embeddings.create(model="nomic-embed-text", input=texts)
    return np.array([d.embedding for d in r.data])
