from __future__ import annotations
from typing import Any
from app.services.common import clamp

def estimate_proficiency(evidence:list[dict[str,Any]])->dict[str,Any]:
    if not evidence: return {"score":0.0,"confidence":0.0,"level":"beginner","evidence_count":0}
    vals=[clamp(float(x.get("score",x.get("quality_score",0)))) for x in evidence]
    score=sum(vals)/len(vals); confidence=clamp(25+len(vals)*12,0,95)
    level="beginner" if score<25 else "developing" if score<45 else "proficient" if score<65 else "advanced" if score<85 else "expert"
    return {"score":round(score,1),"confidence":round(confidence,1),"level":level,"evidence_count":len(vals)}
