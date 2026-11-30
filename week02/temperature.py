# week02/temperature.py
import numpy as np

words = ["cat", "dog", "car", "sky"]
logits = np.array([2.0, 1.0, 0.5, 0.1])   # the model's raw scores

for T in [0.2, 1.0, 2.0]:
    p = np.exp(logits / T)
    p = p / p.sum()                         # softmax: scores → probabilities
    print(f"T={T}:", {w: round(float(x), 2) for w, x in zip(words, p)})

# run: uv run python -m week02.temperature
