from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os
from langgraph.graph import (StateGraph,MessagesState,START,END)
from langgraph.prebuilt import (ToolNode,tools_condition)
from tools.system_tools import tools


# load environment variables from .env
load_dotenv()
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
API_KEY = os.getenv("GEMINI_API_KEY")



# connect to Gemini
llm = ChatGoogleGenerativeAI(
    model=MODEL_NAME,
    api_key=API_KEY,
    temperature=0
)

# Bind tools to LLM
llm_with_tools = llm.bind_tools(tools)


# Agent node
def agent(state: MessagesState):

    response = llm_with_tools.invoke(
        state["messages"]
    )

    return {
        "messages": [response]
    }

# Build graph
builder = StateGraph(MessagesState)


# Add nodes
builder.add_node("agent", agent)

builder.add_node(
    "tools",
    ToolNode(tools)
)

# Add edges
builder.add_edge(START, "agent")

builder.add_conditional_edges(
    "agent",
    tools_condition,
    {
        "tools": "tools",
        END: END
    }
)

builder.add_edge("tools", "agent")


# Compile graph
graph = builder.compile()
