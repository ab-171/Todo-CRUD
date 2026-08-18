from folder.main import app
import requests

ENDPOINT = "http://127.0.0.1:8000"

# response = requests.get(ENDPOINT)

# print(response)

# data = response.json()

# print(data)

# status_code = response.status_code

# print(status_code)

def test_can_call_endpoint():
	response = requests.get(ENDPOINT)
	assert response.status_code == 200
	
def test_can_create_tasks():
	payload = {
		"task_name":"This is me testing whether or not a user can create new tasks",
		"priority_level":4
	}
	headers = {
		"Authorization" : "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoiMDA5YzI0MmItZjdhNS00MWU5LWE0OWUtZjNhNDhhYjAyYjY3IiwiZXhwIjoxNzg3MDk5NDAwfQ.uxtSC5uEaYaNJ_HWzhKXPYWVpzGgsUNkWoY4XDFnAF8"
	}
	response = requests.post(ENDPOINT + "/tasks" , json=payload, headers = headers)

	assert response.status_code == 200, response.text
	data = response.json()
	print(data)
