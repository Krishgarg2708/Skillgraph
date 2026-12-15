from fastapi import APIRouter,HTTPException
router=APIRouter(prefix="/profile",tags=["profile"])
@router.get("/me")
async def profile_me(): raise HTTPException(status_code=401,detail="Not authenticated")
@router.get("/{username}")
async def public_profile(username:str): raise HTTPException(status_code=404,detail="Profile not found")
