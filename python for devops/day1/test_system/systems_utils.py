# Goal: Create function that can be reused and show the system info.
import psutil

def get_system_details():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk_uses = psutil.disk_usage("/").percent # "/" entire file system
    system_info = {
        'cpu': cpu,
        'ram': ram,
        'disk_uses': disk_uses
    }
    return system_info
