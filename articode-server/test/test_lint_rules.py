from src.doc.rules import (
    passive_voice,
    sentence_length,
    structure,
)
from src.doc.severity import from_string
from src.llm.schemas import Severity, Rule


def test_passive_voice_detects():
    issues = passive_voice.check("The API was called by the client.")
    assert len(issues) == 1
    assert issues[0].rule == Rule("passive-voice")
    assert issues[0].severity == Severity.warning


def test_passive_voice_multi_match():
    issues = passive_voice.check("It is shown that the method is used. It was done.")
    assert len(issues) == 3


def test_passive_voice_clean():
    issues = passive_voice.check("The client calls the API directly.")
    assert len(issues) == 0


def test_passive_voice_multiline():
    issues = passive_voice.check("Line one.\nThe API was called.\nLine three.")
    assert len(issues) == 1
    assert issues[0].line == 2


def test_sentence_length_detects():
    long = "word " * 45
    issues = sentence_length.check(long.strip())
    assert len(issues) == 1
    assert issues[0].rule == Rule("sentence-length")
    assert issues[0].severity == Severity.hint


def test_sentence_length_short():
    issues = sentence_length.check("Short sentence.")
    assert len(issues) == 0


def test_sentence_length_edge():
    words = " ".join(["word"] * 40) + "."
    issues = sentence_length.check(words)
    assert len(issues) == 0


def test_sentence_length_multiple_sentences():
    text = "Short. " + "long " * 45 + ". Fine."
    issues = sentence_length.check(text)
    assert len(issues) >= 1


def test_structure_readme_missing_sections():
    issues = structure.check("# My Project\nSome text here.")
    assert len(issues) > 0
    assert all(i.rule == Rule("structure") for i in issues)
    assert all(i.severity == Severity.error for i in issues)


def test_structure_readme_complete():
    text = "# Project\n## Overview\n## Installation\n## Usage\n## API\n## Contributing"
    issues = structure.check(text)
    assert len(issues) == 0


def test_structure_rfc_detection():
    text = "# RFC\n## Motivation\n## Proposal\n## Design\n## Alternatives\n## Drawbacks"
    issues = structure.check(text)
    assert len(issues) == 0


def test_structure_empty():
    issues = structure.check("")
    assert len(issues) > 0


def test_severity_from_string_valid():
    assert from_string("error") == Severity.error
    assert from_string("warning") == Severity.warning
    assert from_string("hint") == Severity.hint


def test_severity_from_string_invalid():
    assert from_string("invalid") == Severity.warning
    assert from_string("") == Severity.warning


def test_severity_from_string_case_insensitive():
    assert from_string("ERROR") == Severity.error
    assert from_string("Warning") == Severity.warning
