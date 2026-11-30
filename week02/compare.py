import time
from llm import ask, PROVIDERS

PROMPTS = [
    "Explain recursion to a 10-year-old in 2 sentences.",
    "Write a Python function that checks if a string is a palindrome.",
    "What is 17% of 2,340? Show the steps.",
    "Summarise the benefits of Docker in 3 bullet points.",
    "Translate 'Where is the railway station?' into Hindi and Malayalam.",
]
rows = ["| prompt | provider | seconds | first 60 chars |", "|---|---|---|---|"]
for i, prompt in enumerate(PROMPTS, 1):
    for p in PROVIDERS:
        start = time.perf_counter()
        answer = ask(p, prompt)
        secs = time.perf_counter() - start
        rows.append(f"| {i} | {p} | {secs:.1f} | {answer[:60].replace(chr(10), ' ')} |")
print("\n".join(rows))

# run: uv run python -m week02.compare
