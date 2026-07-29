from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from src.vector.store import add_document, add_documents, search, reset, count

router = APIRouter(prefix="/vector", tags=["vector"])


class AddDocumentRequest(BaseModel):
    text: str
    metadata: dict | None = None


class AddDocumentResponse(BaseModel):
    id: str


class AddDocumentsRequest(BaseModel):
    docs: list[str]
    metadatas: list[dict] | None = None


class AddDocumentsResponse(BaseModel):
    ids: list[str]


class SearchRequest(BaseModel):
    query: str
    n_results: int = 5


class SearchResult(BaseModel):
    id: str
    document: str
    metadata: dict
    distance: float


class SearchResponse(BaseModel):
    results: list[SearchResult]


class CountResponse(BaseModel):
    count: int


@router.post("/add", response_model=AddDocumentResponse)
def api_add_document(req: AddDocumentRequest):
    doc_id = add_document(req.text, req.metadata)
    return AddDocumentResponse(id=doc_id)


@router.post("/add-batch", response_model=AddDocumentsResponse)
def api_add_documents(req: AddDocumentsRequest):
    ids = add_documents(req.docs, req.metadatas)
    return AddDocumentsResponse(ids=ids)


@router.post("/search", response_model=SearchResponse)
def api_search(req: SearchRequest):
    results = search(req.query, req.n_results)
    return SearchResponse(results=[SearchResult(**r) for r in results])


@router.post("/reset")
def api_reset():
    reset()
    return {"ok": True}


@router.get("/count", response_model=CountResponse)
def api_count():
    return CountResponse(count=count())
