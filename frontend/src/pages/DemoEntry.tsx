import { Link } from "react-router-dom";
import { Button,Card } from "../components/ui";
export function DemoEntry(){return <main className="grid min-h-screen place-items-center p-6"><Card className="max-w-lg p-8"><h1 className="text-2xl font-semibold">Explore SkillGraph</h1><p className="mt-3 text-muted">The demo illustrates how evidence, skills and career insights connect.</p><Link to="/dashboard" className="mt-6 inline-block"><Button>Open demo workspace</Button></Link></Card></main>}
