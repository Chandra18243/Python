# Task: Collect Local Server Information and Monitor CPU, Memory, and Disk Usage
# Using psutil and platform, and Generate a Health Report Based on Predefined Thresholds 

import psutil
import platform

# Collect local server information
server = {
    "name": platform.node(),
    "os": platform.system(),
    "cpu": psutil.cpu_percent(interval=1),
    "memory": psutil.virtual_memory().percent,
    "disk": psutil.disk_usage("/").percent
}

healthy = 0
warning = 0

print("\n------ SERVER HEALTH REPORT ------")

print(f"Server Name: {server['name']}")
print(f"Operating System: {server['os']}")
print(f"CPU Usage: {server['cpu']}%")
print(f"Memory Usage: {server['memory']}%")
print(f"Disk Usage: {server['disk']}%")

if server["cpu"] > 80:
    print("High CPU usage")

if server["memory"] > 85:
    print("High Memory usage")

if server["disk"] > 90:
    print("High Disk usage")

if server["cpu"] > 80 or server["memory"] > 85 or server["disk"] > 90:
    print("Status: WARNING")
    warning += 1
else:
    print("Status: HEALTHY")
    healthy += 1

print("\n------ FINAL REPORT ------")
print("Total Servers: 1")
print(f"Healthy Servers: {healthy}")
print(f"Warning Servers: {warning}")
