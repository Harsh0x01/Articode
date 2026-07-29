import pytest
from unittest.mock import AsyncMock, patch

from src.llm.schemas import LintResult, LintIssue, Severity, Rule, FixSuggestion


class TestSchemas:
    def test_lint_issue_minimal(self):
        issue = LintIssue(line=1, column=0, message="Test", severity=Severity.warning, rule=Rule.passive_voice)
        assert issue.line == 1
        assert issue.severity == Severity.warning
        assert issue.rule == Rule.passive_voice
        assert issue.fix is None

    def test_lint_issue_with_fix(self):
        issue = LintIssue(
            line=5,
            column=2,
            message="Passive voice",
            severity=Severity.warning,
            rule=Rule.passive_voice,
            fix=FixSuggestion(suggestion="Use active voice", replacement="The API calls"),
        )
        assert issue.fix is not None
        assert issue.fix.suggestion == "Use active voice"
        assert issue.fix.replacement == "The API calls"

    def test_lint_result(self):
        result = LintResult(issues=[])
        assert result.issues == []

        issue = LintIssue(line=1, column=0, message="Test", severity=Severity.hint, rule=Rule.sentence_length)
        result = LintResult(issues=[issue])
        assert len(result.issues) == 1

    def test_all_severity_values(self):
        for s in Severity:
            assert s.value in ("error", "warning", "hint")

    def test_all_rule_values(self):
        expected = {
            "undefined-terms", "passive-voice", "ambiguous-pronouns",
            "sentence-length", "missing-examples", "code-accuracy",
            "tone-consistency", "missing-edge-cases", "structure",
            "undefined-variables",
        }
        actual = {r.value for r in Rule}
        assert actual == expected


@pytest.mark.asyncio
async def test_structured_extract_calls_llm():
    from src.llm.client import structured_extract

    mock_result = LintResult(issues=[
        LintIssue(line=1, column=0, message="Undefined term 'RAG'", severity=Severity.error, rule=Rule.undefined_terms),
    ])

    with patch("src.llm.client._get_client") as mock_get_client:
        mock_client = AsyncMock()
        mock_create = AsyncMock(return_value=mock_result)
        mock_client.chat.completions.create = mock_create
        mock_get_client.return_value = mock_client

        result = await structured_extract(
            response_model=LintResult,
            system_prompt="Analyze text",
            user_message="The RAG system",
        )

        assert isinstance(result, LintResult)
        assert len(result.issues) == 1
        assert result.issues[0].rule == Rule.undefined_terms
        mock_create.assert_awaited_once()


@pytest.mark.asyncio
async def test_simple_generate_calls_llm():
    from src.llm.client import simple_generate

    with patch("src.llm.client.acompletion") as mock_acompletion:
        mock_acompletion.return_value.choices = [
            type("obj", (object,), {"message": type("obj", (object,), {"content": "Hello world"})()})()
        ]

        result = await simple_generate("Be helpful", "Say hello")
        assert result == "Hello world"
        mock_acompletion.assert_awaited_once()


@pytest.mark.asyncio
async def test_live_lint_with_ollama():
    text = """\
The RAG system uses vector search to find relevant documents.

The API was called by the client to process the request.
"""
    from src.llm.client import structured_extract

    result = await structured_extract(
        response_model=LintResult,
        system_prompt="Analyze the text for technical writing issues. "
        "Check for undefined terms like 'RAG' and passive voice.",
        user_message=text,
    )
    assert isinstance(result, LintResult)
    assert len(result.issues) > 0

    issues_str = "\n".join(f"  [{i.severity.value}] line {i.line}: {i.message} ({i.rule.value})" for i in result.issues)
    print(f"\nFound {len(result.issues)} issues:\n{issues_str}")
