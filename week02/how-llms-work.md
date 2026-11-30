# How an LLM answers a question

An LLM (large language model) is the kind of program behind chatbots like
ChatGPT and Claude. At heart, it does one thing: it guesses what comes next in
a piece of text, over and over. Say you ask: **"What is the capital of France?"**

1. **The question is split into tokens.**
   A token is a small piece of text: a word, part of a word, or a punctuation
   mark. Your question might become: What | is | the | capital | of | France | ?

2. **Each token becomes a list of numbers (an embedding).**
   Computers work with numbers, so each token is swapped for a long list of
   them. Think of it as a location on a map of meaning: "France" sits near
   "Spain" and far from "banana".

3. **The model looks at all tokens together (attention) to understand context.**
   "Capital" could mean a city, money, or an uppercase letter. Because "France"
   is nearby, the model treats it as a city. Attention is how it works out which
   words matter to each other.

4. **It predicts the most likely next token and adds it.**
   The model scores every token it knows by how well it would fit next. "The"
   might score high and "banana" very low. Usually it picks a top scorer, with a
   little randomness, so the same question can get differently worded answers.

5. **It repeats step 4 until the answer is complete.**
   It reads everything again, including the word it just added, and predicts the
   next one: The... capital... of... France... is... Paris. Then it predicts a
   special "stop" token, and the answer ends.

**Why it sometimes makes things up:** It is built to produce text that sounds
likely, and likely is not the same as true. It doesn't automatically check its
facts. When it doesn't know something, it can still write a smooth, confident
answer that is wrong. This is called a hallucination.

**Why it knows things:** Before you ever used it, it practised guessing the next
word on an enormous amount of text. Each wrong guess slightly adjusted billions
of internal numbers. "The capital of France is" was so often followed by "Paris"
that the pattern stuck. It doesn't store a copy of every page, more like an
imperfect memory of what it read.

**Why it can't know today's news:** Its training stopped on a certain date, and
those internal numbers don't change when you chat with it. It's like a
well-read person who hasn't seen a newspaper since. It can only know about today
if someone puts the news in front of it: you paste in an article, or the app
runs a web search and adds the results to your question.
