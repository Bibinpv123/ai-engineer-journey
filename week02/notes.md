# week02/notes.md

Source: Hugging Face LLM course, chapter 1 "Transformer models"
https://huggingface.co/learn/llm-course/chapter1/1

## New words
- transformer: a neural network architecture built from attention layers. Introduced in 2017, originally for translation.
- token: the unit of text a model reads and writes, a word or part of a word. "Sylvain" becomes S, ##yl, ##va, ##in.
- pretraining: training from scratch. Weights start random, and it takes huge amounts of data and up to several weeks.
- fine-tuning: extra training of a pretrained model on a smaller dataset for your task.
- encoder / decoder: the encoder turns input into a representation (understanding). The decoder produces output one token at a time (generating).

### The big picture
- NLP: the field of getting computers to understand and generate human language.
- LLM: a very large language model that can do many tasks, instead of one model per task.
- language model: a model trained on large amounts of raw text.
- parameters / weights: the numbers a model learns during training.
- pipeline(): the Transformers function that does preprocess -> model -> postprocess.
- Hub: Hugging Face's site for sharing models and datasets.

### Training
- self-supervised learning: the training target is computed from the text itself, so no human labels are needed.
- supervised learning: training on examples labelled by humans.
- transfer learning: carrying a pretrained model's knowledge over to a new task.
- causal language modeling: predict the next token from earlier tokens only (GPT).
- masked language modeling: predict a hidden token from the words on both sides (BERT).
- instruction tuning: fine-tuning a model to follow instructions and be helpful.

### Architecture
- attention: how the model decides which other words matter for the current word.
- attention mask: blocks attention to some positions, such as padding or future words.
- bidirectional: can look at words both before and after (encoders).
- auto-regressive: each new token depends on the ones before it (decoders).
- sequence-to-sequence: uses both an encoder and a decoder.
- architecture: the skeleton, meaning the layers and operations. Example: BERT.
- checkpoint: the weights loaded into an architecture. Example: bert-base-cased.
- model: a loose word that can mean either one.
- head: a small layer added on the end for a specific task.
- embedding: a list of numbers representing a token.
- positional encoding: tells the model what order the tokens are in.
- BPE / WordPiece: ways of splitting text into tokens (GPT-2 uses BPE, BERT uses WordPiece).
- logits: raw scores before they become probabilities.
- softmax: turns logits into probabilities.

| Type            | Examples          | Good for                                  |
| --------------- | ----------------- | ----------------------------------------- |
| encoder-only    | BERT, DistilBERT  | classification, NER, extractive QA        |
| decoder-only    | GPT, Llama, Gemma | text generation                           |
| encoder-decoder | T5, BART          | translation, summarization                |

### Inside the transformer
Source: The Illustrated Transformer, https://jalammar.github.io/illustrated-transformer/
Example: "The animal didn't cross the street because it was too tired."

- embedding: a word's meaning as a list of numbers (512 in the original Transformer).
- query: what a word is looking for. ("it" asks: which word do I refer to?)
- key: a word's label, which queries are compared against.
- value: the information a word passes on if it matches.
- attention head: one full query/key/value search. The original has 8 in parallel, each free to focus on different things.
- feed-forward layer: a small neural network that processes each word separately, after attention.

#### One token's path through a decoder
Sentence: "I sat by the river bank". Following the token "bank". Numbers are made up.

```
 token "bank"
      ↓
 EMBEDDING                        [0.2, -0.7, 0.5, ...]
      ↓                           meaning is vague: money bank or river bank?
 + POSITION                       "I am token number 6"
      ↓
 ┌──────────── repeated N times ────────────┐
 │  SELF-ATTENTION   (words talk)           │
 │    I    sat    by    the   river   bank  │
 │   2%    8%     3%    2%     60%    25%   │
 │    → "bank" now means river bank         │
 │                  ↓                       │
 │  FEED-FORWARD     (each word thinks)     │
 │    → works on "bank" alone               │
 └──────────────────────────────────────────┘
      ↓
 FINAL LAYER + SOFTMAX            and 30% | . 25% | watching 15% | ...
      ↓                           a probability for every token
 SAMPLING                         temperature, top-p → picks one
      ↓
 next token: "and"                then the whole path runs again
```

### Tasks
- sentiment analysis: is this text positive or negative?
- zero-shot classification: sort text into labels you choose, with no fine-tuning.
- fill-mask: predict the missing word.
- NER (named entity recognition): find people, places and organizations.
- extractive QA: answer a question by copying a span out of the given text.

### Generating text (inference)
- inference: using a trained model to produce output.
- prompt: the input text that guides the output.
- in-context / few-shot learning: learning a task from examples in the prompt, without retraining.
- context length: the most tokens a model can process at once.
- prefill: the first phase, which processes the whole prompt.
- decode: the second phase, which generates one token at a time.
- EOS token: "end of sequence", tells generation to stop.
- temperature: above 1 is more random, below 1 is more focused.
- top-k: only consider the k most likely next tokens.
- top-p: only consider the most likely tokens that add up to probability p.
- presence penalty: fixed penalty for any token already used.
- frequency penalty: penalty that grows the more a token is used.
- beam search: follows several possible continuations at once.
- TTFT: time to first token.
- TPOT: time per output token.
- throughput: how many requests can be handled at once.
- VRAM: GPU memory, often the main limit.
- KV cache: saves intermediate results so they aren't recomputed. Uses more memory, runs faster.

### Limitations
- hallucination: a wrong answer stated confidently.
- bias: unfair patterns picked up from training data. Fine-tuning does not remove them.

## Closed (API only)
(names checked 30 Nov 2026)
- GPT — OpenAI — the family behind ChatGPT. Newest: GPT-6.2 Astra, for complex reasoning and coding.
- Claude — Anthropic — known for coding and agents. Newest: Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5.
- Gemini — Google — known for long context (1M tokens) and multimodal input. Newest: Gemini 4; Carbon is #1 on LMArena text.
- Grok — xAI — built-in search of X (Twitter). Newest: Grok 4.7.
- Muse — Meta — Meta's move from open Llama to closed models. Newest: Muse Wonder, #4 on LMArena text.

## Open-weight (download and run)
- Llama — Meta — the family that made open weights popular. Newest on Hugging Face is still Llama 4 (April 2025). Own licence, access by request.
- Qwen — Alibaba — wide range of sizes, 27B to 2.4T in Qwen3.8. The 27B is Apache 2.0; the biggest have their own licence.
- Gemma — Google — small enough for a laptop or phone (Gemma 4: E2B to 31B). Apache 2.0.
- Granite — IBM — built for business use, 3B to 30B (Granite 4.2). Apache 2.0.
- DeepSeek — DeepSeek — very large models under the permissive MIT licence. Newest: V4.1-Flash-1017.

Open-weight means you can download the weights. The licence decides what you may do with them.

## Still fuzzy
- 

## Questions
- 
