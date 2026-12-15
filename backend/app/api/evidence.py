from fastapi import APIRouter,HTTPException
from pydantic import BaseModel,Field,HttpUrl
router=APIRouter(prefix="/evidence",tags=["evidence"])
class EvidenceInput(BaseModel): title:str=Field(min_length=1,max_length=200); description:str=""; source_type:str="other"; source_url:HttpUrl|None=None; skill_ids:list[str]=[]
@router.get("")
async def list_evidence(): return {"items":[],"total":0}
@router.post("")
async def create_evidence(payload:EvidenceInput): raise HTTPException(status_code=501,detail="Evidence persistence is not configured")
@router.get("/{evidence_id}")
async def get_evidence(evidence_id:str): raise HTTPException(status_code=404,detail="Evidence not found")
