import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import { AppShell } from "./components/AppShell";
import { Landing } from "./pages/Landing";
import { Dashboard } from "./pages/Dashboard";
import { Skills } from "./pages/Skills";
import { GraphPage } from "./pages/GraphPage";
import { Evidence } from "./pages/Evidence";
import { Gaps } from "./pages/Gaps";
import { Careers } from "./pages/Careers";
import { Coach } from "./pages/Coach";
import { Auth } from "./pages/Auth";
export default function App(){return <BrowserRouter><Routes><Route path="/" element={<Landing/>}/><Route path="/auth" element={<Auth/>}/><Route element={<AppShell/>}><Route path="/dashboard" element={<Dashboard/>}/><Route path="/skills" element={<Skills/>}/><Route path="/graph" element={<GraphPage/>}/><Route path="/evidence" element={<Evidence/>}/><Route path="/gaps" element={<Gaps/>}/><Route path="/careers" element={<Careers/>}/><Route path="/coach" element={<Coach/>}/></Route><Route path="*" element={<Navigate to="/" replace/>}/></Routes></BrowserRouter>}
