import { useQuery } from "@tanstack/react-query";
import { api } from "../api/client";
export function useDashboard(){return useQuery({queryKey:["dashboard"],queryFn:()=>api.get("/api/platform/dashboard")});}
export function useSkills(){return useQuery({queryKey:["skills"],queryFn:()=>api.get("/api/skills")});}
export function useEvidence(){return useQuery({queryKey:["evidence"],queryFn:()=>api.get("/api/evidence")});}
