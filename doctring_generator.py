import os
from dotenv import load_dotenv
from openai import OpenAI
import gradio as gr
from pathlib import Path

load_dotenv(override=True)
groq_api_key = os.getenv("GROQ_API_KEY")
google_api_key = os.getenv("GOOGLE_API_KEY")

groq_url = "https://api.groq.com/openai/v1"
ollama_url = "http://localhost:11434/v1"
gemini_url = "https://generativelanguage.googleapis.com/v1beta/openai/"

groq = OpenAI(api_key=groq_api_key, base_url=groq_url)
ollama = OpenAI(api_key="ollama", base_url=ollama_url)
gemini = OpenAI(api_key=google_api_key, base_url=gemini_url)

models = [
    "llama3.2",                 # Ollama, local, free
    "qwen2.5-coder",            # Ollama, local, free
    "openai/gpt-oss-120b",      # Groq, free tier, fast open-source
    "gemini-2.5-flash",         # Gemini, free tier
]

clients = {
    "llama3.2": ollama,
    "qwen2.5-coder": ollama,
    "openai/gpt-oss-120b": groq,
    "gemini-2.5-flash": gemini,
}


def generate_docstring(code_input, model):
    """Takes raw Python code as text (not a file) and returns it with docstrings added."""
    system_prompt = """
    You are a helpful assistant that generates industry standard docstring/comments for the given python file.
    Do not modify the actual code or logic. Return only raw code with the added docstrings/comments with no extra explanation or markdown formatting.
    """

    user_prompt = f"""
    Generate industry standard docstrings/comments where necessary for the following code:

    {code_input}
    """

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]

    client = clients[model]
    response = client.chat.completions.create(model=model, messages=messages, temperature=0)
    reply = response.choices[0].message.content
    return reply

demo = gr.Interface(
    fn=generate_docstring,
    inputs=[
        gr.Textbox(label="Paste your Python code", lines=20),
        gr.Dropdown(choices=models, label="Model", value="llama3.2")
    ],
    outputs=gr.Code(label="Documented Code", language="python"),
    title="Docstring & Comment Generator",
    description="Paste undocumented Python code and choose a model to add industry-standard docstrings and comments."
)

if __name__ == "__main__":
    demo.launch()