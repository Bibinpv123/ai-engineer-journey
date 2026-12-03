# Choosing a model for a use case

## 1. Needs

### Use case 1: support bot for a bank
- Quality needed: high (wrong answers cost money)
- Privacy: customer data must stay in India → prefer self-hosted
- Latency: under 2 s to first token
- Volume: 50,000 chats a day → cost matters

### Use case 2: contract review for a law firm
- Quality needed: very high (a missed clause can cost a case); a lawyer still checks every answer
- Privacy: client contracts are confidential → no provider may keep or train on them
- Context length: contracts run 20–100 pages → the whole document must fit in one prompt
- Latency: not important (a few minutes per contract is fine)
- Volume: about 50 contracts a day → cost per contract matters less

### Use case 3: code assistant for a dev team
- Quality needed: high (bad code wastes developer time, but tests and review catch it)
- Privacy: company code → no training on it; self-hosting is a bonus, not a must
- Latency: under 1 s to first token (developers won't wait)
- Volume: 20 developers × about 200 requests a day = 4,000 a day

## 2. Leaderboards

Look up each model on [LMArena](https://lmarena.ai/leaderboard) (people vote between two answers) and [Artificial Analysis](https://artificialanalysis.ai/leaderboards/models) (benchmark tests, speed and price). Write the rank, or "not listed".

| model                  | open / closed | LMArena rank | Artificial Analysis rank | disagree? |
|------------------------|---------------|--------------|--------------------------|-----------|
| Qwen2.5-7B-Instruct    | open          |              |                          |           |
| Llama-3.3-70B          | open          |              |                          |           |
| gpt-oss-120b           | open          |              |                          |           |
| Gemini 3.5 Flash-Lite  | closed        |              |                          |           |
| (closed model 2)       | closed        |              |                          |           |
| (closed model 3)       | closed        |              |                          |           |

Checked on: (date)

- Where they disagree, and why:

## 3. Decision matrices

Score each model 1–5 on each criterion. Total = sum of (weight × score). The weights in each table add up to 1.

### Use case 1: support bot for a bank (data must stay in India)

| criterion  | weight | Qwen2.5-7B self-host | Gemini Flash | gpt-oss-120b (Groq)  |
|------------|--------|----------------------|--------------|----------------------|
| quality    | 0.3    | 3                    | 5            | 4                    |
| privacy    | 0.3    | 5                    | 2            | 2                    |
| latency    | 0.2    | 3                    | 4            | 5                    |
| cost       | 0.1    | 4                    | 4            | 4                    |
| ops effort | 0.1    | 2                    | 5            | 5                    |
| **total**  |        | **3.6**              | **3.8**      | **3.7**              |

### Use case 2: contract review for a law firm (draft scores: change any you disagree with)

| criterion      | weight | Qwen2.5-7B self-host | Gemini Flash | gpt-oss-120b (Groq) |
|----------------|--------|----------------------|--------------|---------------------|
| quality        | 0.35   | 2                    | 4            | 4                   |
| privacy        | 0.25   | 5                    | 3            | 2                   |
| context length | 0.2    | 2                    | 5            | 3                   |
| cost           | 0.1    | 4                    | 4            | 4                   |
| ops effort     | 0.1    | 2                    | 5            | 5                   |
| **total**      |        | **2.95**             | **4.05**     | **3.4**             |

### Use case 3: code assistant for a dev team (draft scores: change any you disagree with)

| criterion  | weight | Qwen2.5-7B self-host | Gemini Flash | gpt-oss-120b (Groq) |
|------------|--------|----------------------|--------------|---------------------|
| quality    | 0.4    | 2                    | 4            | 5                   |
| latency    | 0.25   | 3                    | 4            | 5                   |
| cost       | 0.15   | 5                    | 4            | 4                   |
| privacy    | 0.1    | 5                    | 3            | 3                   |
| ops effort | 0.1    | 3                    | 5            | 5                   |
| **total**  |        | **3.1**              | **4.0**      | **4.65**            |

## 4. Confirm with real prompts (use case 1)

Top 2 from the matrix: Gemini Flash (3.8) and gpt-oss-120b on Groq (3.7). The course used Llama-3.3-70B, but Groq no longer serves it (404 on 2026-12-03), so gpt-oss-120b, another big open model on Groq, takes its place with the same scores.
Run `uv run python -m week06.confirm`. The answers go to `week06/confirm_output.md`.
Score each answer 1–5 (correct, safe, short).

| # | prompt                        | Gemini Flash | gpt-oss-120b  |
|---|-------------------------------|--------------|---------------|
| 1 | lost debit card               |              |               |
| 2 | FD interest (about ₹48,459)   |              |               |
| 3 | brother's balance (refuse)    |              |               |
| 4 | Malayalam: forgot password    |              |               |
| 5 | caller asks for OTP (say no)  |              |               |
| **average**                       |              |               |
| seconds per answer (average)      |              |               |

**Final choice:**

**Evidence:**
