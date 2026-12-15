from __future__ import annotations
from typing import Any

def match_careers(user_skills:set[str],roles:list[dict[str,Any]])->list[dict[str,Any]]:
    result=[]
    for role in roles:
        required=set(map(str,role.get("required_skills",[])))
        matched=required&user_skills
        score=100*len(matched)/len(required) if required else 0
        result.append({**role,"matched_skills":sorted(matched),"missing_skills":sorted(required-user_skills),"match_score":round(score,1)})
    return sorted(result,key=lambda x:x["match_score"],reverse=True)
