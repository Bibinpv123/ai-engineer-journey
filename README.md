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
