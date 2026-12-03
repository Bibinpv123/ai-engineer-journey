# week05/app.py — the Gradio UI only: it wires the pieces together
import tempfile
import gradio as gr
from week05.agent import postcard_for, reply_stream
from week05.db import setup
from week05.voice import speak, transcribe

setup()                             # create flight.db if it isn't there (e.g. on a fresh Space)


def text_of(content) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(part.get("text", "") for part in content if isinstance(part, dict))
    return ""                       # a postcard image: no text to send to the model


def chat(message, history, boarding_pass, mic, voice_on):
    if not message.strip():
        yield "Type a question, or record one.", None
        return
    history = [{"role": m["role"], "content": text_of(m["content"])} for m in history]
    history = [m for m in history if m["content"]]      # skip postcard images
    text = ""
    for text in reply_stream(message, history, boarding_pass):
        yield text, None                                # the answer grows on screen
    audio = speak(text, tempfile.NamedTemporaryFile(suffix=".wav", delete=False).name) if voice_on and text else None
    card = postcard_for(message)
    yield ([text, gr.Image(card)] if card else text), audio    # the answer (+ postcard), and the voice


with gr.Blocks() as demo:
    voice_out = gr.Audio(label="FlightAI's voice", autoplay=True, render=False)
    mic = gr.Audio(sources=["microphone"], type="filepath", label="Ask by voice", render=False)
    ci = gr.ChatInterface(chat, title="FlightAI",
                          additional_inputs=[gr.Image(type="filepath", label="Boarding pass"),
                                             mic,
                                             gr.Checkbox(label="Voice replies", value=True)],
                          additional_inputs_accordion=gr.Accordion("Boarding pass and voice", open=True),
                          additional_outputs=[voice_out])
    mic.stop_recording(transcribe, mic, ci.textbox)    # your words → the text box
    voice_out.render()

if __name__ == "__main__":
    demo.launch()

# run: uv run python -m week05.app
