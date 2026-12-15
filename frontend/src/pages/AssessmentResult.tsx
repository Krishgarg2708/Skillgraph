import { useParams } from "react-router-dom";
import { Card } from "../components/ui";
export function AssessmentResult(){const {id}=useParams();return <section><h1 className="text-3xl font-semibold">Assessment result</h1><p className="mt-2 text-sm text-muted">Assessment: {id}</p><Card className="mt-8 p-6">Your scored result and recommendations will appear here.</Card></section>}
