import { Icon } from "@/components/ui/Icon";
import { Ph } from "@/components/ui/Ph";
import { ButtonLink } from "@/components/ui/Button";
import { Reveal } from "@/components/ui/Reveal";
import { aiAgentPlan, comparisonRows, tiers } from "@/content/data/company";
import { cn } from "@/lib/utils";

function Price({ value, suffix }: { value: string; suffix?: string }) {
  return (
    <p className="mt-5 flex items-baseline gap-1.5">
      <span className="text-sm text-muted">Starting at</span>
      <span className="text-3xl font-semibold tracking-tight text-fg">
        $<Ph value={value} />
      </span>
      {suffix && <span className="text-sm text-muted">{suffix}</span>}
    </p>
  );
}

export function PricingCards({ compact }: { compact?: boolean }) {
  return (
    <div className="grid gap-5 lg:grid-cols-3">
      {tiers.map((t, i) => (
        <Reveal key={t.id} delay={i * 0.06}>
          <div
            className={cn(
              "card flex h-full flex-col p-7",
              t.highlighted && "border-accent/50 shadow-[0_0_0_1px_var(--accent-soft),0_30px_60px_-30px_var(--glow)]",
            )}
          >
            <div className="flex items-center justify-between">
              <h3 className="text-xl font-semibold text-fg">{t.name}</h3>
              {t.highlighted && (
                <span className="rounded-full bg-accent-soft px-2.5 py-0.5 font-mono text-[11px] uppercase tracking-wider text-accent">
                  Recommended
                </span>
              )}
            </div>
            <p className="mt-2 text-sm leading-relaxed text-muted">{t.bestFor}</p>
            <Price value={t.price} suffix={t.priceSuffix} />
            {t.retainer && (
              <p className="mt-1 text-sm text-muted">
                + from $<Ph value={t.retainer} />/month retainer
              </p>
            )}
            {!compact && (
              <ul className="mt-6 flex-1 space-y-3 border-t border-line pt-6">
                {t.features.map((f) => (
                  <li key={f} className="flex gap-2.5 text-sm text-fg">
                    <Icon name="check" className="mt-0.5 h-4 w-4 text-accent" /> {f}
                  </li>
                ))}
              </ul>
            )}
            <ButtonLink
              href={`/start-a-project?plan=${t.id}`}
              variant={t.highlighted ? "primary" : "secondary"}
              className="mt-7 w-full"
            >
              {t.cta}
            </ButtonLink>
          </div>
        </Reveal>
      ))}
    </div>
  );
}

export function AiAgentPlanCard() {
  return (
    <Reveal>
      <div className="card relative overflow-hidden p-7 sm:p-9">
        <div className="glow pointer-events-none absolute inset-0 opacity-70" aria-hidden />
        <div className="relative grid gap-8 lg:grid-cols-[1.2fr_1fr] lg:items-center">
          <div>
            <p className="eyebrow">Productized offer</p>
            <h3 className="mt-3 text-2xl font-semibold tracking-tight text-fg">{aiAgentPlan.name}</h3>
            <p className="mt-3 max-w-lg text-muted">{aiAgentPlan.body}</p>
            <div className="mt-6 flex flex-wrap gap-x-8 gap-y-2">
              <Price value={aiAgentPlan.setup} suffix="setup" />
              <Price value={aiAgentPlan.monthly} suffix="/month" />
            </div>
            <p className="mt-3 text-xs text-subtle">{aiAgentPlan.note}</p>
          </div>
          <div>
            <ul className="space-y-3">
              {aiAgentPlan.features.map((f) => (
                <li key={f} className="flex gap-2.5 text-sm text-fg">
                  <Icon name="check" className="mt-0.5 h-4 w-4 text-accent" /> {f}
                </li>
              ))}
            </ul>
            <ButtonLink href="/start-a-project?plan=ai-agent" className="mt-7" arrow>
              Get an AI agent quote
            </ButtonLink>
          </div>
        </div>
      </div>
    </Reveal>
  );
}

export function ComparisonTable() {
  return (
    <div className="relative overflow-x-auto rounded-2xl border border-line">
      <table className="w-full min-w-[640px] border-collapse text-left text-sm">
        <caption className="sr-only">Comparison of Launch, Growth and Partner engagement models</caption>
        <thead className="bg-surface-2">
          <tr>
            <th scope="col" className="px-5 py-4 font-medium text-muted">
              Feature
            </th>
            {tiers.map((t) => (
              <th key={t.id} scope="col" className={cn("px-5 py-4 font-semibold", t.highlighted ? "text-accent" : "text-fg")}>
                {t.name}
              </th>
            ))}
          </tr>
        </thead>
        <tbody className="divide-y divide-line bg-surface">
          {comparisonRows.map((r) => (
            <tr key={r.feature}>
              <th scope="row" className="px-5 py-4 font-normal text-fg">
                {r.feature}
              </th>
              {r.values.map((v, i) => (
                <td key={i} className="px-5 py-4 text-muted">
                  {v === true ? (
                    <Icon name="check" className="h-5 w-5 text-accent" />
                  ) : v === false ? (
                    <span className="text-subtle" aria-label="Not included">—</span>
                  ) : (
                    v
                  )}
                  {v === true && <span className="sr-only">Included</span>}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
