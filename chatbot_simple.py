from typing import Annotated
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from dotenv import load_dotenv
from pydantic import BaseModel
from PIL import Image as PILImage
import gradio as gr
import random

load_dotenv(override=True)

nouns = ["Cabbages", "Unicorns", "Toasters", "Penguins", "Bananas", "Zombies", "Rainbows", "Eels", "Pickles", "Muffins"]
adjectives = ["outrageous", "smelly", "pedantic", "existential", "moody", "sparkly", "untrustworthy", "sarcastic", "squishy", "haunted"]


class State(BaseModel):
    messages: Annotated[list, add_messages]


graph_builder = StateGraph(State)


def our_first_node(old_state: State) -> State:
    reply = f"{random.choice(nouns)} are {random.choice(adjectives)}"
    return State(messages=[{"role": "assistant", "content": reply}])


graph_builder.add_node("first_node", our_first_node)
graph_builder.add_edge(START, "first_node")
graph_builder.add_edge("first_node", END)

graph = graph_builder.compile()

with open("graph_simple.png", "wb") as f:
    f.write(graph.get_graph().draw_mermaid_png())
print("Graph saved to graph_simple.png")
PILImage.open("graph_simple.png").show()


def chat(user_input: str, history):
    state = State(messages=[{"role": "user", "content": user_input}])
    result = graph.invoke(state)
    return result["messages"][-1].content


gr.ChatInterface(chat).launch()
