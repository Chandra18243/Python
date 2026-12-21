# Task: Update a Specific Configuration Parameter in a Linux Configuration
# File Using Python File Handling and User Input

def update_server_config(file_path, key, value):
    with open(file_path, "r") as file:
        lines = file.readlines()

    with open(file_path, "w") as file:
        for line in lines:
            if line.startswith(key + "="):
                file.write(f"{key}={value}\n")
            else:
                file.write(line)


file_path = input("Enter conf file to update: ")
key = input("Enter key to update: ")
value = int(input("Enter value of key to update: "))

update_server_config(file_path, key, value)



#ex: output:
#Enter conf file to update: server.conf
#Enter key to update: CPU_THRESHOLD
#Enter value of key to update: 100
