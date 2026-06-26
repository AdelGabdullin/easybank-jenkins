import allure
import pytest
import requests
from helpers.allure_helper import attach_json
from unittest.mock import Mock

def test_sum_two_numbers():
    result = 2 + 3
    assert result == 5


@allure.epic("Student API")
@allure.feature("Dashboard")
@allure.suite("Dashboard API")
@allure.story("Get dashboard")
@allure.title("Get student dashboard")
@allure.description("Check student dashboard structure")
@pytest.mark.smoke
@pytest.mark.api
def test_get_dashboard_success(base_url, auth_headers):
    with allure.step("Send GET /students/dashboard"):
        response = requests.get(
            f"{base_url}/students/dashboard",
            headers=auth_headers
        )
    with allure.step("Attach response body"):
        attach_json(response.json(), "Response body")
    with allure.step("Check status code is 200"):
        assert response.status_code == 200
    with allure.step("Check dashboard required fields"):
        dashboard_json = response.json()
        assert "employees_total" in dashboard_json
        assert "clients_total" in dashboard_json
        assert "accounts_total" in dashboard_json
        assert "tickets_total" in dashboard_json

# ===== Lesson 22. Mock and monkeypatch =====

import requests
import allure
class FakeDashboardResponse:
    status_code = 200
    def json(self):
        return {
        "employees_total": 2,
        "employees_active": 2,
        "employees_blocked": 0,
        "clients_total": 4,
        "accounts_total": 6,
        "tickets_total": 3,
        "transfers_total": 5,
        "series": []
}
@allure.feature("Dashboard")
@allure.story("Mock and monkeypatch")
@allure.title("Get dashboard with stub")
def test_get_dashboard_with_stub(monkeypatch, base_url, auth_headers):
    def fake_get(url, headers):
        return FakeDashboardResponse()
    monkeypatch.setattr(requests, "get", fake_get)
    with allure.step("Send GET /students/dashboard"):
        response = requests.get(
    f"{base_url}/students/dashboard",
headers=auth_headers
)
    with allure.step("Check status code"):
        assert response.status_code == 200
    with allure.step("Check response body"):
        response_json = response.json()
    assert response_json["employees_total"] == 2
    assert response_json["clients_total"] == 4
    assert response_json["accounts_total"] == 6

@allure.feature("Dashboard")
@allure.story("Mock and monkeypatch")
@allure.title("Get dashboard with Mock")
def test_get_dashboard_with_mock(monkeypatch, base_url, auth_headers):
    fake_response = Mock()
    fake_response.status_code = 200
    fake_response.json.return_value = {
        "employees_total": 2,
        "employees_active": 2,
        "employees_blocked": 0,
        "clients_total": 4,
        "accounts_total": 6,
        "tickets_total": 3,
        "transfers_total": 5,
        "series": []
    }
    requests_get_mock = Mock(return_value=fake_response)
    monkeypatch.setattr(requests, "get", requests_get_mock)
    with allure.step("Send GET /students/dashboard"):
        response = requests.get(
            f"{base_url}/students/dashboard",
            headers=auth_headers
        )
    with allure.step("Check status code"):
        assert response.status_code == 200
    with allure.step("Check response body"):
        response_json = response.json()
        assert response_json["employees_total"] == 2
        assert response_json["clients_total"] == 4
    with allure.step("Check requests.get was called once with correct arguments"):
        requests_get_mock.assert_called_once_with(
            f"{base_url}/students/dashboard",
            headers=auth_headers
        )
    with allure.step("Check json was called once"):
        fake_response.json.assert_called_once()

@allure.feature("Dashboard")
@allure.story("Mock and monkeypatch")
@allure.title("Dashboard request failed")
def test_get_dashboard_request_failed(monkeypatch, base_url, auth_headers):
    requests_get_mock = Mock(
        side_effect=requests.ConnectionError("Service unavailable")
    )
    monkeypatch.setattr(requests, "get", requests_get_mock)
    with pytest.raises(requests.ConnectionError):
        requests.get(
            f"{base_url}/students/dashboard",
            headers=auth_headers
        )
    requests_get_mock.assert_called_once_with(
        f"{base_url}/students/dashboard",
        headers=auth_headers
    )