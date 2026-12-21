import json
import requests

url = "https://api.github.com/repos/kubernetes/kubernetes/pulls"

response = requests.get(url)

output = response.json()

for user in output:
    data = f"username: {user['user']['login']} - user-id: {user['user']['id']}"
    print(data)

