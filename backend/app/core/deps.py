from fastapi import Header,HTTPException
from typing import Annotated
async def require_bearer(authorization:Annotated[str|None,Header()]=None):
    if not authorization or not authorization.startswith("Bearer "): raise HTTPException(status_code=401,detail="Bearer token required")
    raise HTTPException(status_code=501,detail="Token validation is not configured")
