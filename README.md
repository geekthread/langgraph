# LangGraph Introduction

A beginner-friendly introduction to **LangGraph** — a library for building AI workflows as graphs. This project was originally a Google Colab notebook, adapted to run as a plain Python script.

---

## What is LangGraph?

Think of LangGraph as a way to build a **flowchart for your AI**. Instead of writing one big function that does everything, you break your logic into small steps called **nodes**, connect them with **edges** (arrows), and LangGraph runs them in order.

```
START → [node 1] → [node 2] → END
```

The cool thing: **nodes don't have to use AI at all** — they're just Python functions. LangGraph just manages the flow between them.

---

## What does this script do?

It builds **two separate chatbots**, each demonstrating a different concept.

### Chatbot 1 — No AI, just Python (graph_simple.png)

This graph has a single node that randomly picks a noun and adjective and combines them into a silly reply like:

> "Penguins are haunted"

**Purpose:** To show that LangGraph is just about wiring Python functions together. No LLM needed.

### Chatbot 2 — Real AI with GPT-4o-mini (graph_llm.png)

This graph has a single node that sends your message to OpenAI's `gpt-4o-mini` model and returns a real AI response.

**Purpose:** To show how easy it is to swap in an LLM once you understand the LangGraph pattern.

Both chatbots get a simple web UI powered by **Gradio** that opens in your browser.

---

## Key Concepts Explained Simply

### State
The "memory" of your graph — it holds all the messages exchanged so far. Every node reads from it and writes back to it.

### Node
A Python function that takes the current state and returns an updated state. This is where your logic lives.

### Edge
A connection between nodes that tells LangGraph what to run next.

### Reducer (`add_messages`)
When a node adds a new message to the state, LangGraph needs to know *how* to combine it with the existing messages. `add_messages` is a built-in helper that appends new messages rather than replacing old ones.

---

## Project Structure

```
langgraph/
├── chatbot_simple.py    # Chatbot 1 — no AI, random silly replies
├── chatbot_llm.py       # Chatbot 2 — powered by GPT-4o-mini
├── graph_simple.png     # Auto-generated diagram of the simple graph
├── graph_llm.png        # Auto-generated diagram of the LLM graph
├── .env                 # Your API keys (not committed to git)
└── README.md            # This file
```

---

## Setup & Running

### 1. Install dependencies

```bash
pip install langgraph langchain-openai gradio python-dotenv pillow
```

Or if you're using `uv`:

```bash
uv sync
```

### 2. Add your OpenAI API key (only needed for Chatbot 2)

Create a `.env` file in the project folder:

```
OPENAI_API_KEY=sk-...your-key-here...
```

### 3. Run a chatbot

**Chatbot 1 — no AI required:**
```bash
python chatbot_simple.py
```

**Chatbot 2 — uses GPT-4o-mini (needs API key):**
```bash
python chatbot_llm.py
```

In both cases:
- The graph diagram opens automatically in your image viewer.
- A browser tab opens with the Gradio chat UI.

---

## Why was this converted from Colab?

Google Colab is a notebook environment that supports special commands like `!pip install` and inline image display. Those don't work in a plain `.py` file, so this script was adapted to:

- Save graph images to `.png` files and open them with Pillow instead
- Use a local `.env` file instead of Colab's `/content/.env`
- Remove notebook-only syntax
