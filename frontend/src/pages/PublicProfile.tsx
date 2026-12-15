import { useParams } from "react-router-dom";
import { Card } from "../components/ui";
export function PublicProfile(){const {username}=useParams();return <main className="mx-auto max-w-4xl p-6"><Card className="p-8"><p className="text-sm text-muted">Public SkillGraph profile</p><h1 className="mt-2 text-3xl font-semibold">{username??"Profile"}</h1><p className="mt-3 text-muted">Verified skills and supporting evidence.</p></Card></main>}
