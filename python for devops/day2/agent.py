from langchain_ollama import ChatOllama
from devops_tools import read_log_file, count_log_level,show_docker_container
from langchain_core.tools import tool
from langchain.agents import create_agent

llm = ChatOllama(
    model = "llama3.2",
    base_url = "http://localhost:11434",
    temperature = 0
)

# tools
@tool
def analyze_logs(path):
    """
    This tools counts the Log levels, INFO, ERROR, WARNING from a given file
    path
    """
    return count_log_level(read_log_file(path))

@tool
def get_docker_container():
    '''
    This tool internally run docker command via subprocess and get the
    running and exited containers information.
    '''
    return show_docker_container()


# LLM + Tools = AI Agents
TOOLS = [analyze_logs,get_docker_container]
SYSTEM_PROMPTS = """
    ***Task***
    You are a DevOps assistant. Use analyze_logs for exact log counts and
    list_docker_containers to see what is running - never guess.
    Report the facts, then give a short plain-English summary.
    Suggest actions only, never run them.
"""
agent = create_agent(llm,tools=TOOLS, system_prompt=SYSTEM_PROMPTS)
question = input("Enter your question for Devops agent: ")
result = agent.invoke({'messages':[('user',question)]})
print("\n Thinking....\n")
# the last message is the agents final answer
print(result['messages'][-1].content) # gives last content 