# Model shortlist: chat, code, summarisation

Checked on 2026-12-03 from the Hugging Face Models page (sorted by most downloads). Size is the parameter count; downloads are for the last 30 days.

## Chat
| task | model                              | size  | licence    | notes |
|------|------------------------------------|-------|------------|-------|
| chat | Qwen/Qwen3-4B-Instruct-2507        | 4.0B  | Apache-2.0 | Most downloaded instruct model (16.9M). Small enough for a 16 GB Mac |
| chat | Qwen/Qwen2.5-7B-Instruct           | 7.6B  | Apache-2.0 | The model behind my Ollama `qwen2.5:7b` (5.6M) |
| chat | meta-llama/Llama-3.2-3B-Instruct   | 3.2B  | Llama 3.2  | **Gated**: needs approved access (0.6M) |
| chat | mistralai/Mistral-7B-Instruct-v0.3 | 7.25B | Apache-2.0 | Not gated (1.7M) |
| chat | microsoft/Phi-4-mini-instruct      | 3.8B  | MIT        | The most permissive licence here (0.3M) |

## Code
| task | model                                     | size  | licence            | notes |
|------|-------------------------------------------|-------|--------------------|-------|
| code | Qwen/Qwen2.5-Coder-7B-Instruct            | 7.6B  | Apache-2.0         | The most downloaded coder that fits a 16 GB Mac (1.6M) |
| code | Qwen/Qwen2.5-Coder-14B-Instruct           | 14.8B | Apache-2.0         | Needs 4-bit quantisation to fit in 16 GB (1.3M) |
| code | Qwen/Qwen3-Coder-30B-A3B-Instruct         | 30.5B | Apache-2.0         | Mixture of experts: only about 3B active per token, but all 30.5B must fit in memory (1.9M) |
| code | deepseek-ai/deepseek-coder-6.7b-instruct  | 6.7B  | DeepSeek (other)   | Custom licence: read the terms before commercial use (54K) |
| code | bigcode/starcoder2-15b-instruct-v0.1      | 16.0B | BigCode OpenRAIL-M | Trained on permissively licensed code; the licence has use restrictions |

## Summarisation
| task  | model                              | size   | licence              | notes |
|-------|------------------------------------|--------|----------------------|-------|
| summ. | facebook/bart-large-cnn            | 0.4B   | MIT                  | Trained on news (CNN/DailyMail); the most downloaded (1.0M) |
| summ. | sshleifer/distilbart-cnn-12-6      | ~0.31B | Apache-2.0           | A smaller, faster BART-CNN |
| summ. | philschmid/bart-large-cnn-samsum   | ~0.41B | MIT                  | Tuned on chat conversations (SAMSum) |
| summ. | pszemraj/led-large-book-summary    | 0.46B  | Apache-2.0, BSD-3    | Built for long documents |
| summ. | csebuetnlp/mT5_multilingual_XLSum  | ~0.58B | not stated           | Multilingual news summaries; no licence in the card, so ask before commercial use |

`~` means the size was worked out from the fp32 weight file (bytes ÷ 4), because the repo has no safetensors summary.

## What I noticed
- **Qwen dominates the download charts**, and many entries are re-uploads of the same model in other formats (`-AWQ`, `-FP8`, `-GGUF`, `mlx-community/…`). I listed only the originals.
- **Licence matters as much as size.** Apache-2.0 and MIT allow commercial use. Llama and Gemma have their own terms and are gated, and some cards (`not stated`) give no licence at all.
- **Summarisation models are tiny** (0.3–0.6B) and do one job. A chat model like Qwen can also summarise, as the Week 4 brochure did, but it's 10–20× bigger.
