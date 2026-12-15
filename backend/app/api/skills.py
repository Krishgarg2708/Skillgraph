from fastapi import APIRouter,HTTPException
from pydantic import BaseModel,Field
router=APIRouter(prefix="/skills",tags=["skills"])
class SkillInput(BaseModel): name:str=Field(min_length=1,max_length=120); category:str="other"; description:str=""
@router.get("")
async def list_skills(): return {"items":[],"total":0}
@router.post("")
async def create_skill(payload:SkillInput): raise HTTPException(status_code=501,detail="Skill persistence is not configured")
