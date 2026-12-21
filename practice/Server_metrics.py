# Task: Monitor Local Server CPU and Disk Usage Using Command-Line Thresholds
# and Display Health Status in JSON Format

import os
import sys
import json
import psutil
import socket


# Function to collect server metrics and check threshold limits
def get_server_metrics(cpu_threshold, disk_threshold):

    # Collect CPU usage, root filesystem usage and hostname
    cpu_usage = psutil.cpu_percent(interval=1)
    disk_usage = psutil.disk_usage("/").percent
    server_name = socket.gethostname()

    # Check CPU status
    if cpu_usage > cpu_threshold:
        cpu_status = "WARNING"
    else:
        cpu_status = "NORMAL"

    # Check Disk status
    if disk_usage > disk_threshold:
        disk_status = "WARNING"
    else:
        disk_status = "NORMAL"

    # Store server information in a dictionary
    Server_metrics = {
        "server_name": server_name,
        "cpu_usage": cpu_usage,
        "disk_usage": disk_usage,
        "cpu_threshold": cpu_threshold,
        "disk_threshold": disk_threshold,
        "cpu_status": cpu_status,
        "disk_status": disk_status
    }

    # Return collected server metrics
    return Server_metrics


# Validate the number of command-line arguments
if len(sys.argv) != 3:
    print("Usage: python server_monitor.py CPU_THRESHOLD DISK_THRESHOLD")
    sys.exit(1)

# Read CPU and Disk thresholds from command-line arguments
cpu_threshold = int(sys.argv[1])
disk_threshold = int(sys.argv[2])

# Call the function with user-defined thresholds
metrics = get_server_metrics(cpu_threshold, disk_threshold)

# Display server metrics in JSON format with indentation
print(json.dumps(metrics, indent=4))
