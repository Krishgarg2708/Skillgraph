from __future__ import annotations
from typing import Any

def summarize_org_members(members:list[dict[str,Any]])->dict[str,int]:
    counts={"total":len(members),"students":0,"faculty":0,"recruiters":0,"admins":0}
    for member in members:
        role=str(member.get("role","student")).lower()
        if role in counts: counts[role]+=1
    return counts

def can_manage_members(role:str)->bool: return role in {"owner","admin"}
def can_review_evidence(role:str)->bool: return role in {"owner","admin","faculty","reviewer"}
