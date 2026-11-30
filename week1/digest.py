# week1/digest.py
import asyncio
import io
from datetime import date
from pathlib import Path

import httpx
import feedparser
from pydantic import BaseModel, HttpUrl, ValidationError

FEEDS = {
    "Hacker News": "https://hnrss.org/frontpage",
    "BBC Technology": "https://feeds.bbci.co.uk/news/technology/rss.xml",
    "The Verge": "https://www.theverge.com/rss/index.xml",
}


class Article(BaseModel):
    source: str
    title: str
    link: HttpUrl


async def fetch(client: httpx.AsyncClient, name: str, url: str):
    resp = await client.get(url, follow_redirects=True)
    resp.raise_for_status()
    return name, feedparser.parse(io.BytesIO(resp.content))


async def fetch_all():
    async with httpx.AsyncClient(timeout=15) as client:
        return await asyncio.gather(*(fetch(client, n, u) for n, u in FEEDS.items()),
                                    return_exceptions=True)


def to_articles(name: str, feed, limit: int = 5) -> list[Article]:
    out = []
    for entry in feed.entries[:limit]:
        try:
            out.append(Article(source=name, title=entry.get("title", ""), link=entry.get("link", "")))
        except ValidationError:
            print(f"skipped a bad entry from {name}")
    return out


def write_digest(groups: dict[str, list[Article]]) -> None:
    lines = [f"# News digest — {date.today()}", ""]
    for source, items in groups.items():
        lines.append(f"## {source}")
        lines += [f"- [{a.title}]({a.link})" for a in items]
        lines.append("")
    Path("digest.md").write_text("\n".join(lines))


if __name__ == "__main__":
    groups = {}
    for result in asyncio.run(fetch_all()):
        if isinstance(result, Exception):
            print(f"feed failed: {result}")
            continue
        name, feed = result
        groups[name] = to_articles(name, feed)
    write_digest(groups)
    print(f"wrote digest.md with {sum(len(v) for v in groups.values())} articles")

# run: uv run python week1/digest.py
