import React from "react";
export type GraphNodeData={label:string;category?:string;score?:number;verified?:boolean};
export function SkillNode({data}:{data:GraphNodeData}){return <div className="min-w-28 rounded-xl border border-line bg-surface px-3 py-2 shadow-sm"><div className="text-sm font-medium">{data.label}</div><div className="mt-1 flex items-center justify-between gap-2 text-xs text-muted"><span>{data.category??"Skill"}</span>{typeof data.score==="number"&&<span>{Math.round(data.score)}%</span>}</div>{data.verified&&<div className="mt-1 text-xs text-ok">Verified</div>}</div>}
