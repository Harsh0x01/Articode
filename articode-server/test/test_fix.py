import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_fix_with_replacement():
    issue = {
        "line": 1,
        "column": 0,
        "message": "Passive voice",
        "severity": "warning",
        "rule": "passive-voice",
        "fix": {
            "suggestion": "Use active voice",
            "replacement": "The API calls",
        },
    }
    response = client.post("/fix", json={"text": "The API was called by the client.", "issue": issue})
    assert response.status_code == 200
    data = response.json()
    assert "fixed_text" in data
    assert "explanation" in data


def test_fix_without_replacement_falls_back():
    issue = {
        "line": 1,
        "column": 0,
        "message": "Sentence too long",
        "severity": "hint",
        "rule": "sentence-length",
    }
    response = client.post("/fix", json={"text": "This is " + ("word " * 50) + "end.", "issue": issue})
    assert response.status_code == 200
    data = response.json()
    assert "fixed_text" in data


@pytest.mark.asyncio
async def test_fix_passive_voice_rule_based():
    from src.api.fix import fix_endpoint, FixRequest
    from src.llm.schemas import LintIssue, Severity, Rule

    issue = LintIssue(line=1, column=4, message="Passive voice", severity=Severity.warning, rule=Rule.passive_voice)
    request = FixRequest(text="The API was called by the client.", issue=issue)
    result = await fix_endpoint(request)
    assert "called" in result.fixed_text
    assert "was" not in result.fixed_text
