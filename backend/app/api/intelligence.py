from fastapi import APIRouter
from app.ai.schemas import CoachRequest
from app.ai.coach import coach_reply
from app.core.config import settings
router=APIRouter(prefix="/intelligence",tags=["intelligence"])
@router.post("/coach")
async def coach(payload:CoachRequest): return await coach_reply(payload.message,{},settings)
