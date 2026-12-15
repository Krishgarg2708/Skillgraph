from __future__ import annotations
from typing import Any
from app.services.common import utcnow

def normalize_evidence(payload:dict[str,Any])->dict[str,Any]:
    return {"title":str(payload.get("title","")).strip(),"description":str(payload.get("description","")).strip(),"source_type":payload.get("source_type","other"),"source_url":payload.get("source_url"),"skill_ids":list(dict.fromkeys(map(str,payload.get("skill_ids",[]))))}

def evidence_quality(item:dict[str,Any])->dict[str,Any]:
    score=0; reasons=[]
    if item.get("title"): score+=20
    else: reasons.append("Add a descriptive title")
    if len(item.get("description", ""))>=40: score+=25
    else: reasons.append("Add a clearer description of your contribution")
    if item.get("source_url"): score+=25
    else: reasons.append("Attach a source link or document")
    if item.get("skill_ids"): score+=30
    else: reasons.append("Connect this evidence to at least one skill")
    return {"score":score,"reasons":reasons,"assessed_at":utcnow().isoformat()}
