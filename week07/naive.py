# week07/naive.py
from pathlib import Path
from llm import ask

DOCS = {p.name: p.read_text() for p in Path("week07/kb").glob("*.md")}


def naive_answer(question: str) -> str:
    words = [w.lower() for w in question.split() if len(w) > 3]
    hits = [t for t in DOCS.values() if any(w in t.lower() for w in words)][:3]
    context = "\n\n---\n\n".join(hits)
    return ask("groq", f"Answer using only this context:\n{context}\n\nQuestion: {question}")

if __name__ == "__main__":
    print(naive_answer("How much does the Pro plan cost?"))

# run: uv run python -m week07.naive
