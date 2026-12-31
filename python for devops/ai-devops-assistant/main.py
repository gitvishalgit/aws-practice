import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_ollama import ChatOllama
import psutil 
from tools.aws_tools import check_ec2_instance, check_s3_buckets
from tools.kubernetes_tools import (check_kubernetes_pods,check_kubernetes_deployments,
                                    check_kubernetes_nodes,)

# Load environment variables
load_dotenv()

MODEL_NAME = os.getenv("OLLAMA_MODEL", "qwen2.5:0.5b")
OLLAMA_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)


# Create a DevOps tool
@tool
def check_server_resources() -> str:
    """Check the local computer's CPU , RAM and disk usage."""

    cpu_usage = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("C:\\")

    return (
        f"CPU Usage: {cpu_usage}%\n"
        f"RAM Usage: {memory.percent}%\n"
        f"Total RAM: {memory.total / (1024**3):.2f} GB\n"
        f"Available RAM: {memory.available / (1024**3):.2f} GB\n"
        f"Disk Usage: {disk.percent}%\n"
        f"Total Disk: {disk.total / (1024**3):.2f} GB\n"
        f"Free Disk: {disk.free / (1024**3):.2f} GB"
    )


# Connect to Ollama
model = ChatOllama(
    model=MODEL_NAME,
    base_url=OLLAMA_URL,
    temperature=0,
    num_predict=256,
)


# Create the agent
agent = create_agent(
    model=model,
    tools=[check_server_resources, check_ec2_instance, check_s3_buckets,check_kubernetes_pods,
            check_kubernetes_deployments,check_kubernetes_nodes,],
    system_prompt=(
        "You are a DevOps assistant. "
        "Use the available tools to answer infrastructure questions. "
        "Only report information returned by tools. "
        "Do not invent monitoring results. "
        "Do not perform infrastructure modifications."
    )
)


# Ask the agent a question
if __name__ == "__main__":

    question = input("DevOps Assistant: ")

    response = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    print("\nAssistant:")
    print(response["messages"][-1].content)
