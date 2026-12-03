---
title: FlightAI
emoji: ✈️
colorFrom: green
colorTo: blue
sdk: gradio
sdk_version: 6.33.0
python_version: "3.12"
app_file: app.py
pinned: false
---

# FlightAI

A support assistant for FlyKerala, a made-up airline, built during week 5 of an AI-engineering course.

## What it can do
- **Chat**, streamed, on Groq (`openai/gpt-oss-120b`), following the airline's rules in `week05/prompts.py`.
- **Tools over SQLite**: ticket prices, and bookings. A booking is saved only after you reply "yes".
- **Boarding pass**: upload an image, and Gemini reads the passenger, flight, seat, date and gate.
- **Postcards**: ask about a city that has a picture in `week05/postcards/`.
- **Voice**: record a question (Whisper tiny), and hear the answer (Kokoro).

## Try it
1. *How much is a ticket to Dubai?*
2. *Book Dubai for Anu Thomas on 2027-02-01*, then reply **yes**.
3. *Book Paris for Anu on 2027-02-01*: Paris isn't served, so FlightAI lists the cities it flies to.

## Limits
- Bookings live in a SQLite file inside the Space. They disappear when the Space restarts.
- One booking can wait for "yes" at a time, shared by everyone using the Space.
- On the free CPU, the first voice reply takes a while as the voice models load.

## Secrets
Set `GROQ_API_KEY` and `GEMINI_API_KEY` under **Settings → Variables and secrets**.
