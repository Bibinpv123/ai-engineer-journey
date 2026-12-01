## Day 1 — Setup

- Learned: uv is like npm + nvm; .venv is like node_modules.
- Broke/fixed: (write what went wrong, if anything)
- Question: (one open question)

## Week 2 — Tokens

```
text       chars  tiktoken  qwen
english       39         9     9
malayalam     39        17    57
python        31        11    11
```

- Learned: the same sentence can cost very different numbers of tokens, depending on the language and the tokenizer.
- Broke/fixed: the last line of the pasted code was cut off; added `:>6}")`.
- Question: (one open question)

## Week 2 — Temperature

```
T=0.2: {'cat': 0.99, 'dog': 0.01, 'car': 0.0, 'sky': 0.0}
T=1.0: {'cat': 0.57, 'dog': 0.21, 'car': 0.13, 'sky': 0.09}
T=2.0: {'cat': 0.41, 'dog': 0.25, 'car': 0.19, 'sky': 0.16}
```

- Learned: Temperature divides the model's raw scores before softmax turns them into probabilities. A low temperature makes the top word win almost every time, and a high one gives the less likely words more of a chance.
- Question: (one open question)

## Day 11 — Local models

| model          | size in RAM | tokens/s | quality (1-5) |
|----------------|-------------|----------|---------------|
| llama3.2:3b    | 2.6 GB      | 23.7     | 2             |
| qwen2.5:7b     | 4.8 GB      | 11.4     | 4             |
| granite3.3:8b  | 5.7 GB      | 10.2     | 3             |

- Measured: M1, 16 GB, one model at a time, one run each. Size is from `ollama ps` (100% GPU, 4096 context).
- Learned: the bigger models used more memory and ran slower. Activity Monitor's Memory column can look far too low.
- Question: (one open question)

## Week 2 — Comparing providers

| provider | model                 | avg seconds | quality (1-5) |
|----------|-----------------------|-------------|---------------|
| ollama   | llama3.2:3b           | 5.8         | 3.2           |
| gemini   | gemini-3.5-flash-lite | 1.2         | 4.6           |
| groq     | openai/gpt-oss-120b   | 0.9         | 4.8           |

- Measured: 5 prompts, one run each.
- Learned: a fast, confident answer can still be wrong. The 3B local model was slowest and failed the maths and the Malayalam, and a 60-character preview hid both mistakes.
- Question: (one open question)

## Week 3 — Express vs FastAPI

| Express (Node)                     | FastAPI (Python)                             |
|------------------------------------|----------------------------------------------|
| `app.get("/t/:id", (req, res) => )` | `@app.get("/t/{id}")` `def f(id: int):`     |
| `req.params.id`                    | function parameter `id: int`                 |
| `req.query.status`                 | parameter `status: str \| None = None`       |
| `req.body` + manual validation/zod | parameter `body: TicketIn` (Pydantic)        |
| `res.status(201).json(obj)`        | `status_code=201`, `return obj`              |
| `res.status(404).json(...)`        | `raise HTTPException(404, "...")`            |
| middleware                         | `@app.middleware("http")` / `Depends()`      |
| nodemon                            | `fastapi dev`                                |
| swagger-jsdoc                      | built-in `/docs`                             |

- Learned: in Express I read and validate the request myself. In FastAPI I declare types on the function, and it converts, validates and documents the request from them.
- Question: (one open question)

## Week 3 — Support Tickets API

- Learned (auth): 401 means the API doesn't know who you are, and 403 means it knows you but your token lacks the scope. The reporting client can read tickets but not create them.
- Learned (webhooks): an HMAC signature proves who sent the body and that nobody changed it. Reply straight away, do the slow work in the background, and use the request ID to connect the two in the logs.
- Learned (Docker): a container runs the code from its last build, so saving a file changes nothing until I rebuild. With `-d` it keeps running after I close the terminal.
- Learned (Compose): inside a container, `localhost` is the container itself, so the API reaches Postgres at `db`. "Running" is not "ready", so the API waits for the database's health check.
- Learned (validation): a SQLModel class with `table=True` doesn't validate input and lets the caller choose the `id`. A separate Create model gives a 422 for bad input instead of a 500.
- Question: (one open question)
