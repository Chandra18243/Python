import json
import requests

url = "https://api.github.com/repos/kubernetes/kubernetes/pulls"

response = requests.get(url)

output = response.json()

#below line is to get complete output in json format with indentation
#data = json.dumps(output, indent=3) 
#print(data)


for user in output:
    data = f"username: {user['user']['login']} - user-id: {user['user']['id']}"
    print(data)

