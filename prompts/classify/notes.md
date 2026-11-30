# Notes: classify

- Technique: role, delimiters, fixed labels, few-shot examples and an exact output format.
- What changed: naive gave a sentence with no category or urgency field. Improved gave JSON with billing, technical and high urgency.
- Still wrong: nothing in this run. llama3.2:3b missed "technical" with the same prompt.
- Results: qwen2.5:7b, one run.
