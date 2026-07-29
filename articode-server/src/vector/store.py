import os
import uuid
import chromadb
from chromadb.config import Settings as ChromaSettings

from src.config import settings
from src.vector.embeddings import embed, embed_batch


_client = None  # type: ignore


def _get_client() -> chromadb.Client:
    global _client
    if _client is None:
        db_path = os.path.expanduser(settings.chroma_path)
        os.makedirs(db_path, exist_ok=True)
        chroma_settings = ChromaSettings(
            anonymized_telemetry=False,
            allow_reset=True,
        )
        _client = chromadb.PersistentClient(path=db_path, settings=chroma_settings)
    return _client


def _get_collection(name: str = "articode_docs"):
    client = _get_client()
    try:
        return client.get_collection(name)
    except Exception:
        return client.create_collection(name)


def _normalize_metadata(metadata: dict | None) -> dict | None:
    return metadata if metadata else None


def add_document(text: str, metadata: dict | None = None) -> str:
    collection = _get_collection()
    doc_id = str(uuid.uuid4())
    vector = embed(text)

    collection.add(
        embeddings=[vector],
        documents=[text],
        metadatas=[_normalize_metadata(metadata)],
        ids=[doc_id],
    )
    return doc_id


def add_documents(docs: list[str], metadatas: list[dict] | None = None) -> list[str]:
    collection = _get_collection()
    ids = [str(uuid.uuid4()) for _ in docs]
    vectors = embed_batch(docs)

    if metadatas is None:
        metadatas = [None for _ in docs]
    else:
        metadatas = [_normalize_metadata(m) for m in metadatas]

    collection.add(
        embeddings=vectors,
        documents=docs,
        metadatas=metadatas,
        ids=ids,
    )
    return ids


def search(query: str, n_results: int = 5) -> list[dict]:
    collection = _get_collection()
    vector = embed(query)

    results = collection.query(
        query_embeddings=[vector],
        n_results=n_results,
    )

    output = []
    if results["ids"] and results["ids"][0]:
        for i, doc_id in enumerate(results["ids"][0]):
            output.append({
                "id": doc_id,
                "document": results["documents"][0][i] if results["documents"] else "",
                "metadata": results["metadatas"][0][i] if results["metadatas"] else {},
                "distance": results["distances"][0][i] if results["distances"] else 0.0,
            })
    return output


def reset():
    client = _get_client()
    try:
        client.delete_collection("articode_docs")
    except Exception:
        pass


def count() -> int:
    collection = _get_collection()
    return collection.count()
