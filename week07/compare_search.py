# week07/compare_search.py — keyword search (day 42) vs vector search (day 45) on the 10 questions
# Search only: no Groq call, no API tokens. Run index_milvus first.
from pathlib import Path
from week07.naive import DOCS
from week07.search import search

PRICING = {"01-pricing-plans.md", "prices.xlsx"}
REFUND = {"02-refund-and-cancellation-policy.md", "policy.pdf"}
SUPPORT = {"05-support-hours-and-escalation-levels.md"}
API = {"06-API-rate-limits-per-plan.md"}
DISCOUNT = {"29-student-and-nonprofit-discounts.md"}

# (question, the groups of documents that must be found; each group needs at least one hit)
QUESTIONS = [
    ("How much does the Starter plan cost per month?", [PRICING]),
    ("What refund do I get if I cancel an annual Enterprise plan within 30 days?", [REFUND]),
    ("Can I get my money back if I stop using NimbusDesk?", [REFUND]),
    ("When is Premium (Tier-2/3) support available?", [SUPPORT]),
    ("How quickly must a P1 critical ticket be acknowledged?", [SUPPORT]),
    ("Who leads the Escalation Management Team?", [SUPPORT]),
    ("How many API requests per minute does the Professional plan allow?", [API]),
    ("What discount do students get, and for how long must they sign up?", [DISCOUNT]),
    ("How much does the Pro plan cost, and how many API calls per minute does it get?", [PRICING, API]),
    ("What is the Wi-Fi password at the Kochi office?", []),
]


def keyword_sources(q: str) -> list[str]:       # the same rule as naive.py: first 3 files with any word
    words = [w.lower() for w in q.split() if len(w) > 3]
    return [name for name, t in DOCS.items() if any(w in t.lower() for w in words)][:3]


def found(sources: list[str], need: list[set]) -> str:
    if not need:
        return "n/a"
    return "✅" if all(set(sources) & group for group in need) else "❌"


rows = ["| # | keyword (day 42) | vector, Milvus top 4 (day 45) | top score |",
        "|---|------------------|-------------------------------|-----------|"]
score = {"keyword": 0, "vector": 0}
for i, (q, need) in enumerate(QUESTIONS, 1):
    kw = keyword_sources(q)
    hits = search(q, k=4)
    vec = [h["source"] for h in hits]
    k_ok, v_ok = found(kw, need), found(vec, need)
    score["keyword"] += k_ok == "✅"; score["vector"] += v_ok == "✅"
    short = lambda names: ", ".join(dict.fromkeys(n.split("-")[0] if n[:2].isdigit() else n for n in names))
    rows.append(f"| {i} | {k_ok} {short(kw)} | {v_ok} {short(vec)} | {hits[0]['score']:.3f} |")
    print(f"{i:2}. keyword {k_ok}  vector {v_ok}   {q}")
    print(f"      keyword found: {kw}")
    print(f"      vector found:  {vec}  (top score {hits[0]['score']:.3f})")

total = f"Right documents found: keyword {score['keyword']}/9, vector {score['vector']}/9 (question 10 has no right document)"
print("\n" + total)
Path("week07/search_compare.md").write_text("# Keyword vs vector search\n\n" + "\n".join(rows) + f"\n\n{total}\n")
print("Saved week07/search_compare.md")

# run: uv run python -m week07.compare_search
