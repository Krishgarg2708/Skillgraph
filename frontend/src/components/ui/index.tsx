export type ButtonVariant = "primary" | "secondary" | "ghost" | "danger";
export function Button({children,variant="primary",...props}: React.ButtonHTMLAttributes<HTMLButtonElement> & {variant?:ButtonVariant}) {
 const base="inline-flex items-center justify-center rounded-lg px-4 py-2 text-sm font-medium transition disabled:pointer-events-none disabled:opacity-50";
 const variants:Record<ButtonVariant,string>={primary:"bg-accent text-accent-ink hover:opacity-90",secondary:"border border-line bg-surface text-ink hover:bg-raised",ghost:"text-muted hover:bg-raised hover:text-ink",danger:"bg-danger text-white hover:opacity-90"};
 return <button className={`${base} ${variants[variant]} ${props.className??""}`} {...props}>{children}</button>;
}
export function Card({children,className="",...props}:React.HTMLAttributes<HTMLDivElement>){return <div className={`rounded-xl border border-line bg-surface ${className}`} {...props}>{children}</div>}
export function Badge({children,tone="neutral"}:{children:React.ReactNode;tone?:"neutral"|"success"|"warning"|"danger"}){const t={neutral:"bg-raised text-muted",success:"bg-ok/10 text-ok",warning:"bg-warn/10 text-warn",danger:"bg-danger/10 text-danger"};return <span className={`inline-flex rounded-full px-2 py-0.5 text-xs ${t[tone]}`}>{children}</span>}
export function Skeleton({className=""}:{className?:string}){return <div className={`animate-pulse rounded-md bg-raised ${className}`} />}
