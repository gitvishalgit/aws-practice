from langchain.agents import create_agent
from langchain.tools import tool
import psutil





def collect_metrics():
    """Check the local computer's CPU and RAM usage."""
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage("C:\\")

    return {
        "cpu": round(cpu, 1),

        "ram": {
            "percent": round(ram.percent, 1),
            "used": round(ram.used / (1024 ** 3), 2),
            "total": round(ram.total / (1024 ** 3), 2)
        },

        "disk": {
            "percent": round(disk.percent, 1),
            "used": round(disk.used / (1024 ** 3), 2),
            "total": round(disk.total / (1024 ** 3), 2)
        }
    }


@tool
def check_server_resources():
    """Get current Windows server CPU, RAM and Disk usage."""

    metrics = collect_metrics()

    return (
        f"CPU Usage: {metrics['cpu']}%\n"
        f"RAM Usage: {metrics['ram']['percent']}%\n"
        f"RAM: {metrics['ram']['used']} GB / "
        f"{metrics['ram']['total']} GB\n"
        f"Disk Usage: {metrics['disk']['percent']}%\n"
        f"Disk: {metrics['disk']['used']} GB / "
        f"{metrics['disk']['total']} GB"
    )


tools = [check_server_resources]






