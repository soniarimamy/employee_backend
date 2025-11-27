from app.main import *
from fastapi.testclient import TestClient

client = TestClient(app)


def test_get_employee_main():
    response = client.get("/")
    assert response.status_code == 200
    assert len(response.json()) >= 1

