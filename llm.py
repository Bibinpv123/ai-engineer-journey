# llm.py
import os
import time
from dotenv import load_dotenv
from openai import OpenAI, RateLimitError, APIConnectionError

load_dotenv()

PROVIDERS = {
    "ollama": {"base_url": "http://localhost:11434/v1", "key": "ollama",
               "default": "llama3.2:3b"},
    "gemini": {"base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
               "key": os.getenv("GEMINI_API_KEY"), "default": "gemini-3.5-flash-lite"},
    "groq":   {"base_url": "https://api.groq.com/openai/v1",
               "key": os.getenv("GROQ_API_KEY"), "default": "openai/gpt-oss-120b"},
}
_clients: dict[str, OpenAI] = {}


def client(provider: str) -> OpenAI:
    if provider not in _clients:
        cfg = PROVIDERS[provider]
        if not cfg["key"]:
            raise RuntimeError(f"Missing API key for {provider}. Add it to .env")
        _clients[provider] = OpenAI(base_url=cfg["base_url"], api_key=cfg["key"], max_retries=0)
    return _clients[provider]


def ask(provider: str, prompt: str, model: str | None = None,
        system: str | None = None, retries: int = 4, **kwargs) -> str:
    messages = [{"role": "system", "content": system}] if system else []
    messages.append({"role": "user", "content": prompt})
    for attempt in range(retries + 1):
        try:
            r = client(provider).chat.completions.create(
                model=model or PROVIDERS[provider]["default"], messages=messages, **kwargs)
            return r.choices[0].message.content
        except (RateLimitError, APIConnectionError) as e:
            if attempt == retries:
                raise
            wait = 2 ** attempt
            print(f"{provider}: {type(e).__name__}, retrying in {wait}s")
            time.sleep(wait)


if __name__ == "__main__":
    for p in PROVIDERS:
        print(p, "→", ask(p, "Say hello in Malayalam, in one short line."))
    # list available models:  print([m.id for m in client("groq").models.list()])

# run: uv run python llm.py
