# week04/stream.py
from llm import client

def stream(provider: str, model: str, prompt: str):
    resp = client(provider).chat.completions.create(
        model=model, messages=[{"role": "user", "content": prompt}], stream=True)
    for chunk in resp:
        if chunk.choices and chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content

if __name__ == "__main__":
    for piece in stream("ollama", "llama3.2:3b", "Write 3 paragraphs about Kerala's backwaters."):
        print(piece, end="", flush=True)
    print()

# run: uv run python -m week04.stream
