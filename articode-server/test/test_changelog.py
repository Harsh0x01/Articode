from src.doc.changelog import _classify_commit, _format_changelog


def test_classify_feat():
    assert _classify_commit("feat: add lint") == "feature"


def test_classify_fix():
    assert _classify_commit("fix: crash bug") == "fix"


def test_classify_docs():
    assert _classify_commit("docs: update readme") == "documentation"


def test_classify_unknown():
    assert _classify_commit("random commit") == "other"


def test_format_changelog_empty():
    result = _format_changelog([])
    assert "No changes" in result


def test_format_changelog_with_entries():
    entries = [
        {"type": "feature", "message": "add lint", "hash": "abc1234"},
        {"type": "fix", "message": "fix crash", "hash": "def5678"},
        {"type": "feature", "message": "add templates", "hash": "ghi9012"},
    ]
    result = _format_changelog(entries)
    assert "### Feature" in result
    assert "add lint" in result
    assert "### Fix" in result
    assert "fix crash" in result
