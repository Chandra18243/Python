import requests

url = "https://api.github.com/repos/kubernetes/kubernetes/pulls"

# Send a GET request to the GitHub API
response = requests.get(url)

# Convert the JSON response into a Python list of dictionaries
output = response.json()

# pull is a temporary variable that represents each pull request in the list
for pull in output:

    # Extract the login name from the nested user dictionary
    data = pull['user']['login']

    # Print the user's login name
    print(f"The user login ID is: {data}")
