import psutil

disk = psutil.disk_usage("/")
# in GB
print("Total disk:", disk.total / (1024 ** 3))
print("Used disk:", disk.used / (1024 ** 3))
print("Free disk:", disk.free / (1024 ** 3))
print("Disk Usage:", disk.percent, "%")

if disk.percent > 90:
    print("ALERT: Disk space is almost full")