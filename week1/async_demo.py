# week1/async_demo.py
import asyncio
import time
import httpx

URLS = [f"https://jsonplaceholder.typicode.com/posts/{i}" for i in range(1, 21)]


def fetch_all_sync() -> float:
    start = time.perf_counter()
    with httpx.Client(timeout=10) as client:
        for url in URLS:
            client.get(url)
    return time.perf_counter() - start


async def fetch_all_async() -> float:
    start = time.perf_counter()
    async with httpx.AsyncClient(timeout=10) as client:
        await asyncio.gather(*(client.get(u) for u in URLS))
    return time.perf_counter() - start


async def fetch_limited(limit: int = 5) -> float:
    sem = asyncio.Semaphore(limit)
    start = time.perf_counter()
    async with httpx.AsyncClient(timeout=10) as client:
        async def one(url: str):
            async with sem:
                return await client.get(url)
        await asyncio.gather(*(one(u) for u in URLS))
    return time.perf_counter() - start


if __name__ == "__main__":
    print(f"sync:  {fetch_all_sync():.2f}s")
    print(f"async: {asyncio.run(fetch_all_async()):.2f}s")
    print(f"async (max 5): {asyncio.run(fetch_limited()):.2f}s")

# run: uv run python week1/async_demo.py
