# AI Docstring Generator

Paste undocumented Python code, pick a model, and get the same code back with industry-standard docstrings and comments. The logic is left unchanged.

The app talks to four models, local and hosted, through one interface by pointing the OpenAI Python client at each provider's OpenAI-compatible endpoint.

---

## Models

| Model | Provider | Notes |
|---|---|---|
| llama3.2 | Ollama | Runs locally, free |
| qwen2.5-coder | Ollama | Runs locally, free, tuned for code |
| openai/gpt-oss-120b | Groq | Hosted, fast open-weights model |
| gemini-2.5-flash | Google Gemini | Hosted |

---

## Technical Stack

- **LLM client:** OpenAI Python SDK with custom `base_url` per provider
- **Providers:** Ollama, Groq, Google Gemini
- **Frontend:** Gradio

---

## How to Run Locally

```bash
git clone https://github.com/RiSHLEO/ai-doctring-generator
cd ai-doctring-generator
pip install openai python-dotenv gradio
```

For the local models, install [Ollama](https://ollama.com) and pull them:

```bash
ollama pull llama3.2
ollama pull qwen2.5-coder
```

For the hosted models, create a `.env` file:

```
GROQ_API_KEY=your-key-here
GOOGLE_API_KEY=your-key-here
```

Then run:

```bash
python doctring_generator.py
```

`sample_code.py` contains undocumented functions and a class you can paste in to try it.
