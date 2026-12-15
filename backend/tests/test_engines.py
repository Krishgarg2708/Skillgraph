from app.assessment.engine import score_assessment
from app.graph.builder import build_graph
from app.services.proficiency import estimate_proficiency
from app.services.evidence_eval import evaluate_evidence
from app.services.career import match_careers
from app.security import redact

def test_assessment_scoring():
    result = score_assessment([{"id": "a", "answer": "yes", "points": 2}], {"a": "yes"})
    assert result["score"] == 100 and result["passed"]

def test_graph_connects_evidence():
    graph = build_graph([{"id": 1, "name": "Python"}], [{"id": 7, "title": "Project", "skill_ids": [1]}])
    assert len(graph["nodes"]) == 2 and len(graph["edges"]) == 1

def test_proficiency_empty_and_populated():
    assert estimate_proficiency([])["level"] == "beginner"
    assert estimate_proficiency([{"score": 90}])["level"] == "expert"

def test_evidence_quality():
    result = evaluate_evidence({"title": "Project", "description": "A detailed description with enough context for reviewer.", "source_url": "https://example.com", "skill_ids": ["1"]})
    assert result["score"] == 100 and result["ready_for_review"]

def test_career_matching():
    result = match_careers({"python"}, [{"title": "Analyst", "required_skills": ["python", "sql"]}])
    assert result[0]["match_score"] == 50

def test_redact_secret_like_strings():
    out = redact("token: ghp_abcdefghijklmnopqrstuvwxyz123456 and api_key=sk-1234567890abcdefgh")
    assert "ghp_" not in out and "sk-" not in out and "[REDACTED]" in out
