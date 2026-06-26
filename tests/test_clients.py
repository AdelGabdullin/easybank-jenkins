import allure
import pytest
import requests
from helpers.allure_helper import attach_json


@allure.epic("Student API")
@allure.feature("Clients")
@allure.suite("Clients API")
@allure.story("Get clients by status")
@allure.title("Get clients by status")
@allure.description("Check clients list filtered by status")
@pytest.mark.parametrize(
    "status",
    [
        "NEW",
        "PENDING_VERIFICATION",
        "ACTIVE",
        "SUSPENDED",
        "BLOCKED",
        "CLOSED",
        "ARCHIVED"
    ]
)
def test_get_clients_by_status(base_url, auth_headers, status):
    with allure.step(f"Send GET /students/clients with status={status}"):
        response = requests.get(
            f"{base_url}/students/clients",
            headers=auth_headers,
            params={"status": status}
        )
    with allure.step("Attach response body"):
        attach_json(response.json(), "Response body")
    with allure.step("Check status code is 200"):
        assert response.status_code == 200
    with allure.step("Check response body is list"):
        clients_json = response.json()
        assert isinstance(clients_json, list)
    with allure.step("Check client statuses"):
        for client in clients_json:
            assert client["status"] == status