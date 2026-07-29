from fastapi import APIRouter
from pydantic import BaseModel

from src.llm.client import structured_extract, simple_generate
from src.llm.schemas import EdgeCasesResult

router = APIRouter()


class EdgeCasesRequest(BaseModel):
    text: str
    code_context: str | None = None


SYSTEM_PROMPT = """You are a technical reviewer specialized in finding edge cases.
Read the technical documentation and identify missing edge cases.
Focus on: error handling, boundary conditions, null/empty inputs, network failures,
race conditions, security considerations, and performance implications.
Return a list of edge cases that should be documented but are missing."""


@router.post("/edge-cases")
async def edge_cases_endpoint(request: EdgeCasesRequest) -> EdgeCasesResult:
    user_msg = f"Documentation:\n{request.text}\n"
    if request.code_context:
        user_msg += f"\nCode context:\n{request.code_context}"

    result = await structured_extract(
        response_model=EdgeCasesResult,
        system_prompt=SYSTEM_PROMPT,
        user_message=user_msg,
    )
    return result
