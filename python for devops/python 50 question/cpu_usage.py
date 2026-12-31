import psutil

cpu = psutil.cpu_percent(interval=2)

print("CPU Usage:", cpu, "%")

if cpu > 80:
    print("WARNING: High CPU usage")
else:
    print("CPU usage is normal")
