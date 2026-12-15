from __future__ import annotations
from typing import Any

def summarize_skills(skills:list[dict[str,Any]])->dict[str,Any]:
    verified=sum(bool(x.get("verified")) for x in skills)
    avg=sum(float(x.get("proficiency",0) or 0) for x in skills)/len(skills) if skills else 0
    return {"skill_count":len(skills),"verified_count":verified,"average_proficiency":round(avg,1)}
