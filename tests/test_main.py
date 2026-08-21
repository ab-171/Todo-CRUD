from folder.main import app
import requests
import pytest
from fastapi.testclient import TestClient

# ENDPOINT = "http://127.0.0.1:8000"

# # response = requests.get(ENDPOINT)

# # print(response)

# # data = response.json()

# # print(data)

# # status_code = response.status_code

# # print(status_code)

# def test_can_call_endpoint():
# 	response = requests.get(ENDPOINT)
# 	assert response.status_code == 200
	
# def test_can_create_tasks():
# 	payload = {
# 		"task_name":"This is me testing whether or not a user can create new tasks",
# 		"priority_level":4
# 	}
# 	headers = {
# 		"Authorization" : "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoiMDA5YzI0MmItZjdhNS00MWU5LWE0OWUtZjNhNDhhYjAyYjY3IiwiZXhwIjoxNzg3MDk5NDAwfQ.uxtSC5uEaYaNJ_HWzhKXPYWVpzGgsUNkWoY4XDFnAF8"
# 	}
# 	response = requests.post(ENDPOINT + "/tasks" , json=payload, headers = headers)

# 	assert response.status_code == 200, response.text
# 	data = response.json()
# 	print(data)

# def test_can_get_tasks():
# 	headers = {
# 		"Authorization" : "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoiMDA5YzI0MmItZjdhNS00MWU5LWE0OWUtZjNhNDhhYjAyYjY3IiwiZXhwIjoxNzg3MDk5NDAwfQ.uxtSC5uEaYaNJ_HWzhKXPYWVpzGgsUNkWoY4XDFnAF8 "
# 	}
# 	response = requests.get(ENDPOINT + "/get-tasks",headers = headers)
# 	assert response.status_code == 200, response.text
# 	data = response.json()
# 	print(data)

# def test_can_update_task():
# 	payload = {
# 		"task_name" : "using pytest to test the PATCH endpoint",
# 		"is_completed" : True
# 	}

# 	headers = {
# 		"Authorization" : "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoiMDA5YzI0MmItZjdhNS00MWU5LWE0OWUtZjNhNDhhYjAyYjY3IiwiZXhwIjoxNzg3MDk5NDAwfQ.uxtSC5uEaYaNJ_HWzhKXPYWVpzGgsUNkWoY4XDFnAF8 "
# 	}

# 	response = requests.patch(ENDPOINT + "/tasks/8" , json = payload, headers = headers)
# 	assert response.status_code == 200, response.text
# 	data = response.json()
# 	print(data)

@pytest.fixture
def db():
	db = SessionLocal()
	yield db
	db.close()


@pytest.fixture
def client():
	return TestClient(app)

def test_can_call_endpoint(client):
	response = client.get("/")
	assert response.status_code == 200