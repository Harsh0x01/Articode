from src.doc.rag_context import format_rag_context
from src.vector.store import add_document, reset


def test_rag_context_empty_when_no_docs():
    reset()
    context = format_rag_context("test query")
    assert context == ""


def test_rag_context_returns_results():
    reset()
    add_document("The system uses vector search for retrieval.", {"source": "docs"})
    add_document("Passive voice should be avoided in writing.", {"source": "lint-rules"})

    context = format_rag_context("vector search")
    assert "vector search" in context or "Relevant context" in context
    assert context != ""
