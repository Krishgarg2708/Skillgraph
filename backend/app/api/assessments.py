from fastapi import APIRouter,HTTPException
from pydantic import BaseModel
from app.assessment.engine import score_assessment
router=APIRouter(prefix="/assessments",tags=["assessments"])
class Submission(BaseModel): answers:dict[str,object]
@router.get("")
async def list_assessments(): return {"items":[]}
@router.post("/{assessment_id}/submit")
async def submit_assessment(assessment_id:str,payload:Submission): raise HTTPException(status_code=404,detail="Assessment not found")
