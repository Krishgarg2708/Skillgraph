from fastapi import APIRouter,HTTPException
from pydantic import BaseModel,EmailStr,Field
router=APIRouter(prefix="/auth",tags=["auth"])
class LoginRequest(BaseModel): email:EmailStr; password:str=Field(min_length=8)
class RegisterRequest(LoginRequest): name:str=Field(min_length=1,max_length=120)
@router.post("/login")
async def login(payload:LoginRequest): raise HTTPException(status_code=501,detail="Authentication provider is not configured")
@router.post("/register")
async def register(payload:RegisterRequest): raise HTTPException(status_code=501,detail="Registration provider is not configured")
@router.get("/me")
async def me(): raise HTTPException(status_code=401,detail="Not authenticated")
