import time
import httpx
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from week02.summarizer import fetch_text

HEADERS = {"User-Agent": "Mozilla/5.0 (learning project)"}


def log_step(name: str, start: float, usage=None) -> None:
    line = f"   [{name}] {time.perf_counter() - start:.2f}s"
    if usage:
        line += f"  tokens in={usage.prompt_tokens} out={usage.completion_tokens}"
    print(line)


def get_links(url: str) -> list[str]:
    html = httpx.get(url, timeout=15, follow_redirects=True, headers=HEADERS).text
    soup = BeautifulSoup(html, "html.parser")
    links = {urljoin(url, a["href"]) for a in soup.find_all("a", href=True)}
    return sorted(l for l in links if l.startswith("http"))[:80]


import json
from pydantic import BaseModel, ValidationError
from llm import client


class LinkChoice(BaseModel):
    links: list[str]


def choose_links(url: str, links: list[str]) -> list[str]:
    start = time.perf_counter()
    r = client("ollama").chat.completions.create(
        model="qwen2.5:7b", temperature=0,
        response_format={"type": "json_schema", "json_schema": {
            "name": "LinkChoice", "schema": LinkChoice.model_json_schema()}},
        messages=[{"role": "user", "content":
                   f"From these links on {url}, choose up to 5 that describe the company "
                   f"(about, products, customers, careers). No privacy, login or social links.\n"
                   + "\n".join(links)}])
    log_step("2. choose_links (qwen2.5:7b)", start, r.usage)
    try:
        return LinkChoice.model_validate_json(r.choices[0].message.content).links
    except ValidationError:
        print("   [choose_links] model returned junk, using the first 3 links")
        return links[:3]


def write_brochure(url: str, language: str = "English") -> str:
    total = start = time.perf_counter()
    links = get_links(url)
    log_step(f"1. get_links: {len(links)} links", start)
    chosen = choose_links(url, links)
    start = time.perf_counter()
    pages = [f"## {url}\n{fetch_text(url)[:3000]}"]
    for link in chosen:
        try:
            pages.append(f"## {link}\n{fetch_text(link)[:3000]}")
        except Exception:
            pass
    log_step(f"3. fetch_text: {len(pages)} pages", start)
    start = time.perf_counter()
    r = client("groq").chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "system", "content":
                   f"Write a short, upbeat company brochure in Markdown, in {language}, "
                   "for customers, investors and job seekers."},
                  {"role": "user", "content": "\n\n".join(pages)[:20000]}])
    log_step("4. write (groq openai/gpt-oss-120b)", start, r.usage)
    log_step("total", total)
    return r.choices[0].message.content


# in brochure.py — a streaming version of the final step
def stream_brochure(url: str, model_choice: str, language: str = "English"):
    start = time.perf_counter()
    provider, model = model_choice.split(":", 1)
    limit = 4000 if provider == "ollama" else 20000
    chosen = choose_links(url, get_links(url))
    pages = [fetch_text(url)[:3000]]
    for l in chosen:
        try:
            pages.append(fetch_text(l)[:3000])
        except Exception:
            pass
    resp = client(provider).chat.completions.create(
        model=model, stream=True,
        messages=[{"role": "system", "content": f"Write a short company brochure in Markdown, in {language}."},
                  {"role": "user", "content": "\n\n".join(pages)[:limit]}])
    text = ""
    for chunk in resp:
        if chunk.choices and chunk.choices[0].delta.content:
            text += chunk.choices[0].delta.content
            yield text, ""
    yield text, f"Done in {time.perf_counter() - start:.1f}s"

if __name__ == "__main__":
    print(write_brochure("https://huggingface.co"))

# run: uv run python -m week04.brochure
