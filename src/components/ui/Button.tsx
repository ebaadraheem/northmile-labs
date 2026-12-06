import Link from "next/link";
import { cn } from "@/lib/utils";
import { Icon } from "./Icon";

type Variant = "primary" | "secondary" | "ghost";
const base =
  "group inline-flex items-center justify-center gap-2 rounded-full text-sm font-medium transition-colors duration-200 focus-visible:outline-2 disabled:opacity-60 disabled:pointer-events-none";
const variants: Record<Variant, string> = {
  primary:
    "bg-accent text-accent-fg hover:bg-accent-strong shadow-[0_0_0_1px_rgb(255_255_255/0.08)_inset,0_10px_30px_-12px_var(--glow)]",
  secondary: "border border-line-strong bg-surface/60 text-fg hover:border-accent/60 hover:bg-surface-2",
  ghost: "text-fg hover:text-accent",
};
const sizes = { sm: "h-9 px-4", md: "h-11 px-5", lg: "h-12 px-6 text-[15px]" };

type Props = {
  href: string;
  children: React.ReactNode;
  variant?: Variant;
  size?: keyof typeof sizes;
  arrow?: boolean;
  className?: string;
  external?: boolean;
};

export function ButtonLink({ href, children, variant = "primary", size = "md", arrow, className, external }: Props) {
  const cls = cn(base, variants[variant], sizes[size], className);
  const content = (
    <>
      {children}
      {arrow && (
        <Icon name="arrow" className="h-4 w-4 transition-transform duration-200 group-hover:translate-x-0.5" />
      )}
    </>
  );
  if (external || href.startsWith("http"))
    return (
      <a href={href} className={cls} target="_blank" rel="noopener noreferrer">
        {content}
      </a>
    );
  return (
    <Link href={href} className={cls}>
      {content}
    </Link>
  );
}

export const buttonClass = (variant: Variant = "primary", size: keyof typeof sizes = "md") =>
  cn(base, variants[variant], sizes[size]);
