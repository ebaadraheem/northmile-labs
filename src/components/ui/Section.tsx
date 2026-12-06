import { cn } from "@/lib/utils";
import { Reveal } from "./Reveal";

export function Section({
  id,
  children,
  className,
  tight,
}: {
  id?: string;
  children: React.ReactNode;
  className?: string;
  tight?: boolean;
}) {
  return (
    <section id={id} className={cn(tight ? "py-14 sm:py-16" : "py-20 sm:py-28", className)}>
      <div className="container-x">{children}</div>
    </section>
  );
}

export function SectionHeader({
  eyebrow,
  title,
  intro,
  align = "left",
  as: As = "h2",
  className,
}: {
  eyebrow?: string;
  title: React.ReactNode;
  intro?: React.ReactNode;
  align?: "left" | "center";
  as?: "h1" | "h2";
  className?: string;
}) {
  return (
    <Reveal className={cn("max-w-2xl", align === "center" && "mx-auto text-center", className)}>
      {eyebrow && <p className="eyebrow mb-4">{eyebrow}</p>}
      <As
        className={cn(
          "text-balance font-semibold tracking-tight text-fg",
          As === "h1" ? "text-4xl sm:text-5xl lg:text-[3.4rem] lg:leading-[1.05]" : "text-3xl sm:text-4xl",
        )}
      >
        {title}
      </As>
      {intro && <p className="mt-5 text-pretty text-base leading-relaxed text-muted sm:text-lg">{intro}</p>}
    </Reveal>
  );
}

/** Standard inner-page hero */
export function PageHero({
  eyebrow,
  title,
  intro,
  children,
  crumbs,
}: {
  eyebrow: string;
  title: React.ReactNode;
  intro?: React.ReactNode;
  children?: React.ReactNode;
  crumbs?: React.ReactNode;
}) {
  return (
    <section className="relative overflow-hidden border-b border-line">
      <div className="bg-grid pointer-events-none absolute inset-0" aria-hidden />
      <div className="glow pointer-events-none absolute inset-x-0 top-0 h-[420px]" aria-hidden />
      <div className="container-x relative pb-16 pt-32 sm:pb-20 sm:pt-40">
        {crumbs}
        <SectionHeader as="h1" eyebrow={eyebrow} title={title} intro={intro} />
        {children && <Reveal delay={0.1} className="mt-8">{children}</Reveal>}
      </div>
    </section>
  );
}
