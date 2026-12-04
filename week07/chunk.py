# week07/chunk.py
from langchain_text_splitters import (CharacterTextSplitter, MarkdownHeaderTextSplitter,
                                      RecursiveCharacterTextSplitter)
from week07.load import load_all


def make_chunks():
    docs = load_all()
    md = MarkdownHeaderTextSplitter([("#", "h1"), ("##", "h2")])
    rec = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
    out = []
    for d in docs:
        parts = md.split_text(d.page_content) if d.metadata["type"] == "md" else [d]
        for p in parts:
            p.metadata = {**d.metadata, **p.metadata}
        out += rec.split_documents(parts)
    return out


if __name__ == "__main__":       # experiments only run when you run this file
  docs = load_all()
  fixed = CharacterTextSplitter(separator="", chunk_size=500, chunk_overlap=50).split_documents(docs)
  recursive = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100).split_documents(docs)
  md = MarkdownHeaderTextSplitter([("#", "h1"), ("##", "h2")])
  by_heading = []
  for d in docs:
      parts = md.split_text(d.page_content) if d.metadata["type"] == "md" else [d]
      for p in parts:
          p.metadata = {**d.metadata, **p.metadata}; by_heading.append(p)
  print(len(fixed), len(recursive), len(by_heading))

  for c in fixed[:10]: print(c.page_content, '\n-----')
  for c in recursive[:10]: print(c.page_content, '\n-----')
  for c in by_heading[:10]: print(c.page_content, '\n-----')

# run: uv run python -m week07.chunk
