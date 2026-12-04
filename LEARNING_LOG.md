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

## Week 6 — Chat templates

Same conversation (system "You are helpful." + user "What is RAG?") through 4 chat templates:

| model       | tokens | start of turn                         | end of turn       | assistant turn starts with                 |
|-------------|--------|---------------------------------------|-------------------|--------------------------------------------|
| Llama 3.2   | 45     | `<|start_header_id|>system<|end_header_id|>` | `<|eot_id|>`  | `<|start_header_id|>assistant<|end_header_id|>` |
| Qwen 2.5    | 22     | `<|im_start|>system`                  | `<|im_end|>`      | `<|im_start|>assistant`                    |
| Granite 3.3 | 22     | `<|start_of_role|>system<|end_of_role|>` | `<|end_of_text|>` | `<|start_of_role|>assistant<|end_of_role|>` |
| Gemma 2     | 14     | `<start_of_turn>user`                 | `<end_of_turn>`   | `<start_of_turn>model`                     |

Qwen, labelled: `<|im_start|>system` (start of system) · `You are helpful.<|im_end|>` (end of turn) · `<|im_start|>user` … `<|im_end|>` · `<|im_start|>assistant` (start of assistant, added by `add_generation_prompt=True`).

- Measured: token counts include a doubled start token for Llama and Gemma (`t(s)` adds `<|begin_of_text|>` / `<bos>` again), so the real counts are 44 and 13.
- Learned: a model reads one string, not a list of messages; the template decides the markers, and a wrong template confuses the model. Gemma 2 has no system role: the course code fell back to `msgs[1:]`, which dropped "You are helpful." with no error. To keep it, fold it into the user turn myself. Llama's template adds "Cutting Knowledge Date" and "Today Date" lines, so it costs about twice the tokens.
- Question: (one open question)

## Week 6 — Takeaways

1. Open models are free to download, but not free of rules. Gated repos (Llama, Gemma) lock every file, even the tokenizer, until access is approved, and the licence on the model card says what I may do with the model.
2. GPU memory ≈ parameters × bits ÷ 8 × 1.2. A 7B model in 16-bit doesn't fit a 15 GB T4, but in 4-bit (about 5.5 GB) it does. Ollama's 4.8 GB `qwen2.5:7b` was already 4-bit. Quantization buys fit, not speed.
3. Small task models are fast and free: zero-shot routing took 0.08 s. The first run includes warm-up (translation 4.39 s, then 0.41 s), so time the second run. transformers 5 removed three pipelines, so pin `transformers<5` for old code.
4. A model reads one string, not a list of messages. The chat template adds the markers it learned in training, a wrong template confuses it, and the whole history plus markers is sent again every turn.
5. Choose a model by needs, not by leaderboard. A must-have (data stays in India) is a filter, not a weight: in my bank matrix Gemini still won (3.8) despite failing it. Hosted models can be retired: Groq dropped Llama-3.3-70B (404), while a self-hosted model stays.

## Week 7 — The RAG pipeline

```
documents → chunk → embed → store (vector DB)
                                   ↑
question → embed ──── similarity search → top-k chunks → prompt + LLM → answer + sources
```

1. Chunk: cut each document into small pieces (a few hundred tokens), so one piece holds one idea.
2. Embed: turn each chunk into a vector (a list of numbers) that captures its meaning.
3. Store: keep the vectors and their text in a vector database, done once ahead of time.
4. Embed the question: turn the question into a vector with the same embedding model.
5. Similarity search: find the top-k chunks whose vectors are closest in meaning to the question.
6. Prompt + LLM: send only those chunks with the question; the model answers from them and names its sources.

## Week 7 — Chunking

45 documents (40 Markdown files, 2 PDF pages, 3 Excel rows) split 3 ways:

| strategy | chunks | what the first 10 looked like |
|----------|--------|-------------------------------|
| fixed, 500 characters | 321 | Cuts mid-word: chunks start with "tation timeline", "tional 12-month", "uces ticket handling" |
| recursive, 800 characters | 249 | Starts at line breaks, but one chunk was only the Enterprise row of the price table, with no column names |
| by heading (`#`, `##`) | 269 | One whole section per chunk; the heading moves into metadata (`h1`, `h2`) |
| **heading + recursive (my default)** | **315** | Whole sections, and long sections split again at 800 characters |

- Default: split by heading first, then recursively for long sections. Each chunk keeps one topic, carries its document and section names in the metadata for showing sources, and stays under 800 characters.
- Broke: the heading splitter deleted the narrow no-break spaces (U+202F) that Groq put between words, so "Anil Kumar" became "AnilKumar" and "7 days" became "7days" in 12 chunks. Fixed: `load_all()` now swaps those spaces for normal ones, so 0 chunks are glued (315 chunks in total).
- Learned: the size and the place of each cut decide what the search can find. A chunk cut mid-word or cut away from its table header loses its meaning, even if the text is all there.
- Question: (one open question)

## Week 7 — Vector search: FAISS and Milvus

Same 10 questions, did the search find the right document? (`week07/search_compare.md`)

| search | right document found | notes |
|--------|----------------------|-------|
| keyword, first 3 files (day 42) | 1 / 9 | #1 only by luck: the pricing file is first in the folder |
| vector, Milvus top 4 (day 45) | **9 / 9** | #3 "money back" found the refund policy; #9 found both pricing and API documents |

- Measured: 315 chunks, `nomic-embed-text`, cosine. Top scores 0.638–0.743. For #10 (the Wi-Fi password, not in the documents) the top score was 0.656, higher than #5's 0.638, so a score cut-off can't tell "not in the documents".
- Noticed: the right document wasn't always first. For #5 it came 3rd, after the Jira and refund documents. The refund policy and `policy.pdf` hold the same text, so for #2 and #3 they filled all 4 places with duplicates.
- FAISS: a fast index in one file, holding vectors only (the text goes in `chunks.json`). Choose it for a prototype, one program, data that rarely changes, no filters.
- Milvus: a database that stores the text, source and type next to each vector, and can filter (`type == "pdf"`). Choose it for production: many users, frequent updates, filters such as one customer's documents only.
- Broke/fixed: `pymilvus` 3.0 no longer includes Milvus Lite, so I installed `pymilvus[milvus_lite]`. A new program found the collection "released", so `search.py` calls `load_collection("kb")` before searching.
- Learned: search by meaning found the right document 9 times out of 9 where keywords found 1. Search always returns something, though, even when nothing fits, so "found" doesn't mean "relevant".
- Question: (one open question)
