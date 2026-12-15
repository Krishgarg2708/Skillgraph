from __future__ import annotations
from typing import Any
from app.ai.provider import get_provider, RuleBasedProvider

SYSTEM_PROMPT="You are SkillGraph Coach. Give practical, evidence-aware career and skill-development guidance. Never claim a skill is verified unless evidence says so. Distinguish facts from suggestions."

async def coach_reply(message:str,context:dict[str,Any],settings)->dict[str,Any]:
    provider=get_provider(settings)
    prompt={"question":message,"profile_context":context}
    result=await provider.complete_json(system=SYSTEM_PROMPT,prompt=str(prompt),schema={"type":"object","properties":{"answer":{"type":"string"},"actions":{"type":"array"}}})
    return {"answer":result.get("answer",str(result)),"actions":result.get("actions",[]),"provider":provider.provider_name,"simulated":isinstance(provider,RuleBasedProvider)}
