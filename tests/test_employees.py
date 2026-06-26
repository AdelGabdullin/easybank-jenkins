import time
import allure
import pytest
import requests
from helpers.allure_helper import attach_json
from unittest.mock import Mock


@allure.epic("Student API")
@allure.feature("Employees")
@allure.suite("Employees API")
@allure.story("Get employees")
@allure.title("Get employees list")
@allure.description("Check list of employees")
@pytest.mark.regression
@pytest.mark.api
def test_get_employees_success(base_url, auth_headers):
    with allure.step("Send GET /students/employees"):
        response = requests.get(
            f"{base_url}/students/employees",
            headers=auth_headers
        )
    with allure.step("Attach response body"):
        attach_json(response.json(), "Response body")
    with allure.step("Check status code is 200"):
        assert response.status_code == 200
    with allure.step("Check response body is list"):
        employees_json = response.json()
        assert isinstance(employees_json, list)


@allure.epic("Student API")
@allure.feature("Employees")
@allure.suite("Employees API")
@allure.story("Create employee")
@allure.title("Create employee")
@allure.description("Check employee creation")
def test_create_employee_success(base_url, auth_headers):
    email = f"employee_{int(time.time())}@demobank.local"
    payload = {
        "email": email,
        "full_name": "Иван Петров",
        "password": "employee123"
    }
    with allure.step("Send POST /students/employees"):
        response = requests.post(
            f"{base_url}/students/employees",
            headers=auth_headers,
            json=payload
        )
    with allure.step("Attach request body"):
        attach_json(payload, "Request body")
    with allure.step("Attach response body"):
        attach_json(response.json(), "Response body")
    with allure.step("Check status code is 200"):
        assert response.status_code == 200
    with allure.step("Check created employee fields"):
        employee_json = response.json()
        assert employee_json["email"] == email
        assert employee_json["full_name"] == "Иван Петров"
        assert employee_json["is_active"] is True
        assert employee_json["is_blocked"] is False


@allure.epic("Student API")
@allure.feature("Employees")
@allure.suite("Employees API")
@allure.story("Get employee by ID")
@allure.title("Get created employee")
@allure.description("Check created employee by ID")
def test_get_created_employee(base_url, auth_headers, created_employee):
    employee_id = created_employee["id"]
    with allure.step("Send GET /students/employees/{employee_id}"):
        response = requests.get(
            f"{base_url}/students/employees/{employee_id}",
            headers=auth_headers
        )
    with allure.step("Attach response body"):
        attach_json(response.json(), "Response body")
    with allure.step("Check status code is 200"):
        assert response.status_code == 200
    with allure.step("Check employee fields"):
        employee_json = response.json()
        assert employee_json["id"] == employee_id
        assert employee_json["email"] == created_employee["email"]
        assert employee_json["full_name"] == created_employee["full_name"]

@allure.feature("Employees")
@allure.story("Mock and monkeypatch")
@allure.title("Create employee with Mock")
def test_create_employee_with_mock(monkeypatch, base_url, auth_headers):
    payload = {
        "email": "employee.demo@demobank.local",
        "full_name": "Иван Петров",
        "password": "employee123"
    }

    fake_response = Mock()
    fake_response.status_code = 200
    fake_response.json.return_value = {
        "id": "st-0101",
        "uuid": "11111111-1111-1111-1111-111111111111",
        "email": "employee.demo@demobank.local",
        "username": "employee.demo@demobank.local",
        "full_name": "Иван Петров",
        "first_name": "Иван",
        "last_name": "Петров",
        "status": "ACTIVE",
        "is_active": True,
        "is_blocked": False,
        "clients_count": 0,
        "tickets_count": 0
    }

    requests_post_mock = Mock(return_value=fake_response)
    monkeypatch.setattr(requests, "post", requests_post_mock)

    with allure.step("Send POST /students/employees"):
        response = requests.post(
            f"{base_url}/students/employees",
            headers=auth_headers,
            json=payload
        )
    with allure.step("Check status code"):
        assert response.status_code == 200
    with allure.step("Check response body"):
        response_json = response.json()
        assert response_json["email"] == payload["email"]
        assert response_json["full_name"] == payload["full_name"]
        assert response_json["is_active"] is True
    with allure.step("Check requests.post was called once with correct arguments"):
        requests_post_mock.assert_called_once_with(
            f"{base_url}/students/employees",
            headers=auth_headers,
            json=payload
        )
    with allure.step("Check json was called once"):
        fake_response.json.assert_called_once()

@allure.feature("Employees")
@allure.story("Mock and monkeypatch")
@allure.title("Get employees list with Mock")
def test_get_employees_with_mock(monkeypatch, base_url, auth_headers):
    fake_response = Mock()
    fake_response.status_code = 200
    fake_response.json.return_value = [{
        "id": "st-0101",
        "uuid": "11111111-1111-1111-1111-111111111111",
        "email": "employee.demo@demobank.local",
        "username": "employee.demo@demobank.local",
        "full_name": "Иван Петров",
        "first_name": "Иван",
        "last_name": "Петров",
        "status": "ACTIVE",
        "is_active": True,
        "is_blocked": False,
        "clients_count": 0,
        "tickets_count": 0
    }]
    requests_get_mock = Mock(return_value=fake_response)
    monkeypatch.setattr(requests, "get", requests_get_mock)
    with allure.step("Send GET /students/employees"):
        response = requests.get(
            f"{base_url}/students/employees",
            headers=auth_headers
        )
    with allure.step("Check status code"):
        assert response.status_code == 200
    with allure.step("Check response body"):
        response_json = response.json()
        assert isinstance(response_json, list)
        assert response_json[0]["email"] == "employee.demo@demobank.local"
    with allure.step("Check requests.get was called once with correct arguments"):
        requests_get_mock.assert_called_once_with(
            f"{base_url}/students/employees",
            headers=auth_headers,
        )
    with allure.step("Check json was called once"):
        fake_response.json.assert_called_once()