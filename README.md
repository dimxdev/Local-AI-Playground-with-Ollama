**English** | [Bahasa Indonesia](README.id.md)

# Local AI Playground with Ollama

A small experiment project for running language models locally with [Ollama](https://ollama.com) and Python. It defines three custom assistants through Ollama `Modelfile`s (each with its own system prompt) and three short Python scripts that talk to them: a plain text chat, an image description example (multimodal input), and a tool-calling example that lets a model read the PC's CPU, RAM, and disk usage.

Everything runs on the local machine through the Ollama server. No cloud API or API key is used.

## Custom models

| Model | Base model | Defined in | Purpose |
|-------|------------|------------|---------|
| `dimmai:v1` | `gemma3:4b` | `Modelfile` | A personal assistant that represents the repository owner. The system prompt holds a profile of the owner (identity, background, tech stack, timeline, projects) and instructions for how to answer. Sampling parameters: temperature 0.72, top_p 0.92, top_k 50, repeat_penalty 1.05, num_ctx 4096. |
| `dimgambarai:v3` | `gemma3:4b` | `Modelfile2` | An image-reading assistant. Its prompt tells it to describe what it sees, comment on the artistic value, and say so when an image is unclear. |
| `pcmonitorai:v1` | `qwen3.5:2b` | `PCMonitorModelFile` | A PC health checker that is told to answer only when a system tool was used. Temperature 0.2. |

## Scripts

- `chat.py`: sends one fixed text message to `dimgambarai:v3` and prints the reply. Edit the message and model name in the file to chat with another model.
- `main.py`: asks for an image file name or path, sends it to `dimgambarai:v3` with the question "Ini gambar apa ya?" (What is this picture?), and prints the description.
- `tooling.py`: defines a Python function `ambil_status_simpel` that uses `psutil` to read CPU, RAM, and disk usage percentages. It passes the function as a tool to `pcmonitorai:v1`. When the model asks for the tool, the script runs it, sends the result back as a tool message, and prints the model's final answer. If the model does not call the tool, the script prints its direct answer and labels it as non-tooling.

## Project structure

```
Modelfile              DIMMAI assistant
Modelfile2             DimGambarAI image assistant
PCMonitorModelFile     PCMonitorAI tooling assistant
chat.py                text chat example
main.py                image description example
tooling.py             function-calling example with psutil
requirements.txt       ollama, psutil
```

## Getting started

Prerequisites: Ollama installed and running, and Python 3.10 or newer.

1. Download the base models:

   ```bash
   ollama pull gemma3:4b
   ollama pull qwen3.5:2b
   ```

2. Build the custom models:

   ```bash
   ollama create dimmai:v1 -f Modelfile
   ollama create dimgambarai:v3 -f Modelfile2
   ollama create pcmonitorai:v1 -f PCMonitorModelFile
   ```

3. Create a virtual environment and install the dependencies:

   ```bash
   python -m venv venv
   source venv/bin/activate        # Windows PowerShell: .\venv\Scripts\activate
   pip install -r requirements.txt
   ```

4. Run a script:

   ```bash
   python tooling.py   # PC health check with tool calling
   python main.py      # describe a local image
   python chat.py      # plain text chat
   ```

## Context

A personal project for learning how to build custom Ollama models and use the Ollama Python library (text, images, and tool calling). The system prompts and sample messages are written in Indonesian.
