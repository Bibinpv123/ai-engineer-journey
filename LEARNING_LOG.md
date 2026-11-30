## Day 1 — Setup

- Learned: uv is like npm + nvm; .venv is like node_modules.
- Broke/fixed: (write what went wrong, if anything)
- Question: (one open question)

## Week 2 — Tokens

```
text       chars  tiktoken  qwen
english       39         9     9
malayalam     39        17    57
python        31        11    11
```

- Learned: the same sentence can cost very different numbers of tokens, depending on the language and the tokenizer.
- Broke/fixed: the last line of the pasted code was cut off; added `:>6}")`.
- Question: (one open question)

## Week 2 — Temperature

```
T=0.2: {'cat': 0.99, 'dog': 0.01, 'car': 0.0, 'sky': 0.0}
T=1.0: {'cat': 0.57, 'dog': 0.21, 'car': 0.13, 'sky': 0.09}
T=2.0: {'cat': 0.41, 'dog': 0.25, 'car': 0.19, 'sky': 0.16}
```

- Learned: Temperature divides the model's raw scores before softmax turns them into probabilities. A low temperature makes the top word win almost every time, and a high one gives the less likely words more of a chance.
- Question: (one open question)
