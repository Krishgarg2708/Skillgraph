import { useParams } from "react-router-dom";
import { Card } from "../components/ui";
export function EvidenceDetail(){const {id}=useParams();return <section><h1 className="text-3xl font-semibold">Evidence details</h1><p className="mt-2 text-sm text-muted">Reference: {id}</p><Card className="mt-8 p-6">Evidence details will be loaded from the API.</Card></section>}
