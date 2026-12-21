# Task: Create a Reusable Function Using psutil to Collect Local Server CPU,
# Memory, and Disk Usage Percentages and Return Them as a Python Dictionary

import psutil
import json

def full_system_info():

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent

    system_info = {
        "cpu" : cpu,
        "memory" : memory,
        "disk" : disk
    }

    return system_info
