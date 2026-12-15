import { useState } from "react";
import { useParams } from "react-router-dom";
import { Button,Card } from "../components/ui";
export function TakeAssessment(){const {id}=useParams();const [answer,setAnswer]=useState("");return <section className="mx-auto max-w-2xl"><h1 className="text-3xl font-semibold">Take assessment</h1><p className="mt-2 text-sm text-muted">Assessment: {id}</p><Card className="mt-8 space-y-4 p-6"><p>Assessment questions will be presented here.</p><textarea value={answer} onChange={e=>setAnswer(e.target.value)} rows={5} className="w-full rounded-lg border border-line bg-bg p-3"/><Button disabled={!answer.trim()}>Submit response</Button></Card></section>}
