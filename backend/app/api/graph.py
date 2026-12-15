from fastapi import APIRouter
from app.graph.builder import build_graph
router=APIRouter(prefix="/graph",tags=["graph"])
@router.get("")
async def get_graph(): return build_graph([],[])
