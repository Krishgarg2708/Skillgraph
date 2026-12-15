import { useParams } from "react-router-dom";
import { Card } from "../components/ui";
export function SkillDetail(){const {id}=useParams();return <section><h1 className="text-3xl font-semibold">Skill details</h1><p className="mt-2 text-sm text-muted">Skill reference: {id}</p><Card className="mt-8 p-6">Skill proficiency and supporting evidence will appear here.</Card></section>}
