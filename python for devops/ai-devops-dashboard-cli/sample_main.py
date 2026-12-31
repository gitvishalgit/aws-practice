import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_ollama import ChatOllama
import psutil

# load environment variable
load_dotenv()
MODEL_NAME=os.getenv("OLLAMA_MODEL","llama3.2")
OLLAMA_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)

@tool
def check_server_resource() -> str:
    """Check the local computer's CPU and RAM usage."""
    cpu_usage = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk_usage = psutil.disk_usage("C:\\")

    return (
        f"CPU Usage: {cpu_usage}%\n"
        f"RAM Usage: {memory.percent}%\n"
        f"Total RAM: {memory.total / (1024**3):.2f} GB\n"
        f"Available RAM: {memory.available / (1024**3):.2f} GB\n"
        f"Disk Usage: {disk_usage.percent}%\n"
        f"Total Disk: {disk_usage.total / (1024**3):.2f} GB\n"
        f"Free Disk: {disk_usage.free / (1024**3):.2f} GB"
    )

# connect to ollama
model = ChatOllama(
    model = MODEL_NAME,
    base_url = OLLAMA_URL,
    temperature = 0
)

agent = create_agent(
    model = model,
    tools=[check_server_resource],
    system_prompt=(
        "You are a DevOps assistant. "
        "Use the available tools to answer infrastructure questions. "
        "Only report information returned by tools. "
        "Do not invent monitoring results. "
        "Do not perform infrastructure modifications."
    )
)

if __name__ == '__main__':
    question = input('Devops Assistent: ')
    response = agent.invoke({
        'messages':[
            {'role':'user', 'content':question}
        ]
    })

    print("\nAssistant:")
    print(response["messages"][-1].content)