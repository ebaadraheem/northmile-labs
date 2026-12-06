"use client";

import { useEffect, useState } from "react";
import { m, useReducedMotion } from "framer-motion";
import { Icon, type AnyIcon } from "@/components/ui/Icon";
import { cn } from "@/lib/utils";

const steps: { icon: AnyIcon; title: string; detail: string; log: string }[] = [
  { icon: "phone", title: "Missed call", detail: "9:47 PM · after hours", log: "event: call.missed  from=+1 •••• 0142" },
  { icon: "agent", title: "Agent answers", detail: "Greets caller, asks how it can help", log: "agent.reply  channel=voice  latency=0.8s" },
  { icon: "spark", title: "Qualifies", detail: "New patient · cleaning · insured", log: "intent=book_cleaning  new_patient=true" },
  { icon: "calendar", title: "Books slot", detail: "Tue 10:30 AM with Dr. Patel", log: "calendar.create  slot=Tue 10:30  ok" },
  { icon: "check", title: "Confirms", detail: "SMS sent · CRM updated", log: "sms.sent  crm.contact.upsert  done ✓" },
];

export function AgentFlow() {
  const reduce = useReducedMotion();
  const [active, setActive] = useState(reduce ? steps.length : 0);

  useEffect(() => {
    if (reduce) {
      setActive(steps.length);
      return;
    }
    const id = setInterval(() => setActive((a) => (a >= steps.length + 2 ? 0 : a + 1)), 1100);
    return () => clearInterval(id);
  }, [reduce]);

  const shown = Math.min(active, steps.length);

  return (
    <div className="relative" aria-label="Example: an AI receptionist turning a missed call into a booked appointment" role="img">
      <div className="pointer-events-none absolute -inset-16 opacity-90 [background:radial-gradient(closest-side,var(--glow),transparent)]" aria-hidden />
      <div className="card glass relative overflow-hidden shadow-2xl shadow-black/30">
        <div className="flex items-center justify-between border-b border-line px-4 py-3">
          <div className="flex items-center gap-1.5" aria-hidden>
            <span className="h-2.5 w-2.5 rounded-full bg-line-strong" />
            <span className="h-2.5 w-2.5 rounded-full bg-line-strong" />
            <span className="h-2.5 w-2.5 rounded-full bg-line-strong" />
          </div>
          <p className="hidden font-mono text-[11px] text-subtle sm:block">receptionist-agent · example flow</p>
          <span className="flex items-center gap-1.5 font-mono text-[11px] text-accent">
            <span className="relative flex h-2 w-2">
              <span className="absolute inline-flex h-full w-full rounded-full bg-accent opacity-60 motion-safe:animate-ping" />
              <span className="relative inline-flex h-2 w-2 rounded-full bg-accent" />
            </span>
            live
          </span>
        </div>

        <ol className="space-y-2 p-4 sm:p-5">
          {steps.map((s, i) => {
            const done = i < shown;
            const current = i === shown - 1 && !reduce;
            return (
              <li
                key={s.title}
                className={cn(
                  "flex items-center gap-3 rounded-xl border px-3 py-2.5 transition-all duration-500",
                  done ? "border-line bg-surface/80 opacity-100" : "border-transparent opacity-35",
                  current && "border-accent/50 bg-accent-soft",
                )}
              >
                <span
                  className={cn(
                    "flex h-8 w-8 shrink-0 items-center justify-center rounded-lg border transition-colors duration-500",
                    done ? "border-accent/40 text-accent" : "border-line text-subtle",
                  )}
                >
                  <Icon name={s.icon} className="h-4 w-4" />
                </span>
                <span className="min-w-0 flex-1">
                  <span className="block text-sm font-medium text-fg">{s.title}</span>
                  <span className="block truncate text-xs text-muted">{s.detail}</span>
                </span>
                {done && (
                  <m.span initial={{ scale: 0.6, opacity: 0 }} animate={{ scale: 1, opacity: 1 }} className="text-accent">
                    <Icon name="check" className="h-4 w-4" strokeWidth={2.2} />
                  </m.span>
                )}
              </li>
            );
          })}
        </ol>

        <div className="h-[86px] overflow-hidden border-t border-line bg-bg/60 px-4 py-3 font-mono text-[11px] leading-5 text-subtle sm:px-5" aria-hidden>
          {steps.slice(0, shown).slice(-3).map((s) => (
            <m.p key={s.log} initial={{ opacity: 0, x: -4 }} animate={{ opacity: 1, x: 0 }} className="truncate">
              <span className="text-accent">›</span> {s.log}
            </m.p>
          ))}
          {shown === 0 && (
            <p>
              <span className="text-accent">›</span> waiting for events…
            </p>
          )}
        </div>
      </div>
    </div>
  );
}
