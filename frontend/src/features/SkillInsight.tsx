import { Card } from "../components/ui";
export function SkillInsight({title,description,score}:{title:string;description:string;score:number}){return <Card className="p-4"><div className="text-sm text-muted">{title}</div><div className="mt-2 text-3xl font-semibold">{Math.round(score)}%</div><p className="mt-2 text-sm text-muted">{description}</p></Card>}
