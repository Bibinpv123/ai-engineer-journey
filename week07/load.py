# week07/load.py
from pathlib import Path
import pandas as pd
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader

Path("week07/docs").mkdir(exist_ok=True)
pd.DataFrame({"plan": ["Starter", "Pro", "Enterprise"],
              "price_inr": [999, 2999, 9999], "agents": [3, 10, "unlimited"]}
            ).to_excel("week07/docs/prices.xlsx", index=False)


def load_all() -> list[Document]:
    docs = [Document(page_content=p.read_text().replace(" ", " ").replace(" ", " "),  # special spaces → normal
                     metadata={"source": p.name, "type": "md"})
            for p in sorted(Path("week07/kb").glob("*.md"))]
    for page in PyPDFLoader("week07/docs/policy.pdf").load():
        page.metadata.update({"source": "policy.pdf", "type": "pdf"}); docs.append(page)
    for _, row in pd.read_excel("week07/docs/prices.xlsx").iterrows():
        docs.append(Document(page_content=", ".join(f"{k}: {v}" for k, v in row.items()),
                             metadata={"source": "prices.xlsx", "type": "excel"}))
    return docs

if __name__ == "__main__":
    docs = load_all(); print(len(docs), docs[0].metadata, docs[-1].page_content)

# run: uv run python -m week07.load
