# week02/summarizer.py
import sys
import time
import httpx
from bs4 import BeautifulSoup
from llm import client, PROVIDERS


def fetch_text(url: str) -> str:
    r = httpx.get(url, timeout=15, follow_redirects=True,
                  headers={"User-Agent": "Mozilla/5.0 (learning project)"})
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    for tag in soup(["script", "style", "nav", "header", "footer", "aside", "form"]):
        tag.decompose()
    text = " ".join(soup.get_text(" ").split())
    return text[:8000]


SYSTEM = ("You summarise web pages. Give a 1-sentence overview, then 3-5 bullet points "
          "of the key facts. Ignore cookie banners and menus.")


def summarise(provider: str, text: str) -> dict:
    start = time.perf_counter()
    r = client(provider).chat.completions.create(
        model=PROVIDERS[provider]["default"],
        messages=[{"role": "system", "content": SYSTEM},
                  {"role": "user", "content": f"<page>{text}</page>"}],
        temperature=0.2,
    )
    return {"provider": provider, "summary": r.choices[0].message.content,
            "tokens_in": r.usage.prompt_tokens, "tokens_out": r.usage.completion_tokens,
            "seconds": round(time.perf_counter() - start, 1)}


def report(url: str, results: list[dict]) -> str:
    lines = [f"# Summary of {url}", "",
             "| provider | seconds | tokens in | tokens out |", "|---|---|---|---|"]
    lines += [f"| {r['provider']} | {r['seconds']} | {r['tokens_in']} | {r['tokens_out']} |"
              for r in results]
    for r in results:
        lines += ["", f"## {r['provider']}", r["summary"]]
    return "\n".join(lines)


if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "https://en.wikipedia.org/wiki/Large_language_model"
    try:
        text = fetch_text(url)
    except httpx.HTTPError as e:
        sys.exit(f"Could not load {url}: {e}")
    if len(text) < 200:
        sys.exit("The page has almost no readable text (it may need JavaScript).")
    results = []
    for provider in ["ollama", "gemini"]:
        try:
            results.append(summarise(provider, text))
        except Exception as e:
            print(f"{provider} failed: {e}")
    md = report(url, results)
    print(md)
    open("week02/summary.md", "w").write(md)

# run:
# uv run python -m week02.summarizer https://en.wikipedia.org/wiki/Kozhikode
# uv run python -m week02.summarizer https://this-site-does-not-exist-123.com
