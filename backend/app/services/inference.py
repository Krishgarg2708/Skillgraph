from __future__ import annotations
from collections import defaultdict
from typing import Any

def infer_skill_scores(evidence:list[dict[str,Any]])->dict[str,float]:
    totals=defaultdict(float); weights=defaultdict(float)
    for item in evidence:
        quality=float(item.get("quality_score",50))/100
        recency=float(item.get("recency_weight",1))
        for sid in item.get("skill_ids",[]):
            totals[str(sid)]+=quality*recency*100; weights[str(sid)]+=recency
    return {sid:round(totals[sid]/weights[sid],1) for sid in totals if weights[sid]}
