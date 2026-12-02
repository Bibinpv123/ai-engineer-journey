# AI Engineer Journey

## Week 1 — News Digest CLI
Fetches 3 RSS feeds concurrently, validates each article with Pydantic,
and writes a Markdown digest grouped by source.

### Run it
You need Git, [uv](https://docs.astral.sh/uv/getting-started/installation/)
and an internet connection. No API key is needed.

```bash
git clone https://github.com/Bibinpv123/ai-engineer-journey.git
cd ai-engineer-journey
uv sync
uv run python week1/digest.py
```

Expected output: `wrote digest.md with 15 articles` (the number can vary).
Open `digest.md` in the project folder to read the digest.

### Run the tests
```bash
uv run pytest tests/test_conversation.py
```
These tests cover the `chat` package, not the digest. The API tests are in Week 3.

### What I learned
- async + gather fetches feeds in parallel
- Pydantic rejects bad data before it reaches my code

## Week 3 — Support Tickets API
FastAPI + Postgres + OAuth2 client credentials, running in Docker.

### Run
    docker compose up -d --build --wait
    open http://localhost:8000/docs

### Endpoints
| method | path                         | scope          |
|--------|------------------------------|----------------|
| POST   | /token                       | (client creds) |
| GET    | /health                      | none           |
| GET    | /tickets, /tickets/{id}      | tickets:read   |
| POST   | /tickets                     | tickets:write  |
| PATCH  | /tickets/{id}                | tickets:write  |
| GET    | /customers, /customers/{id}/tickets, /products | tickets:read |
| POST   | /customers, /products        | tickets:write  |
| POST   | /webhooks/crm                | HMAC signature |

### Test
    docker build --target test -t tickets-test . && docker run --rm tickets-test

## Week 4 — Brochure Studio
Give it a company website, and it writes a short brochure in Markdown,
streamed into a web page. You choose the model and the language.

![Brochure Studio writing an English brochure](week04/screenshots/brochure-english.png)
![The same company's brochure in Malayalam](week04/screenshots/brochure-malayalam.png)

### How it works: a 3-step chain
1. **Collect links (code).** Download the homepage and list up to 80 of its links.
2. **Choose links (small local model).** `qwen2.5:7b` picks up to 5 pages that
   describe the company. Its answer must match a Pydantic schema; if it returns
   junk, the app falls back to the first 3 links.
3. **Write (model of your choice).** The text of the homepage and the chosen pages
   goes to Groq, Gemini or Ollama, which streams the brochure in the chosen language.

Each step uses the cheapest tool that can do it well: plain code for exact work,
a free local model for picking links, and a stronger model for writing.

### Run it
You need [uv](https://docs.astral.sh/uv/getting-started/installation/) and
[Ollama](https://ollama.com). The cloud models also need `GROQ_API_KEY` and
`GEMINI_API_KEY` in `.env`.

```bash
ollama pull qwen2.5:7b
uv run python -m week04.app
```
Open http://127.0.0.1:7860, enter a URL and click **Generate**.
The time taken appears under the brochure, for example `Done in 12.4s`.

| model in the menu              | runs on       |
|--------------------------------|---------------|
| `groq:openai/gpt-oss-120b`     | Groq (cloud)  |
| `gemini:gemini-3.5-flash-lite` | Gemini (cloud)|
| `ollama:qwen2.5:7b`            | your computer |

### What I learned
- A model's answer can have the right shape and still be wrong, so the code
  checks it and has a fallback.
- A local model reads only about 2,000 tokens here. Anything longer is cut from
  the start without an error, and the instruction can be lost with it.
- Streaming doesn't make a model faster, but the first words appear in under a second.
