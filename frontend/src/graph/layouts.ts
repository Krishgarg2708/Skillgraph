export type Point={x:number;y:number};
export function radialLayout<T extends {id:string}>(nodes:T[],radius=240):Array<T&Point>{const n=Math.max(nodes.length,1);return nodes.map((node,i)=>({...node,x:Math.cos(2*Math.PI*i/n)*radius,y:Math.sin(2*Math.PI*i/n)*radius}));}
export function groupBy<T,K extends string|number>(items:T[],key:(item:T)=>K):Map<K,T[]>{const out=new Map<K,T[]>();for(const item of items){const k=key(item);out.set(k,[...(out.get(k)??[]),item]);}return out;}
