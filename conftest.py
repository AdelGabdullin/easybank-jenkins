import pytest
import requests
import time

@pytest.fixture(scope="session")
def base_url():
    return "https://api.bank.easyitlab.tech"

@pytest.fixture
def auth_headers():
    access_token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJlNjg3MmRhOS05MTk0LTQyYzUtYWM2NS02ZjdiZmE1MjYyNDMiLCJ1c2VyX2lkIjoiZTY4NzJkYTktOTE5NC00MmM1LWFjNjUtNmY3YmZhNTI2MjQzIiwic3lzdGVtX3JvbGUiOiJTVFVERU5UIiwiYnVzaW5lc3Nfcm9sZSI6IkNMSUVOVCIsInBlcm1pc3Npb25zIjpbImNsaWVudDphY2NvdW50czpyZWFkIiwiY2xpZW50OnRyYW5zZmVyczpjcmVhdGUiLCJjbGllbnQ6dGlja2V0czpjcmVhdGUiXSwic2Vzc2lvbl9pZCI6IjFiZjUxMjkwNzllZTQxMjk5Y2YxZTAxZDdiZTNhNjA1IiwiaWF0IjoxNzgxMTAwNzM3LCJleHAiOjE3ODExMDE2MzcsInR5cGUiOiJhY2Nlc3MifQ.6nIe13GUhellrXCOlgc3uBz_zjDLoZbXQ3XbEEbh6z8"
    return {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

@pytest.fixture
def created_employee(base_url, auth_headers):
    email = f"employee_{int(time.time())}@demobank.local"
    payload = {
        "email": email,
        "full_name": "Иван Петров",
        "password": "employee123"
    }
    response = requests.post(
        f"{base_url}/students/employees",
        headers=auth_headers,
        json=payload
    )
    assert response.status_code == 200
    return response.json()