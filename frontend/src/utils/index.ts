export function cn(...v:Array<string|false|null|undefined>){return v.filter(Boolean).join(" ");}
export function formatDate(value?:string|null){if(!value)return "—";const d=new Date(value);return Number.isNaN(d.valueOf())?"—":new Intl.DateTimeFormat(undefined,{dateStyle:"medium"}).format(d);}
export function clamp(value:number,min=0,max=100){return Math.min(max,Math.max(min,value));}
export function initials(name:string){return name.trim().split(/\s+/).slice(0,2).map(x=>x[0]?.toUpperCase()??"").join("");}
