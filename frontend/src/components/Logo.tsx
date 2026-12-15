import React from "react";
export function Logo({compact=false}:{compact?:boolean}){return <div className="flex items-center gap-2"><span className="grid h-8 w-8 place-items-center rounded-lg bg-accent text-accent-ink font-bold">S</span>{!compact&&<span className="font-semibold tracking-tight">SkillGraph</span>}</div>}
