# Task: Check Server CPU and Disk Health Using Command-Line Usage Values
# and Environment Variable Thresholds, and Display Results in JSON Format

import os
import sys
import json


def get_server_metrics(cpu_usage, disk_usage):
    Server_name = os.getenv("SERVER_NAME", "UNKNOWN")
    cpu_threshold = int(os.getenv("CPU_THRESHOLD", 80))
    disk_threshold = int(os.getenv("DISK_THRESHOLD", 90))

    # Check CPU status
    if cpu_usage > cpu_threshold:
        cpu_status = "NORMAL"
    else:
        cpu_status = "WARNING"

    # Check Disk status
    if disk_usage > disk_threshold:
        disk_status = "NORMAL"
    else:
        disk_status = "WARNING"

    # Store server information
    Server_metrics = {
        "server_name": Server_name,
        "cpu_usage": cpu_usage,
        "disk_usage": disk_usage,
        "cpu_threshold": cpu_threshold,
        "disk_threshold": disk_threshold,
        "cpu_status": cpu_status,
        "disk_status": disk_status
    }

    return Server_metrics


cpu_usage = int(sys.argv[1])
disk_usage = int(sys.argv[2])

metrics = get_server_metrics(cpu_usage, disk_usage)
print(json.dumps(metrics, indent=4))
