from fastapi import APIRouter, Query
from pydantic import BaseModel

from src.doc.linter import lint_text
from src.llm.schemas import LintResult

router = APIRouter()


class LintRequest(BaseModel):
    text: str
    filePath: str | None = None
    language: str | None = None


@router.post("/lint")
async def lint_endpoint(
    request: LintRequest,
    use_ai: bool = Query(True, description="Enable AI-based lint rules"),
) -> LintResult:
    issues = await lint_text(request.text, use_ai=use_ai)
    return LintResult(issues=issues)
