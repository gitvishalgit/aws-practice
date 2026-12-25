# python condition stmt
cpu = float(input('Enter the cpu' ))

if cpu>50:
    print("cpu is overloaded")
elif cpu>20 and cpu<50:
    print('send alert')
else:
    print('cpu is normal')