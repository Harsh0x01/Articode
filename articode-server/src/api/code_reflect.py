from fastapi import APIRouter
from pydantic import BaseModel

from src.llm.client import simple_generate

router = APIRouter()


class CodeReflectRequest(BaseModel):
    code: str
    language: str = "python"
    doc_type: str = "function"


class CodeReflectResult(BaseModel):
    documentation: str


SYSTEM_PROMPT = """You are a technical documentation generator.
Given a code snippet, generate clear, concise documentation.
Focus on: what the code does, parameters, return values, and side effects.
Use the specified doc type format (function, class, module, API)."""


@router.post("/code-reflect")
async def code_reflect_endpoint(request: CodeReflectRequest) -> CodeReflectResult:
    prompt = f"Generate {request.doc_type} documentation for this {request.language} code:\n\n```{request.language}\n{request.code}\n```"
    documentation = await simple_generate(SYSTEM_PROMPT, prompt)
    return CodeReflectResult(documentation=documentation.strip())
