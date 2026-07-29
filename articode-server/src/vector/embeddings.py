from sentence_transformers import SentenceTransformer


_MODEL: SentenceTransformer | None = None


def get_model() -> SentenceTransformer:
    global _MODEL
    if _MODEL is None:
        _MODEL = SentenceTransformer("all-MiniLM-L6-v2")
    return _MODEL


def embed(text: str) -> list[float]:
    model = get_model()
    result = model.encode(text)
    return result.tolist()


def embed_batch(texts: list[str]) -> list[list[float]]:
    model = get_model()
    results = model.encode(texts)
    return [r.tolist() for r in results]
