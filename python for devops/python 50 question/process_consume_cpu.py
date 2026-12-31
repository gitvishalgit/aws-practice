import psutil

for process in psutil.process_iter(["pid", "name", "cpu_percent"]):
    try:
        if process.info["cpu_percent"] > 80:
            print(process.info)
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        pass