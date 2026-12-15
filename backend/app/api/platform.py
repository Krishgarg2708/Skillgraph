from fastapi import APIRouter
router=APIRouter(prefix="/platform",tags=["platform"])
@router.get("/dashboard")
async def dashboard(): return {"skill_count":0,"evidence_count":0,"verified_count":0,"profile_completion":0}
@router.get("/health")
async def platform_health(): return {"status":"ok"}
