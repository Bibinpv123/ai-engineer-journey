# week04/hello_ui.py
import gradio as gr

def greet(name: str) -> str:
    return f"Hello {name}!"

gr.Interface(fn=greet, inputs="text", outputs="text").launch()

# run: uv run python -m week04.hello_ui  → open http://127.0.0.1:7860
