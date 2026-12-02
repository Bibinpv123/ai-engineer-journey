import gradio as gr
from week04.brochure import write_brochure, stream_brochure

MODELS = ["groq:openai/gpt-oss-120b", "gemini:gemini-3.5-flash-lite", "ollama:qwen2.5:7b"]

with gr.Blocks(title="Brochure Studio") as demo:
    gr.Markdown("# Brochure Studio")
    url = gr.Textbox(label="Company URL", value="https://huggingface.co")
    model = gr.Dropdown(MODELS, value=MODELS[0], label="Model")
    language = gr.Dropdown(["English", "Malayalam", "Hindi", "Spanish"], value="English", label="Language")
    go = gr.Button("Generate", variant="primary")
    out = gr.Markdown()
    stats = gr.Markdown()
    go.click(stream_brochure, inputs=[url, model, language], outputs=[out, stats])

demo.launch()

# run: uv run python -m week04.app
