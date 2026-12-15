import React from "react";
import { radialLayout } from "./layouts";
import { SkillNode } from "./nodes";
export type SkillGraphItem={id:string;label:string;category?:string;score?:number;verified?:boolean};
export function SkillGraphCanvas({nodes}:{nodes:SkillGraphItem[]}){const positioned=radialLayout(nodes,Math.max(100,Math.min(240,nodes.length*12)));return <div className="relative min-h-[360px] overflow-hidden rounded-2xl border border-line bg-surface"><div className="absolute inset-0 opacity-40" style={{backgroundImage:"radial-gradient(var(--grid-dot, #94a3b8) 1px, transparent 1px)",backgroundSize:"22px 22px"}}/>{positioned.map(n=><div key={n.id} className="absolute" style={{left:`calc(50% + ${n.x}px)`,top:`calc(50% + ${n.y}px)`,transform:"translate(-50%,-50%)"}}><SkillNode data={n}/></div>)}{nodes.length===0&&<div className="absolute inset-0 grid place-items-center text-sm text-muted">No skills to visualize yet.</div>}</div>}
