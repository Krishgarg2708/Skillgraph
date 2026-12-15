from __future__ import annotations
from typing import Any
import httpx

class GitHubEvidenceImporter:
    """Imports public GitHub metadata as evidence; it never verifies skills."""
    API="https://api.github.com"
    def __init__(self,token:str|None=None): self.token=token
    async def repositories(self,username:str)->list[dict[str,Any]]:
        headers={"Accept":"application/vnd.github+json"}
        if self.token: headers["Authorization"]=f"Bearer {self.token}"
        async with httpx.AsyncClient(timeout=10) as client:
            response=await client.get(f"{self.API}/users/{username}/repos",params={"per_page":100,"sort":"updated"},headers=headers)
            response.raise_for_status(); data=response.json()
        return [{"title":x.get("name"),"description":x.get("description"),"url":x.get("html_url"),"source_type":"github","verified":False} for x in data]
