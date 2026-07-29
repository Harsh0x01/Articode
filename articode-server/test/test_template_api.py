from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_template_readme():
    response = client.post("/template", json={"template_type": "README", "context": {"project": "Test"}})
    assert response.status_code == 200
    data = response.json()
    assert "Test" in data["template"]
    assert data["template_type"] == "README"


def test_template_not_found():
    response = client.post("/template", json={"template_type": "Unknown", "context": {}})
    assert response.status_code == 404
