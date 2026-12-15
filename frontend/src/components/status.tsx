import { Badge } from "./ui";
export function StatusBadge({status}:{status:string}){const s=status.toLowerCase();const tone=s.includes("verif")||s==="active"?"success":s.includes("reject")||s==="failed"?"danger":s.includes("review")||s.includes("pending")?"warning":"neutral";return <Badge tone={tone}>{status.replaceAll("_"," ")}</Badge>}
