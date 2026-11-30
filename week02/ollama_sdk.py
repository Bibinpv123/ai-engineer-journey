# week02/ollama_sdk.py
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
for model in ["llama3.2:3b", "qwen2.5:7b", "granite3.3:8b"]:
    r = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": "Explain RAG in one sentence."}],
    )
    print(f"--- {model}\n{r.choices[0].message.content}\n{r.usage}")

# run: uv run python -m week02.ollama_sdk
