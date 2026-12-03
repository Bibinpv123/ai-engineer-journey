# Model card summary: ibm-granite/granite-3.3-8b-instruct

1. **Purpose:** a general instruction-following model for AI assistants and business apps: summarisation, extraction, question answering, RAG, code and function calling.
2. **Size and base:** 8B parameters (8.17B), fine-tuned from Granite-3.3-8B-Base by IBM; released 16 April 2025.
3. **Reasoning:** can "think" first, writing its reasoning in `<think>` tags and its answer in `<response>` tags.
4. **Training data:** public datasets with permissive licences, plus IBM's own synthetic data for reasoning. Trained on IBM's Blue Vela cluster (NVIDIA H100 GPUs).
5. **Languages:** 12: English, German, Spanish, French, Japanese, Portuguese, Arabic, Czech, Italian, Korean, Dutch, Chinese. **Not Malayalam.**
6. **Context length:** 128K tokens.
7. **Licence:** Apache 2.0, not gated. Commercial use is allowed.
8. **Evaluation (selected):** HumanEval 89.7, GSM8K 80.9, IFEval 74.8, BigBenchHard 69.1, MMLU 65.5, Arena-Hard 57.6, PopQA 26.2.
9. **Reading the scores:** strong at code and maths, weak at factual recall (PopQA 26.2), so it should get facts from tools or RAG rather than memory.
10. **Limitations:** the card gives only one sentence and points to the base model's card, which is a gap. Sources: [model card](https://huggingface.co/ibm-granite/granite-3.3-8b-instruct).
