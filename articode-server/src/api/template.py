from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from src.templates.engine import render, available_templates

router = APIRouter()


class TemplateRequest(BaseModel):
    template_type: str
    context: dict = {}


class TemplateResult(BaseModel):
    template: str
    template_type: str


@router.post("/template")
async def template_endpoint(request: TemplateRequest) -> TemplateResult:
    filename = f"{request.template_type}.md.j2" if "." not in request.template_type else request.template_type

    available = available_templates()
    matching = [t for t in available if request.template_type.lower() in t.lower()]
    if not matching:
        raise HTTPException(404, f"Template '{request.template_type}' not found. Available: {available}")

    template_name = matching[0]
    rendered = render(template_name, {"context": request.context})
    return TemplateResult(template=rendered, template_type=template_name.replace(".md.j2", ""))
