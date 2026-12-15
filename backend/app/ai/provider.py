from __future__ import annotations
import json
from typing import Any, Protocol

class AIProvider(Protocol):
    async def complete_json(self, *, system: str, prompt: str, schema: dict[str,Any]) -> dict[str,Any]: ...

class RuleBasedProvider:
    """Deterministic fallback. Outputs are explicitly identified as rule-based."""
    provider_name="rules"
    async def complete_json(self, *, system: str, prompt: str, schema: dict[str,Any]) -> dict[str,Any]:
        return {"provider":"rules","mode":"deterministic","answer":"Use the evidence in your profile to identify the strongest demonstrated capability, then choose one measurable next step.","confidence":0.5}

class OpenAIProvider:
    provider_name="openai"
    def __init__(self,api_key:str,model:str="gpt-4o-mini"): self.api_key,self.model=api_key,model
    async def complete_json(self, *, system: str, prompt: str, schema: dict[str,Any]) -> dict[str,Any]:
        try:
            from openai import AsyncOpenAI
        except ImportError as exc: raise RuntimeError("Install the optional openai package to enable this provider") from exc
        client=AsyncOpenAI(api_key=self.api_key)
        result=await client.chat.completions.create(model=self.model,response_format={"type":"json_object"},messages=[{"role":"system","content":system},{"role":"user","content":prompt}])
        return json.loads(result.choices[0].message.content or "{}")

class AnthropicProvider:
    provider_name="anthropic"
    def __init__(self,api_key:str,model:str="claude-3-5-haiku-latest"): self.api_key,self.model=api_key,model
    async def complete_json(self, *, system: str, prompt: str, schema: dict[str,Any]) -> dict[str,Any]:
        try: import anthropic
        except ImportError as exc: raise RuntimeError("Install the optional anthropic package to enable this provider") from exc
        client=anthropic.AsyncAnthropic(api_key=self.api_key)
        result=await client.messages.create(model=self.model,max_tokens=2048,system=system,messages=[{"role":"user","content":prompt+"\nReturn a valid JSON object."}])
        block=result.content[0]
        return json.loads(getattr(block,"text","{}"))

def get_provider(settings):
    if settings.anthropic_api_key: return AnthropicProvider(settings.anthropic_api_key,settings.anthropic_model)
    if settings.openai_api_key: return OpenAIProvider(settings.openai_api_key,settings.openai_model)
    return RuleBasedProvider()
