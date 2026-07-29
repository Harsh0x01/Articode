from fastapi import APIRouter
from pydantic import BaseModel, Field

from src.storage import save_feedback, get_feedback_stats

router = APIRouter()


class FeedbackRequest(BaseModel):
    issue_id: str = Field(description="ID of the lint issue being rated")
    rating: int = Field(ge=1, le=5, description="Rating from 1 to 5")
    comment: str | None = None


class FeedbackResponse(BaseModel):
    id: int
    message: str = "Feedback recorded"


class FeedbackStatsResponse(BaseModel):
    total: int
    avg_rating: float


@router.post("/feedback", response_model=FeedbackResponse)
async def submit_feedback(req: FeedbackRequest):
    feedback_id = await save_feedback(req.issue_id, req.rating, req.comment)
    return FeedbackResponse(id=feedback_id)


@router.get("/feedback/stats", response_model=FeedbackStatsResponse)
async def feedback_stats():
    return await get_feedback_stats()
