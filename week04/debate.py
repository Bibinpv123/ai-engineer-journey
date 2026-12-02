from llm import client

A = ("groq", "openai/gpt-oss-120b", "You argue that remote work is better. Be witty, max 60 words.")
B = ("gemini", "gemini-3.5-flash-lite", "You argue that office work is better. Be calm, max 60 words.")
MOD = ("ollama", "qwen2.5:7b", "You are a neutral moderator. In one sentence, summarise and ask a sharp follow-up question.")
transcript: list[tuple[str, str]] = [("B", "Offices build real teamwork.")]


def speak(me: str, cfg):
    provider, model, persona = cfg
    msgs = [{"role": "system", "content": persona}]
    for who, text in transcript:
        msgs.append({"role": "assistant" if who == me else "user", "content": text})
    return client(provider).chat.completions.create(model=model, messages=msgs).choices[0].message.content


for turn in range(6):
    who, cfg = ("A", A) if turn % 2 == 0 else ("B", B)
    line = speak(who, cfg)
    transcript.append((who, line))
    print(f"{who}: {line}\n")
    if turn % 2 == 1:
        note = speak("M", MOD); transcript.append(("M", note)); print("MOD:", note)

import json
RUBRIC = """Score each debater A and B from 1-5 on: logic, evidence, tone.
Return JSON: {"A": {"logic":..,"evidence":..,"tone":..}, "B": {...}, "winner": "A" or "B", "reason": "..."}"""
text = "\n".join(f"{w}: {t}" for w, t in transcript)
r = client("gemini").chat.completions.create(
    model="gemini-3.5-flash-lite", response_format={"type": "json_object"},
    messages=[{"role": "system", "content": RUBRIC}, {"role": "user", "content": text}])
scores = json.loads(r.choices[0].message.content)
print(json.dumps(scores, indent=2))
json.dump({"transcript": transcript, "scores": scores}, open("week04/debate.json", "w"),
          indent=2)

# run: uv run python -m week04.debate
