from fastapi import APIRouter,HTTPException
router=APIRouter(prefix="/orgs",tags=["organizations"])
@router.get("")
async def list_orgs(): return {"items":[],"total":0}
@router.post("")
async def create_org(): raise HTTPException(status_code=501,detail="Organization persistence is not configured")
