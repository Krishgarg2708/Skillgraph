from __future__ import annotations
from typing import Any
from app.services.common import clamp

def cohort_summary(records: list[dict[str, Any]]) -> dict[str, Any]:
    scores = [clamp(float(x.get("score", 0))) for x in records if x.get("score") is not None]
    return {"count": len(records), "average_score": round(sum(scores) / len(scores), 1) if scores else 0, "verified_count": sum(bool(x.get("verified")) for x in records)}
