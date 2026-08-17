import requests

ENDPOINT = "http://127.0.0.1:8000/tasks"

response = requests.get(ENDPOINT)

print(response)