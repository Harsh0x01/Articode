from src.templates.engine import render, available_templates


def test_available_templates():
    templates = available_templates()
    assert len(templates) > 0
    assert any("README" in t for t in templates)


def test_render_readme():
    result = render("README.md.j2", {"context": {"project": "Test Project", "description": "A test"}})
    assert "# Test Project" in result
    assert "A test" in result


def test_render_rfc():
    result = render("RFC.md.j2", {"context": {"title": "My RFC", "author": "Alice"}})
    assert "# RFC: My RFC" in result
    assert "Alice" in result


def test_render_design_doc():
    result = render("DesignDoc.md.j2", {"context": {"title": "Design"}})
    assert "# Design Doc: Design" in result


def test_render_api_doc():
    result = render("APIDoc.md.j2", {"context": {"api_name": "My API"}})
    assert "# My API Documentation" in result
