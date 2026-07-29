import pytest
from src.vector.store import add_document, add_documents, search, reset, count
from src.vector.embeddings import embed


@pytest.fixture(autouse=True)
def cleanup():
    reset()
    yield
    reset()


def test_embed_returns_vector():
    vec = embed("test text")
    assert isinstance(vec, list)
    assert len(vec) > 0
    assert all(isinstance(v, float) for v in vec)


def test_add_and_count():
    doc_id = add_document("Hello world", {"source": "test"})
    assert doc_id
    assert count() == 1


def test_add_multiple():
    ids = add_documents(["Doc A", "Doc B", "Doc C"])
    assert len(ids) == 3
    assert count() == 3


def test_search_returns_results():
    add_document("The RAG system uses vector search for retrieval.")
    add_document("Passive voice should be avoided in technical writing.")
    results = search("vector search", n_results=2)
    assert len(results) > 0
    assert "document" in results[0]
    assert "distance" in results[0]


def test_search_with_metadata():
    add_document("Installation instructions", {"type": "readme", "file": "README.md"})
    results = search("installation", n_results=1)
    assert results[0]["metadata"].get("type") == "readme"


def test_reset():
    add_document("Some text")
    assert count() > 0
    reset()
    assert count() == 0
