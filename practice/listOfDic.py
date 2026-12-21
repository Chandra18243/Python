# Task: Search Multiple Servers in an Inventory Using Comma-Separated User Input
# and Display Server Name, Type, and Disk Size or a Server Not Found Message

import json

server_info = [
    {
        "name": "server1",
        "type": "vm",
        "size": "100G",
    },
    {
        "name": "server2",
        "type": "physical",
        "size": "500G",
    },
    {
        "name": "server3",
        "type": "vm",
        "size": "200G",
    },
    {
        "name": "server4",
        "type": "physical",
        "size": "1000G",
    },
    {
        "name": "server5",
        "type": "vm",
        "size": "300G",
    },
]


servers= input("Enter the server name seperated by commas: ").split(",")
for server in servers:
    for s in server_info:
        if s["name"] == server:
            print(f"Server Name: {s['name']}, Type: {s['type']}, Size: {s['size']}")
            break
    else:
         print("Server not found.")

#Test         
