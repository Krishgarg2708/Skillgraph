from __future__ import annotations
from collections import defaultdict
from typing import Any

def build_graph(skills:list[dict[str,Any]], evidence:list[dict[str,Any]])->dict[str,list[dict[str,Any]]]:
    """Build a deterministic graph from explicit skill/evidence relationships."""
    nodes=[]; edges=[]; known=set()
    for skill in skills:
        sid=str(skill.get("id")); known.add(sid)
        nodes.append({"id":sid,"label":skill.get("name","Unnamed skill"),"category":skill.get("category","other"),"proficiency":skill.get("proficiency"),"verified":bool(skill.get("verified",False))})
    for item in evidence:
        eid="evidence:"+str(item.get("id")); nodes.append({"id":eid,"label":item.get("title","Evidence"),"category":"evidence"})
        for sid in item.get("skill_ids",[]):
            if str(sid) in known: edges.append({"source":eid,"target":str(sid),"relationship":"supports"})
    return {"nodes":nodes,"edges":edges}

def adjacency(edges:list[dict[str,Any]])->dict[str,set[str]]:
    graph=defaultdict(set)
    for edge in edges:
        graph[str(edge["source"])].add(str(edge["target"]))
    return graph
