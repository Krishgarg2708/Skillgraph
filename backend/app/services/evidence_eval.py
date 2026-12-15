from __future__ import annotations
from typing import Any

def evaluate_evidence(item:dict[str,Any])->dict[str,Any]:
    quality=0.0; checks=[]
    for key,weight,label in [("title",20,"title"),("description",30,"description"),("source_url",25,"source link"),("skill_ids",25,"skill mapping")]:
        ok=bool(item.get(key))
        if key=="description": ok=len(str(item.get(key,"")))>=40
        if key=="skill_ids": ok=bool(item.get(key))
        quality+=weight if ok else 0
        checks.append({"field":label,"passed":ok,"weight":weight})
    return {"score":quality,"checks":checks,"ready_for_review":quality>=70}
