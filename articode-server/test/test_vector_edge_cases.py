import pytest
from src.vector.store import add_document, search, reset, count
from src.vector.embeddings import embed


@pytest.fixture(autouse=True)
def cleanup():
    reset()
    yield
    reset()


def test_search_empty_store():
    results = search("anything", n_results=5)
    assert results == []


def test_search_more_than_available():
    add_document("Only one doc here")
    results = search("doc", n_results=10)
    assert len(results) == 1


def test_add_document_empty_text():
    doc_id = add_document("", {"source": "empty"})
    assert doc_id
    assert count() == 1
    results = search("", n_results=5)
    assert len(results) == 1


def test_add_document_no_metadata():
    doc_id = add_document("Text without metadata")
    assert doc_id
    results = search("metadata", n_results=5)
    assert len(results) == 1


def test_embed_empty_string():
    vec = embed("")
    assert isinstance(vec, list)
    assert len(vec) > 0


def test_embed_long_text():
    long_text = "word " * 1000
    vec = embed(long_text)
    assert isinstance(vec, list)
    assert len(vec) > 0


def test_multiple_reset():
    add_document("Doc A")
    assert count() == 1
    reset()
    assert count() == 0
    add_document("Doc B")
    assert count() == 1
    reset()
    assert count() == 0
