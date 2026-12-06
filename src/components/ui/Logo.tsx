import { cn } from "@/lib/utils";

/** Minimal mark: a north-pointing needle above a milestone line. */
export function LogoMark({ className }: { className?: string }) {
  return (
    <svg viewBox="0 0 32 32" aria-hidden="true" className={cn("h-7 w-7", className)} fill="none">
      <rect x="1" y="1" width="30" height="30" rx="8" className="fill-surface-2 stroke-line-strong" strokeWidth="1" />
      <path d="M16 6.5 22.5 20 16 16.8 9.5 20Z" className="fill-accent" />
      <path d="M16 6.5 16 16.8 9.5 20Z" className="fill-accent-strong" opacity="0.55" />
      <path d="M10 24.5h12" className="stroke-fg" strokeWidth="1.6" strokeLinecap="round" />
      <circle cx="22" cy="24.5" r="1.6" className="fill-accent" />
    </svg>
  );
}

export function Logo({ className }: { className?: string }) {
  return (
    <span className={cn("inline-flex items-center gap-2.5", className)}>
      <LogoMark />
      <span className="text-[15px] font-semibold tracking-tight text-fg">
        Northmile<span className="text-muted font-normal"> Labs</span>
      </span>
    </span>
  );
}
