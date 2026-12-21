# Task: Fetch Local Server CPU Count and Usage Using psutil
# and Check CPU Health Based on a User-Defined Threshold

import psutil

# Get the total number of logical CPUs
cpu_count = psutil.cpu_count()

# Collect CPU usage percentage over a 1-second interval
usage = psutil.cpu_percent(interval=1)

# Display CPU count and usage
print(f"My CPU count is {cpu_count}")
print(f"CPU usage is {usage}%")

# Get the CPU threshold from the user
threshold = float(input("Enter CPU threshold percentage: "))

# Check CPU health based on the user-defined threshold
if usage > threshold:
    print("CPU is unhealthy")
else:
    print("CPU is healthy")
