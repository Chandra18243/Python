import psutil

cpu_count = psutil.cpu_count()
usage = psutil.cpu_percent(interval=1)

print(f"My CPU count is {cpu_count}")
print(f"CPU usage is {usage}%")

threshold = float(input("Enter input value: "))

if usage > threshold:
    print("CPU is unhealthy")
else:
    print("CPU is healthy")
