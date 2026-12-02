# week04/judge_swap.py — judge the saved debate again with different models
import json
from llm import client

RUBRIC = """Score each debater A and B from 1-5 on: logic, evidence, tone.
Return JSON: {"A": {"logic":..,"evidence":..,"tone":..}, "B": {...}, "winner": "A" or "B", "reason": "..."}"""

JUDGES = [("gemini", "gemini-3.5-flash-lite"),   # same model as debater B
          ("groq", "openai/gpt-oss-120b"),       # same model as debater A
          ("ollama", "qwen2.5:7b")]              # neither side, free

data = json.load(open("week04/debate.json"))
text = "\n".join(f"{w}: {t}" for w, t in data["transcript"])

for provider, model in JUDGES:
    r = client(provider).chat.completions.create(
        model=model, response_format={"type": "json_object"},
        messages=[{"role": "system", "content": RUBRIC}, {"role": "user", "content": text}])
    s = json.loads(r.choices[0].message.content)
    totals = {side: sum(s[side].values()) for side in ("A", "B") if isinstance(s.get(side), dict)}
    print(f"{provider + ':' + model:<30} winner={s.get('winner')}  totals={totals}")
    print(f"   reason: {s.get('reason')}\n")

# run: uv run python -m week04.judge_swap
