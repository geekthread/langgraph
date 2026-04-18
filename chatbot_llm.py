from typing import Annotated
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from pydantic import BaseModel
from PIL import Image as PILImage
import gradio as gr

# Load OPENAI_API_KEY from .env file
load_dotenv(override=True)


# --- Step 1: Define State ---
# State is the shared memory of the graph.
# It holds all messages exchanged so far.
# `add_messages` is a built-in reducer that appends new messages
# instead of replacing old ones.
class State(BaseModel):
    messages: Annotated[list, add_messages]


# --- Step 2: Create the Graph Builder ---
# StateGraph is the blueprint for our graph.
# We pass our State class so it knows what data to carry around.
graph_builder = StateGraph(State)


# --- Step 3: Set up the LLM ---
# We're using OpenAI's gpt-4o-mini model via LangChain.
# The API key is picked up automatically from the .env file.
llm = ChatOpenAI(model="gpt-4o-mini")


# --- Step 4: Define a Node ---
# A node is just a Python function.
# It receives the current state, does something, and returns an updated state.
# Here we send all messages so far to the LLM and get a reply.
def chatbot_node(old_state: State) -> State:
    response = llm.invoke(old_state.messages)
    return State(messages=[response])


# --- Step 5: Register the Node ---
# Tell the graph builder this function exists as a node called "chatbot".
graph_builder.add_node("chatbot", chatbot_node)


# --- Step 6: Add Edges ---
# Edges define the flow: START → chatbot → END
# This means: when the graph runs, go straight to "chatbot", then finish.
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)


# --- Step 7: Compile the Graph ---
# Compiling locks in the structure and makes the graph ready to run.
graph = graph_builder.compile()


# --- Step 8: Visualize the Graph ---
# Save a diagram of the graph as a PNG and open it in your image viewer.
with open("graph_llm.png", "wb") as f:
    f.write(graph.get_graph().draw_mermaid_png())
print("Graph saved to graph_llm.png")
PILImage.open("graph_llm.png").show()


# --- Step 9: Define the Chat Function ---
# This is called every time the user sends a message in the Gradio UI.
# It wraps the input into a State, runs the graph, and returns the AI's reply.
def chat(user_input: str, history):
    print("\n--- History so far ---")
    for msg in history:
        print(f"  {msg['role'].upper()}: {msg['content']}")
    print(f"--- Current message ---")
    print(f"  USER: {user_input}")
    print("-----------------------\n")

    initial_state = State(messages=[{"role": "user", "content": user_input}])
    result = graph.invoke(initial_state)
    return result["messages"][-1].content


# --- Step 10: Launch the Chat UI ---
# Gradio creates a simple web UI at http://127.0.0.1:7860
gr.ChatInterface(chat).launch()
