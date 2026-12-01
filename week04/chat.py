import tiktoken
from llm import client, PROVIDERS

PROVIDER = "ollama"
MODEL = PROVIDERS[PROVIDER]["default"]
history = [{"role": "system", "content": "You are a friendly assistant. Keep answers short."}]

enc = tiktoken.get_encoding("o200k_base")
BUDGET = 600


def count_tokens(msgs) -> int:
    return sum(len(enc.encode(m["content"])) for m in msgs)


def compact(history: list[dict]) -> list[dict]:
    if count_tokens(history) <= BUDGET:
        return history
    system, old, recent = history[0], history[1:-4], history[-4:]
    transcript = "\n".join(f"{m['role']}: {m['content']}" for m in old)
    summary = client(PROVIDER).chat.completions.create(model=MODEL, messages=[
        {"role": "user", "content": "Summarise the key facts from this chat in under 80 words:\n" + transcript}
    ]).choices[0].message.content
    print("   [compacted old messages]")
    return [system, {"role": "system", "content": "Earlier in this chat: " + summary}] + recent


while True:
    user = input("you> ").strip()
    if user == "quit":
        break
    history.append({"role": "user", "content": user})
    history = compact(history)
    r = client(PROVIDER).chat.completions.create(model=MODEL, messages=history)
    # after getting r:
    u = r.usage
    print(f"   [tokens in: {u.prompt_tokens}, out: {u.completion_tokens}]")
    answer = r.choices[0].message.content
    history.append({"role": "assistant", "content": answer})
    print("bot>", answer)

# run: uv run python -m week04.chat
