from src.vector.store import search


def format_rag_context(text: str, max_items: int = 3) -> str:
    results = search(text, n_results=max_items)
    if not results:
        return ""

    lines = ["Relevant context from similar documents:"]
    for r in results:
        doc = r["document"][:300]
        meta = r["metadata"] or {}
        source = meta.get("source", "unknown")
        lines.append(f"- [{source}] {doc}")

    return "\n".join(lines)
