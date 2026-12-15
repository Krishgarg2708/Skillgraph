import { createContext,useContext,useMemo,useState } from "react";
type Auth={token:string|null;setToken:(v:string|null)=>void;signOut:()=>void};
const C=createContext<Auth|null>(null);
export function AuthProvider({children}:{children:React.ReactNode}){const [token,set]=useState<string|null>(()=>localStorage.getItem("skillgraph_token"));const value=useMemo<Auth>(()=>({token,setToken(v){set(v);if(v)localStorage.setItem("skillgraph_token",v);else localStorage.removeItem("skillgraph_token");},signOut(){set(null);localStorage.removeItem("skillgraph_token");}}),[token]);return <C.Provider value={value}>{children}</C.Provider>}
export function useAuth(){const value=useContext(C);if(!value)throw new Error("useAuth must be used inside AuthProvider");return value}
