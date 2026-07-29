from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from src.doc.changelog import generate

router = APIRouter()


class ChangelogRequest(BaseModel):
    repo_path: str
    from_tag: str | None = None
    to_tag: str | None = None


class ChangelogEntry(BaseModel):
    type: str
    message: str
    hash: str
    author: str | None = None
    date: str | None = None


class ChangelogResult(BaseModel):
    changelog: str
    entries: list[ChangelogEntry]


@router.post("/changelog")
async def changelog_endpoint(request: ChangelogRequest) -> ChangelogResult:
    try:
        result = generate(request.repo_path, request.from_tag, request.to_tag)
        return ChangelogResult(
            changelog=result["changelog"],
            entries=[ChangelogEntry(**e) for e in result["entries"]],
        )
    except Exception as e:
        raise HTTPException(400, str(e))
