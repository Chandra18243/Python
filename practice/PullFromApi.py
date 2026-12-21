# Task: Fetch GitHub Pull Request Authors' Usernames and User IDs Using REST API

import json
import requests

# GitHub API URL to fetch Kubernetes pull requests
url = "https://api.github.com/repos/kubernetes/kubernetes/pulls"

# Send a GET request to the GitHub API
response = requests.get(url)

# Convert the JSON response into a Python list of dictionaries
output = response.json()

# Below lines display the complete output in JSON format with indentation
# data = json.dumps(output, indent=3)
# print(data)

# user represents each pull request in the list
for user in output:

    # Extract the username and user ID from the nested user dictionary
    data = f"username: {user['user']['login']} - user-id: {user['user']['id']}"

    # Print the extracted user details
    print(data)
