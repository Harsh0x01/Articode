import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "model" in data
    assert "uptime" in data


def test_lint_rejects_empty():
    response = client.post("/lint?use_ai=false", json={"text": ""})
    assert response.status_code == 200
    data = response.json()
    assert "issues" in data


def test_lint_rule_based_passive_voice():
    text = "The API was called by the client."
    response = client.post("/lint?use_ai=false", json={"text": text})
    assert response.status_code == 200
    data = response.json()
    rule_ids = [i["rule"] for i in data["issues"]]
    assert "passive-voice" in rule_ids


def test_lint_rule_based_sentence_length():
    text = "This is " + ("word " * 50) + "end."
    response = client.post("/lint?use_ai=false", json={"text": text})
    assert response.status_code == 200
    data = response.json()
    rule_ids = [i["rule"] for i in data["issues"]]
    assert "sentence-length" in rule_ids


def test_lint_rule_based_structure():
    text = "# My Doc\nSome content here."
    response = client.post("/lint?use_ai=false", json={"text": text})
    assert response.status_code == 200
    data = response.json()
    rule_ids = [i["rule"] for i in data["issues"]]
    assert "structure" in rule_ids


@pytest.mark.asyncio
async def test_lint_ai_undefined_terms():
    from src.api.lint import lint_endpoint
    from src.api.lint import LintRequest

    request = LintRequest(text="The RAG system uses vector search.")
    result = await lint_endpoint(request, use_ai=True)
    rule_ids = [i.rule for i in result.issues]
    assert "undefined-terms" in rule_ids


@pytest.mark.asyncio
async def test_lint_ai_ambiguous_pronouns():
    from src.api.lint import lint_endpoint
    from src.api.lint import LintRequest

    text = "The function calls the database. This causes performance issues."
    request = LintRequest(text=text)
    result = await lint_endpoint(request, use_ai=True)
    rule_ids = [i.rule for i in result.issues]
    assert "ambiguous-pronouns" in rule_ids
