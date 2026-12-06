import { Reveal } from "@/components/ui/Reveal";
import { processSteps } from "@/content/data/company";
import { Icon } from "@/components/ui/Icon";
import { cn } from "@/lib/utils";

export function ProcessTimeline({ compact, limit }: { compact?: boolean; limit?: number }) {
  const steps = limit ? processSteps.slice(0, limit) : processSteps;
  if (compact)
    return (
      <ol className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {steps.map((s, i) => (
          <Reveal as="li" key={s.n} delay={i * 0.06} className="card relative p-6">
            <span className="font-mono text-xs text-accent">{s.n}</span>
            <h3 className="mt-3 text-lg font-semibold text-fg">{s.title}</h3>
            <p className="mt-2 text-sm leading-relaxed text-muted">{s.body}</p>
          </Reveal>
        ))}
      </ol>
    );
  return (
    <ol className="relative space-y-6 before:absolute before:bottom-6 before:left-[19px] before:top-6 before:w-px before:bg-line sm:before:left-[23px]">
      {steps.map((s, i) => (
        <Reveal as="li" key={s.n} delay={i * 0.05} className="relative grid grid-cols-[40px_1fr] gap-5 sm:grid-cols-[48px_1fr] sm:gap-8">
          <span
            className={cn(
              "relative z-10 flex h-10 w-10 items-center justify-center rounded-full border bg-bg font-mono text-xs sm:h-12 sm:w-12",
              i === steps.length - 1 ? "border-accent text-accent" : "border-line-strong text-fg",
            )}
          >
            {s.n}
          </span>
          <div className="card p-6 sm:p-7">
            <div className="flex flex-wrap items-baseline justify-between gap-2">
              <h3 className="text-xl font-semibold text-fg">{s.title}</h3>
              <span className="font-mono text-xs text-subtle">{s.duration}</span>
            </div>
            <p className="mt-3 leading-relaxed text-muted">{s.body}</p>
            <ul className="mt-5 flex flex-wrap gap-2">
              {s.outputs.map((o) => (
                <li key={o} className="inline-flex items-center gap-1.5 rounded-full border border-line bg-surface-2 px-3 py-1 text-xs text-fg">
                  <Icon name="check" className="h-3.5 w-3.5 text-accent" /> {o}
                </li>
              ))}
            </ul>
          </div>
        </Reveal>
      ))}
    </ol>
  );
}
