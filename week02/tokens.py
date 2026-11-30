import tiktoken
from transformers import AutoTokenizer

openai_enc = tiktoken.get_encoding("o200k_base")
qwen_tok = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-0.5B-Instruct")

text = "Large language models predict the next token. Tokenization decides what a token is."
print("words:", len(text.split()))
print("tiktoken:", len(openai_enc.encode(text)))
print("qwen:", len(qwen_tok.encode(text)))
print([openai_enc.decode([t]) for t in openai_enc.encode(text)])

samples = {
    "english": "I am learning to become an AI engineer.",
    "malayalam": "ഞാൻ ഒരു എഐ എഞ്ചിനീയർ ആകാൻ പഠിക്കുകയാണ്.",
    "python": "def add(a, b):\n    return a + b",
}
print(f"{'text':<10}{'chars':>6}{'tiktoken':>10}{'qwen':>6}")
for name, s in samples.items():
    print(f"{name:<10}{len(s):>6}{len(openai_enc.encode(s)):>10}{len(qwen_tok.encode(s)):>6}")

def estimate_cost(text: str, price_in: float, price_out: float,
                  expected_output_tokens: int = 500) -> float:
    """Prices are in dollars per 1 million tokens."""
    tokens_in = len(openai_enc.encode(text))
    return tokens_in / 1e6 * price_in + expected_output_tokens / 1e6 * price_out

doc = text * 200   # a long document
print(f"USD {estimate_cost(doc, price_in=0.50, price_out=1.50):.5f} per request")
print(f"USD {estimate_cost(doc, 0.50, 1.50) * 10_000:.2f} for 10,000 requests")

# run: uv run python -m week02.tokens
