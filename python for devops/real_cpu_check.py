import psutil
# print(dir(psutil))      # dir display different libraris/function of psutils
# print(psutil.cpu_percent(interval=1))
# print(psutil.subprocess.__doc__) # fun.__doc__ will give you detailed info about function 

# using loop
threshold = float(input('Enter the threshold '))
for i in range(5):
    if psutil.cpu_percent(interval=1) > threshold:
        print('CPU is unhealthy..',psutil.cpu_percent(interval=1))
