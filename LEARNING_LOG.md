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

## Week 4 — Chat memory

| version                  | runs | facts recalled | input tokens (30 turns) |
|--------------------------|------|----------------|-------------------------|
| send the whole history   | 2    | 6 / 6          | ~25,200                 |
| summarise at 600 tokens  | 3    | 0 / 9          | ~13,300                 |

- Measured: llama3.2:3b, 3 facts (name, city, food), then 26 other questions, then asked for the facts.
- Learned: the model remembers nothing, so the code sends the whole history every turn and each turn costs more. Summarising cut the tokens by about 46%, but the facts were lost in the second summary. Check the cost and the quality before calling a change better.
- Question: (one open question)

## Week 4 — Streaming and time to first token

| provider | model                 | TTFT (s) | total (s) | chunks |
|----------|-----------------------|----------|-----------|--------|
| ollama   | llama3.2:3b           | 0.14     | 17.35     | 410    |
| gemini   | gemini-3.5-flash-lite | 0.65     | 2.23      | 22     |
| groq     | openai/gpt-oss-120b   | 0.34     | 1.12      | 402    |

- Measured: one prompt, one run each.
- Learned: streaming doesn't make the model faster, but the first text appears in under a second instead of after about 15 seconds. The model that starts first may not finish first. TTFT matters most for a chat, total time for a background job. A chunk isn't always one token, so chunk counts can't be compared between providers.
- Broke/fixed: `gemini-2.5-flash` gave a 404; changed it to `gemini-3.5-flash-lite`.
- Question: (one open question)

## Week 4 — Structured extraction

| qwen2.5:7b, 10 emails       | valid JSON | intent from the list |
|-----------------------------|------------|----------------------|
| `intent: str`               | 10 / 10    | 0 / 10               |
| `intent: Literal[...]`      | 10 / 10    | 10 / 10              |

- Measured: temperature 0, one run each.
- Learned: a JSON schema fixes the shape of the answer; without it, qwen invented its own fields. A type is a rule and a description is only a request, so the five intents belong in `Literal`. Validate and retry fixes broken JSON, but valid is not correct: qwen still missed people and picked a wrong intent for some emails.
- Question: (one open question)

## Week 4 — Debate: model styles

| speaker   | model                 | length (words) | humour | structure                 | stayed in persona |
|-----------|-----------------------|----------------|--------|---------------------------|-------------------|
| A remote  | groq gpt-oss-120b     | 47, 411, 586   | yes, turn 1 only ("pajamas optional") | turn 1 prose, then Markdown tables and checklists | no: from turn 2 it wrote hybrid-work playbooks for the moderator |
| B office  | gemini-3.5-flash-lite | 36, 49, 42     | none, calm | short, plain sentences | yes, all 3 turns, but repeated "trust" and "shared space" |
| moderator | qwen2.5:7b (local)    | 34, 43, 39     | none   | two sentences, not one    | not neutral: praised one side each time and steered towards hybrid |

| judge (same saved debate)        | winner  | totals A / B |
|----------------------------------|---------|--------------|
| gemini-3.5-flash-lite (same as B) | A       | 13 / 8       |
| qwen2.5:7b (neither side), 3 runs | A, A, A | 12-13 / 10   |
| gpt-oss-120b (same as A)          | (to run) |             |

- Measured: one debate, 6 turns plus 3 moderator notes; max 60 words was in both personas.
- Learned: the moderator's open "how can companies..." questions pulled A out of its persona into helpful-assistant mode, and it broke the 60-word rule by about 10 times. Both judges still chose A, because the rubric (logic, evidence, tone) rewards detail and never asks whether a debater followed its rules or kept its side. A judge only measures what the rubric names.
- Question: (one open question)

## Week 5 — Tool calling round trip

"Compare ticket prices to Tokyo and Dubai." with `get_ticket_price` as a tool:

| # | role      | content                                                  | sent by    |
|---|-----------|----------------------------------------------------------|------------|
| 1 | user      | Compare ticket prices to Tokyo and Dubai.                | me         |
| 2 | assistant | no text; `tool_calls`: get_ticket_price(Tokyo), get_ticket_price(Dubai) | model, round 1 |
| 3 | tool      | Rs 61000 (`tool_call_id` = the Tokyo call's id)          | my code    |
| 4 | tool      | Rs 18000 (`tool_call_id` = the Dubai call's id)          | my code    |
| 5 | assistant | "Tokyo is Rs 61000, and Dubai is Rs 18000."              | model, round 2 |

- Measured: qwen2.5:7b, 2 model calls. Round 1 sent message 1; round 2 sent messages 1-4.
- Learned: the sequence is user → assistant (tool_calls) → tool → tool → assistant. The model never runs the function: it asks, my code runs it and adds one `tool` message per call, matched by `tool_call_id`. The final answer is the only message with text from the model, and it uses only the prices my code sent.
- Question: (one open question)
