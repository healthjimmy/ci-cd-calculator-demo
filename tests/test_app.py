import pytest

from app import app


@pytest.fixture()
def client():
    app.config.update(TESTING=True)

    with app.test_client() as test_client:
        yield test_client


def test_index(client):
    response = client.get("/")

    assert response.status_code == 200

    data = response.get_json()
    assert data["name"] == "ci-cd-calculator-demo"
    assert data["version"] == "1.0.0"
    assert data["status"] == "running"


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "healthy"}


def test_add_success(client):
    response = client.get("/api/add?a=10&b=5")

    assert response.status_code == 200

    data = response.get_json()
    assert data["operation"] == "add"
    assert data["result"] == 15


def test_add_with_invalid_parameter(client):
    response = client.get("/api/add?a=abc&b=5")

    assert response.status_code == 400
    assert "必须是数字" in response.get_json()["error"]


def test_add_with_missing_parameter(client):
    response = client.get("/api/add?a=10")

    assert response.status_code == 400
    assert "缺少参数" in response.get_json()["error"]


def test_divide_success(client):
    response = client.get("/api/divide?a=10&b=5")

    assert response.status_code == 200
    assert response.get_json()["result"] == 2


def test_divide_by_zero(client):
    response = client.get("/api/divide?a=10&b=0")

    assert response.status_code == 400
    assert response.get_json()["error"] == "除数不能为0"