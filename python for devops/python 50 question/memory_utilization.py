import psutil
memory = psutil.virtual_memory()
print("Totoal Ram:",memory.total)
print("Used Ram:",memory.used)
print("Available Ram:",memory.available)
print("Ram: Usage:",memory.percent)

if memory.percent > 80:
    print("WARNING: High memory usage.")