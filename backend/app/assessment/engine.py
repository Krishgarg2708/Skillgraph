from __future__ import annotations
from typing import Any

def score_assessment(questions:list[dict[str,Any]],answers:dict[str,Any])->dict[str,Any]:
    total=0; earned=0; details=[]
    for question in questions:
        qid=str(question.get("id")); points=float(question.get("points",1)); total+=points
        correct=answers.get(qid)==question.get("answer")
        if correct: earned+=points
        details.append({"question_id":qid,"correct":correct,"earned":points if correct else 0,"possible":points})
    pct=round(100*earned/total,1) if total else 0
    return {"score":pct,"points_earned":earned,"points_possible":total,"passed":pct>=float(70),"details":details}
