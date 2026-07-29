import time
from fastapi import APIRouter
from pydantic import BaseModel

from src.config import settings
from src.doc.linter import lint_text
from src.storage import get_feedback_stats
from src.vector.store import count as vector_count

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


class DashboardDataRequest(BaseModel):
    text: str | None = None


class DashboardDataResponse(BaseModel):
    health_score: int
    issues_by_rule: dict[str, int]
    issue_count: int
    feedback_count: int
    feedback_avg_rating: float
    vector_doc_count: int
    uptime: float
    model: str


_start_time = time.time()


@router.post("/data", response_model=DashboardDataResponse)
async def dashboard_data(req: DashboardDataRequest):
    issues_by_rule: dict[str, int] = {}
    issue_count = 0

    if req.text:
        issues = await lint_text(req.text, use_ai=True)
        for issue in issues:
            rule = issue.rule.value if hasattr(issue.rule, "value") else str(issue.rule)
            issues_by_rule[rule] = issues_by_rule.get(rule, 0) + 1
            issue_count += 1

    health_score = max(0, 100 - issue_count * 5)

    feedback_stats = await get_feedback_stats()

    return DashboardDataResponse(
        health_score=health_score,
        issues_by_rule=issues_by_rule,
        issue_count=issue_count,
        feedback_count=feedback_stats["total"],
        feedback_avg_rating=feedback_stats["avg_rating"],
        vector_doc_count=vector_count(),
        uptime=round(time.time() - _start_time, 2),
        model=settings.model,
    )
