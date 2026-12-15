from __future__ import annotations
from datetime import datetime,timezone
from typing import Any

def utcnow()->datetime: return datetime.now(timezone.utc)
def as_dict(value:Any)->dict[str,Any]:
    if isinstance(value,dict): return value
    if hasattr(value,"model_dump"): return value.model_dump()
    if hasattr(value,"__dict__"): return {k:v for k,v in vars(value).items() if not k.startswith("_")}
    return {}
def clamp(value:float,low:float=0,high:float=100)->float: return max(low,min(high,float(value)))
