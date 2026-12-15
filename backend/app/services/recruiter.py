from __future__ import annotations
from typing import Any

def rank_candidates(candidates:list[dict[str,Any]],weights:dict[str,float]|None=None)->list[dict[str,Any]]:
    weights=weights or {"skill_match":0.55,"verified_ratio":0.25,"experience":0.20}
    ranked=[]
    for candidate in candidates:
        score=sum(float(candidate.get(k,0))*float(w) for k,w in weights.items())
        ranked.append({**candidate,"match_score":round(score,2)})
    return sorted(ranked,key=lambda x:x["match_score"],reverse=True)
